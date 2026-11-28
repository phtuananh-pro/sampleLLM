"""Train successive Qwen3.5 LoRA stages: CPT -> SFT -> DPO.

Educational boundaries:
- CPT: next-token prediction over committed Wikipedia article paragraphs.
- SFT: assistant-completion loss for grounded geography Q&A.
- DPO: chosen-vs-rejected preference relative to FROZEN SFT adapter.

Each stage starts from the immediately preceding *cumulative* LoRA weights.
The original 00_pretrained backbone remains frozen and unchanged.
"""
from __future__ import annotations

import argparse
import time
from datetime import datetime
from pathlib import Path

import torch
from transformers import AutoTokenizer, DataCollatorForLanguageModeling, Trainer, TrainingArguments
from trl import SFTConfig, SFTTrainer, DPOConfig, DPOTrainer

from .checkpoint_info import print_checkpoint_summary
from .checkpoint_manifest import (
    assert_same_tokenizer, dataset_provenance, read_manifest, validate_input_checkpoint,
    validate_sft_continuation_checkpoint, write_manifest,
)
from .data import pack_causal_file, load_sft_dataset, load_dpo_dataset, require_file
from .model import create_lora_model, load_checkpoint, base_checkpoint_for, training_dtype, count_parameters
from .training_report import (
    host_info, read_cuda_peaks, stage_report_path, start_cuda_peaks, write_stage_report,
)
from .training_utils import (
    TrainingProgressCallback, clock_timestamp, format_duration, prepare_output,
    cleanup_trainer_dir, pending_output, publish_output, resolve_use_cpu, seed_everything, useful_metrics,
)

STAGES = {
    "cpt": ("pretrained", "checkpoints/00_pretrained", "checkpoints/01_cpt", "data/cpt"),
    "sft": ("cpt", "checkpoints/01_cpt", "checkpoints/02_sft", "data/sft"),
    "dpo": ("sft", "checkpoints/02_sft", "checkpoints/03_dpo", "data/dpo"),
}
# France-only full data has fewer than a third of the prior SFT examples. The
# previous 2e-4 SFT run produced severe repetition and DPO validation collapsed;
# reduce only SFT's update size to limit policy drift on the smaller corpus.
LEARNING_RATES = {"cpt": 1e-4, "sft": 5e-5, "dpo": 5e-6}


# FMg V.5-V.6 (training recipe): expose stage, checkpoint, dataset, optimizer, context, LoRA and termination/preference hyperparameters without hard-coding one experiment.
def build_parser() -> argparse.ArgumentParser:
    parser=argparse.ArgumentParser(description="Qwen3.5 Base + LoRA training: CPT, SFT or DPO")
    parser.add_argument("--stage",choices=tuple(STAGES),required=True)
    parser.add_argument("--checkpoint",help="input checkpoint; defaults to previous stage")
    parser.add_argument("--continue-sft",action="store_true",
                        help="SFT only: continue from an existing SFT adapter (weight continuation, fresh optimizer)")
    parser.add_argument("--termination-loss-weight",type=float,default=1.0,
                        help="SFT only: relative CE weight for supervised <|im_end|> targets; 1.0 preserves standard loss")
    parser.add_argument("--output",help="stage adapter checkpoint path")
    parser.add_argument("--overwrite-checkpoint",action="store_true",help="after successful training, archive and replace an existing output checkpoint (never delete its backup)")
    parser.add_argument("--train-data",help="dataset path override")
    parser.add_argument("--validation-data",help="validation dataset path override")
    parser.add_argument("--device",choices=["auto","cuda","cpu"],default="auto")
    parser.add_argument("--context-length",type=int,default=512,help="token sequence cap; start at 512 on 12GB GPU")
    parser.add_argument("--batch-size",type=int,default=1)
    parser.add_argument("--eval-batch-size",type=int,default=1)
    parser.add_argument("--gradient-accumulation-steps",type=int,default=8)
    parser.add_argument("--epochs",type=float,default=1.0)
    parser.add_argument("--epoch-checkpoints",action="store_true",help="SFT: evaluate and save at every epoch, publish the lowest validation-loss adapter")
    parser.add_argument("--max-steps",type=int,default=-1,help="optimizer updates; -1 trains for epochs")
    parser.add_argument("--max-train-examples",type=int)
    parser.add_argument("--max-eval-examples",type=int)
    parser.add_argument("--learning-rate",type=float,help="stage defaults: CPT 1e-4, SFT 5e-5, DPO 5e-6")
    parser.add_argument("--weight-decay",type=float,default=0.01)
    parser.add_argument("--lora-rank",type=int,default=16,help="CPT only; later stages reuse rank")
    parser.add_argument("--lora-alpha",type=int,default=32,help="CPT only; later stages reuse alpha")
    parser.add_argument("--lora-dropout",type=float,default=0.05,help="CPT only")
    parser.add_argument("--beta",type=float,default=0.1,help="DPO reference-relative scale")
    parser.add_argument("--seed",type=int,default=42)
    parser.add_argument("--log-steps",type=int,default=25)
    parser.add_argument("--disable-tqdm",action="store_true")
    return parser


# FMg V.1, V.6 (checkpoint graph): resolve the expected parent checkpoint, output path, prepared datasets and stage-specific learning rate; validate the chosen transition before training.
def configure(args: argparse.Namespace) -> tuple[Path,Path,Path,Path,float]:
    stage=args.stage
    prev, default_checkpoint, default_output, data_folder=STAGES[stage]
    checkpoint=Path(args.checkpoint or default_checkpoint)
    output=Path(args.output or default_output)
    extension = "txt" if stage == "cpt" else "jsonl"
    train_path = require_file(args.train_data or f"{data_folder}/train.{extension}", f"{stage} training data")
    val_path = require_file(args.validation_data or f"{data_folder}/validation.{extension}", f"{stage} validation data")
    # Defaults above are explicit by stage; do not let truthiness precedence blur the paths.
    continuation = bool(getattr(args,"continue_sft",False))
    if continuation and not args.checkpoint:
        raise ValueError("--continue-sft requires an explicit --checkpoint path")
    input_manifest = (validate_sft_continuation_checkpoint(checkpoint) if continuation
                      else validate_input_checkpoint(checkpoint,prev))
    # A frozen world run must use the same corpus and country scope in every stage.
    current_data = dataset_provenance(train_path)
    if stage != "cpt" and current_data.get("world_manifest_sha256"):
        parent_data = input_manifest.get("dataset", {})
        for key in ("countries", "world_manifest_sha256"):
            if parent_data.get(key) != current_data.get(key):
                raise ValueError("Frozen world data scope/identity differs from parent checkpoint; train CPT first")
    if continuation:
        if stage != "sft" or input_manifest["stage"] != "sft":
            raise ValueError("--continue-sft requires --stage sft and an existing SFT checkpoint")
        if checkpoint.resolve() == output.resolve():
            raise ValueError("SFT continuation output must be separate from its parent checkpoint")
    elif stage != "sft" and getattr(args,"continue_sft",False):
        raise ValueError("--continue-sft is supported only for SFT")
    weight = float(getattr(args,"termination_loss_weight",1.0))
    if stage != "sft" and weight != 1.0:
        raise ValueError("--termination-loss-weight is supported only for SFT")
    if not torch.isfinite(torch.tensor(weight)).item() or weight < 1.0:
        raise ValueError("--termination-loss-weight must be a finite number >= 1.0")
    if args.context_length < 64 or args.log_steps < 1 or args.batch_size < 1 or args.gradient_accumulation_steps < 1:
        raise ValueError("context >=64; logging, batch size and accumulation must be positive")
    if args.max_steps == 0 or args.max_steps < -1:
        raise ValueError("--max-steps must be -1 or >=1")
    if args.epochs <= 0:
        raise ValueError("--epochs must be positive")
    if args.epoch_checkpoints and stage != "sft":
        raise ValueError("--epoch-checkpoints is supported only for SFT")
    if checkpoint.resolve() == output.resolve():
        raise ValueError("Output must not be the input checkpoint")
    prepare_output(output, overwrite=args.overwrite_checkpoint)
    return checkpoint, output, train_path, val_path, args.learning_rate or LEARNING_RATES[stage]


# FMg V.5 (training recipe, global batch and memory): build shared Trainer settings for microbatching, gradient accumulation, optimizer scheduling, precision, validation and checkpoint selection.
def trainer_arguments(args, folder, lr):
    cuda = not resolve_use_cpu(args.device)
    bf16 = cuda and torch.cuda.is_bf16_supported()
    common = {
        "output_dir":str(folder),
        "per_device_train_batch_size":args.batch_size,
        "per_device_eval_batch_size":args.eval_batch_size,
        "gradient_accumulation_steps":args.gradient_accumulation_steps,
        "learning_rate":lr,
        "num_train_epochs":args.epochs,
        "max_steps":args.max_steps,
        "weight_decay":args.weight_decay,
        "logging_steps":args.log_steps,
        "logging_first_step":True,
        "eval_strategy":"no",
        "save_strategy":"no",
        "report_to":"none",
        # Keep Trainer from resetting CUDA peak counters during nested evals.
        "skip_memory_metrics":True,
        "seed":args.seed,
        "data_seed":args.seed,
        "use_cpu":not cuda,
        "bf16":bf16,
        "fp16":cuda and not bf16,
        "dataloader_pin_memory":False,
        "optim":"adamw_torch",
        "disable_tqdm":args.disable_tqdm,
        "gradient_checkpointing":True,
        "gradient_checkpointing_kwargs":{"use_reentrant":False},
    }
    if getattr(args,"epoch_checkpoints",False):
        common.update(eval_strategy="epoch", save_strategy="epoch",
                      load_best_model_at_end=True, metric_for_best_model="eval_loss",
                      greater_is_better=False, save_only_model=True)
    return common


# FMg V.6 (DPO): ensure the reference adapter exists and cannot receive gradient updates, keeping the baseline policy fixed.
def reference_adapter_is_frozen(model) -> bool:
    """Verify TRL's automatically cloned 'ref' adapter exists and is frozen."""
    members = [
        param for name, param in model.named_parameters()
        if ".ref." in name
    ]
    return bool(members) and all(not param.requires_grad for param in members)


# FMg V.6 (DPO): compare reference and policy adapter tensors before training; the frozen reference must reproduce the initial SFT policy.
def reference_matches_starting_policy(model) -> bool:
    """Before DPO steps, frozen reference and trainable SFT policy must be equal."""
    parameters = dict(model.named_parameters())
    pairs = [
        (name, name.replace(".ref.", ".default."))
        for name in parameters
        if ".ref." in name
    ]
    return bool(pairs) and all(
        policy_name in parameters
        and torch.equal(parameters[ref_name].detach(), parameters[policy_name].detach())
        for ref_name, policy_name in pairs
    )


# FMg V.6 (DPO): set beta, the reference-relative preference strength, and the sequence-length budget using the current TRL configuration API.
def make_dpo_config(common: dict, *, max_length: int, beta: float) -> DPOConfig:
    """TRL v1.14.1: adapter selection is handled internally by DPOTrainer.

    Passing model_adapter_name/ref_adapter_name here is an unsupported legacy API.
    DPOTrainer creates the frozen 'ref' adapter from the loaded SFT 'default'.
    """
    return DPOConfig(**common, max_length=max_length, beta=beta)


# FMg V.6 (SFT): count supervised next-token labels with extra relative weight for assistant EOT tokens; masked prompt/padding labels contribute zero.
def termination_target_weight_sum(labels: torch.Tensor, termination_token_id: int, weight: float,
                                  *, already_shifted: bool = False) -> torch.Tensor:
    """Sum target weights over supervised next-token labels."""
    if not torch.isfinite(torch.tensor(float(weight))).item() or weight < 1.0:
        raise ValueError("termination loss weight must be finite and >= 1.0")
    targets = labels if already_shifted else labels[..., 1:]
    supervised = targets.ne(-100)
    eot_count = (targets.eq(int(termination_token_id)) & supervised).sum()
    return supervised.sum().to(torch.float64) + (float(weight) - 1.0) * eot_count.to(torch.float64)


# FMg V.6: compute causal cross-entropy with optional EOT weighting and normalize by total supervised target weight, not the number of raw sequence positions.
def termination_weighted_causal_loss(logits: torch.Tensor, labels: torch.Tensor,
                                     termination_token_id: int, weight: float,
                                     denominator: int | float | torch.Tensor | None = None,
                                     *, shift_labels: torch.Tensor | None = None) -> torch.Tensor:
    """Weighted mean causal CE, normalized by the sum of supervised target weights."""
    if not torch.isfinite(torch.tensor(float(weight))).item() or weight < 1.0:
        raise ValueError("termination loss weight must be finite and >= 1.0")
    if shift_labels is None:
        targets = labels[..., 1:].contiguous()
        shifted_logits = logits[..., :-1, :].contiguous()
    else:
        targets = shift_labels.contiguous()
        shifted_logits = logits.contiguous()
    per_token = torch.nn.functional.cross_entropy(
        shifted_logits.float().view(-1, shifted_logits.shape[-1]), targets.view(-1),
        ignore_index=-100, reduction="none",
    ).view_as(targets)
    supervised = targets.ne(-100)
    weights = torch.where(
        targets.eq(int(termination_token_id)),
        torch.full_like(per_token, float(weight)), torch.ones_like(per_token),
    ) * supervised
    if denominator is None:
        denominator = termination_target_weight_sum(
            targets, termination_token_id, weight, already_shifted=True,
        )
    if isinstance(denominator, torch.Tensor):
        denominator = denominator.to(per_token.device)
    return (per_token * weights).sum() / torch.as_tensor(
        denominator, dtype=per_token.dtype, device=per_token.device,
    ).clamp_min(1)


# FMg V.5 (global batch), V.6: combine supervised target weights across accumulated microbatches so one optimizer update uses a consistent loss denominator.
def termination_accumulation_weight_sum(batch_samples, termination_token_id: int, weight: float,
                                        *, shifts_labels: bool = True) -> torch.Tensor | None:
    """Compute the shared denominator across every microbatch in one update."""
    if not batch_samples:
        return None
    total = torch.zeros((), dtype=torch.float64)
    for batch in batch_samples:
        labels = batch.get("shift_labels")
        shifted = labels is not None
        if labels is None:
            labels = batch.get("labels")
            if labels is None:
                return None
            shifted = shifts_labels
        total += termination_target_weight_sum(
            labels, termination_token_id, weight, already_shifted=shifted,
        ).cpu()
    return total


# Select standard TRL SFT when EOT weighting is neutral; opt into the custom objective only when explicitly requested.
def sft_trainer_class(termination_loss_weight: float):
    """Use the untouched TRL implementation for the default objective."""
    return SFTTrainer if float(termination_loss_weight) == 1.0 else TerminationWeightedSFTTrainer


# FMg V.6 (SFT): extend TRL's normal training loop with an optional weighted end-of-turn objective, preserving its prompt masking and gradient accumulation semantics.
class TerminationWeightedSFTTrainer(SFTTrainer):
    """TRL SFT trainer with optional relative weighting for assistant turn ends."""

    # Initialize the parent trainer and validate the termination token and its weighting configuration.
    def __init__(self, *args, termination_token_id: int, termination_loss_weight: float = 1.0, **kwargs):
        super().__init__(*args, **kwargs)
        if (not torch.isfinite(torch.tensor(float(termination_loss_weight))).item()
                or termination_loss_weight < 1.0):
            raise ValueError("termination_loss_weight must be finite and >= 1.0")
        self.termination_token_id = int(termination_token_id)
        self.termination_loss_weight = float(termination_loss_weight)
        # Make Trainer prefetch the complete accumulation window and pass our
        # weighted-target denominator to every microbatch loss.
        self.model_accepts_loss_kwargs = True

    # Calculate the effective supervised-token weight denominator across an accumulation window and account for the Trainer's device aggregation settings.
    def _get_num_items_in_batch(self, batch_samples, device):
        total = termination_accumulation_weight_sum(
            batch_samples, self.termination_token_id, self.termination_loss_weight,
            shifts_labels=self._loss_shifts_labels,
        )
        if total is None:
            return None
        if self.args.average_tokens_across_devices:
            if self.args.world_size > 1:
                total = self.accelerator.gather(total.to(device)).sum()
        elif self.args.n_gpu > 1:
            total = total / self.args.n_gpu
        if torch.is_tensor(total):
            total = total.to(device)
            if self.args.n_gpu > 1 and total.dim() == 0:
                total = total.unsqueeze(0).expand(self.args.n_gpu, -1)
            if (parallelism := getattr(self.accelerator, "parallelism_config", None)) is not None:
                total = total / parallelism.non_data_parallel_size
        return total

    # Compute the model's causal logits and weighted completion loss using the Trainer-provided labels and denominator, retaining the expected output contract.
    def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
        inputs = dict(inputs)
        inputs.pop("_prediction_loss_only", None)
        labels = inputs.pop("labels", None)
        shift_labels = inputs.pop("shift_labels", None)
        inputs.setdefault("use_cache", False)
        if self.aux_loss_enabled:
            inputs["output_router_logits"] = True
        outputs = model(**inputs)
        if labels is None and shift_labels is None:
            loss = outputs.loss
        else:
            loss = termination_weighted_causal_loss(
                outputs.logits, labels, self.termination_token_id, self.termination_loss_weight,
                denominator=num_items_in_batch, shift_labels=shift_labels,
            )

            # Preserve TRL's token accuracy and entropy diagnostics without
            # asking the model to compute a second, unweighted CE loss.
            mode = "train" if model.training else "eval"
            targets = shift_labels if shift_labels is not None else labels[..., 1:]
            shifted_logits = outputs.logits if shift_labels is not None else outputs.logits[..., :-1, :]
            with torch.no_grad():
                log_probs = torch.nn.functional.log_softmax(shifted_logits.float(), dim=-1)
                valid = targets.ne(-100)
                entropy_sum = (-(log_probs.exp() * log_probs).sum(dim=-1) * valid).sum()
                token_count = valid.sum()
                correct_count = ((shifted_logits.argmax(dim=-1) == targets) & valid).sum()
                entropy_sum = self.accelerator.gather_for_metrics(entropy_sum).sum()
                token_count = self.accelerator.gather_for_metrics(token_count).sum()
                correct_count = self.accelerator.gather_for_metrics(correct_count).sum()
                entropy = (entropy_sum / token_count).item() if token_count > 0 else 0.0
                accuracy = (correct_count / token_count).item() if token_count > 0 else 0.0
            self._metrics[mode]["entropy"].append(entropy)
            self._metrics[mode]["mean_token_accuracy"].append(accuracy)

            if mode == "train":
                if "attention_mask" in inputs:
                    token_count = self.accelerator.gather_for_metrics(inputs["attention_mask"].sum()).sum().item()
                elif "position_ids" in inputs:
                    local_count = torch.tensor(inputs["position_ids"].size(1), device=inputs["position_ids"].device)
                    token_count = self.accelerator.gather_for_metrics(local_count).sum().item()
                else:
                    raise ValueError("Expected attention_mask or position_ids for SFT token accounting")
                self._total_train_tokens += token_count // self._tp_size
            self._metrics[mode]["num_tokens"] = [self._total_train_tokens]

            if self.aux_loss_enabled:
                aux_loss = self.accelerator.gather_for_metrics(outputs.aux_loss).mean().item()
                self._metrics[mode]["aux_loss"].append(aux_loss)

            if (self.args.average_tokens_across_devices and num_items_in_batch is not None):
                scale = self.accelerator.num_processes
                if (parallelism := getattr(self.accelerator, "parallelism_config", None)) is not None:
                    scale //= parallelism.tp_size
                loss = loss * (scale if self.args.n_gpu <= 1 else scale * self.args.n_gpu)
        return (loss, outputs) if return_outputs else loss


# FMg V.1, V.5-V.7, V.9: execute one complete training stage: validate lineage, load base/adapter and tokenizer, construct the appropriate objective, train/evaluate, then publish a reusable checkpoint and report.
def train(args: argparse.Namespace) -> Path:
    clock=time.perf_counter()
    started=datetime.now().astimezone()
    checkpoint, output, train_path, val_path, rate=configure(args)
    report_path=stage_report_path(args.stage,started)
    cuda_tracking=start_cuda_peaks(torch.cuda,not resolve_use_cpu(args.device))
    seed_everything(args.seed)
    base=base_checkpoint_for(checkpoint)
    tokenizer=AutoTokenizer.from_pretrained(checkpoint,local_files_only=True)
    if tokenizer.pad_token_id is None:
        raise ValueError("Qwen tokenizer must expose an explicit padding token")
    if args.stage in ("sft","dpo") and not tokenizer.chat_template:
        raise ValueError("Pretrained Qwen tokenizer has no chat template; cannot train conversational stages")
    target = min(args.context_length, int(read_manifest(base)["context_length"]))
    print(f"[{clock_timestamp()}] {args.stage.upper()} loading {checkpoint} and {train_path}",flush=True)
    # V.6 (PEFT): initialize LoRA once at CPT, then carry the learned adapter forward.
    if args.stage=="cpt":
        model=create_lora_model(checkpoint,device=args.device,rank=args.lora_rank,
                                alpha=args.lora_alpha,dropout=args.lora_dropout)
    else:
        model=load_checkpoint(checkpoint,trainable=True,dtype=training_dtype(args.device))
    model.config.use_cache=False
    if hasattr(model,"enable_input_require_grads"):
        model.enable_input_require_grads()
    folder=output.parent/f".trainer-{output.name}"
    if args.epoch_checkpoints:
        # Unique workspace; retain raw trainer epoch snapshots after publication.
        folder=output.parent/f".trainer-{output.name}-epochs-{time.time_ns()}"
    common=trainer_arguments(args,folder,rate)
    print_checkpoint_summary(checkpoint,model,heading=f"INPUT {args.stage.upper()} / PREVIOUS STATE",
                             extra={"context_tokens":target,"learning_rate":rate,
                                    "batch_size":args.batch_size,"accumulation":args.gradient_accumulation_steps})
    # V.5: CPT learns the next token throughout the packed geography text.
    if args.stage=="cpt":
        # pack_causal_file fingerprints each source's content so old Arrow
        # blocks cannot be reused after a country-scope change.
        cache=folder/"packed-data"
        train_set=pack_causal_file(tokenizer,train_path,target,max_blocks=args.max_train_examples,cache_dir=cache)
        val_set=pack_causal_file(tokenizer,val_path,target,max_blocks=args.max_eval_examples,cache_dir=cache)
        config=TrainingArguments(**common)
        trainer=Trainer(
            model=model,args=config,train_dataset=train_set,eval_dataset=val_set,
            data_collator=DataCollatorForLanguageModeling(tokenizer=tokenizer,mlm=False),
            processing_class=tokenizer,callbacks=[TrainingProgressCallback("CPT")],
        )
    # V.6: SFT reshapes answer behavior by supervising assistant completions only.
    elif args.stage=="sft":
        train_set=load_sft_dataset(train_path,args.max_train_examples)
        val_set=load_sft_dataset(val_path,args.max_eval_examples)
        # Conversational Qwen templates already serialize assistant turns with
        # <|im_end|>. Keep the pretrained tokenizer's EOS metadata unchanged.
        config=SFTConfig(**common,max_length=target,packing=False,completion_only_loss=True,
                         eos_token=tokenizer.eos_token)
        eot_id=tokenizer.convert_tokens_to_ids("<|im_end|>")
        if eot_id is None or eot_id == getattr(tokenizer,"unk_token_id",None):
            raise ValueError("Qwen tokenizer does not expose the <|im_end|> termination token")
        # TRL 1.14.1 truncates tokenized prompt+completion from the right. Reject
        # malformed or overlong rows before it can silently drop the EOT target.
        from .data import validate_sft_tokenization
        validate_sft_tokenization(tokenizer, train_set, target)
        validate_sft_tokenization(tokenizer, val_set, target)
        sft_kwargs = dict(
            model=model,args=config,train_dataset=train_set,eval_dataset=val_set,
            processing_class=tokenizer,callbacks=[TrainingProgressCallback("SFT")],
        )
        trainer_cls = sft_trainer_class(args.termination_loss_weight)
        if trainer_cls is SFTTrainer:
            trainer = trainer_cls(**sft_kwargs)
        else:
            trainer = TerminationWeightedSFTTrainer(
                **sft_kwargs, termination_token_id=eot_id,
                termination_loss_weight=float(args.termination_loss_weight),
            )
    # V.6: DPO reshapes relative chosen/rejected probabilities against frozen SFT.
    else:
        train_set=load_dpo_dataset(train_path,args.max_train_examples)
        val_set=load_dpo_dataset(val_path,args.max_eval_examples)
        # TRL v1.14.1 sees an existing PEFT adapter and automatically copies
        # 'default' (SFT weights) into a frozen 'ref' adapter on the same backbone.
        # Loading our own 'reference' adapter is unnecessary and would be unused.
        config=make_dpo_config(common,max_length=target,beta=args.beta)
        trainer=DPOTrainer(
            model=model,ref_model=None,args=config,
            train_dataset=train_set,eval_dataset=val_set,
            processing_class=tokenizer,callbacks=[TrainingProgressCallback("DPO")],
        )
        trainer.model.set_adapter("default")
        if not reference_adapter_is_frozen(trainer.model):
            raise RuntimeError("TRL DPO reference adapter 'ref' is missing or trainable")
        if not reference_matches_starting_policy(trainer.model):
            raise RuntimeError("TRL DPO reference 'ref' does not match the initial SFT adapter")
    print(f"[{clock_timestamp()}] {args.stage.upper()} data: train={len(train_set)} val={len(val_set)} "
          f"context={target} tokens; trainable LoRA parameters only",flush=True)
    # V.7: evaluate before and after optimization to measure what the stage changes.
    metrics={}
    metrics.update(useful_metrics(trainer.evaluate(),prefix="initial"))
    result=trainer.train()
    metrics.update(useful_metrics(result.metrics,prefix="train"))
    if args.epoch_checkpoints:
        metrics["epoch_evaluations"]=[useful_metrics(row) for row in trainer.state.log_history
                                      if "eval_loss" in row and row.get("epoch",0)>0]
        metrics["best_eval_loss"]=trainer.state.best_metric
        metrics["best_model_checkpoint"]=trainer.state.best_model_checkpoint
    metrics.update(useful_metrics(trainer.evaluate(),prefix="final"))
    metrics["gpu_memory"]=read_cuda_peaks(torch.cuda,cuda_tracking)
    metrics["stage_report"]=str(report_path)
    last_log=next((row for row in reversed(trainer.state.log_history) if "loss" in row),{})
    metrics["last_train_log"]=useful_metrics(last_log)
    # Save to a new sibling first; leave previous output intact until validated.
    staged = pending_output(output)
    staged.mkdir(parents=True,exist_ok=False)
    # V.9: export only the learned policy adapter; the DPO reference is not a deployment artifact.
    if args.stage=="dpo":
        trainer.model.save_pretrained(staged,selected_adapters=["default"])
    else:
        trainer.model.save_pretrained(staged)
    tokenizer.save_pretrained(staged)
    assert_same_tokenizer(checkpoint,staged)
    extra={
        "objective":{"cpt":"Wikipedia next-token loss","sft":"assistant completion loss",
                     "dpo":"reference-adjusted chosen/rejected preference"}[args.stage],
        "method":"LoRA, backbone frozen",
        "context_length":target,
        "batch_size":args.batch_size,
        "eval_batch_size":args.eval_batch_size,
        "gradient_accumulation_steps":args.gradient_accumulation_steps,
        "effective_batch_size":args.batch_size * args.gradient_accumulation_steps * config.world_size,
        "optimizer":str(config.optim),
        "scheduler":str(config.lr_scheduler_type),
        "max_grad_norm":config.max_grad_norm,
        "warmup_steps":config.warmup_steps,
        "warmup_ratio":getattr(config,"warmup_ratio",None),
        "precision":"bf16" if config.bf16 else "fp16" if config.fp16 else "fp32",
        "seed":args.seed,
        "learning_rate":rate,
        "epochs":args.epochs,
        "epoch_checkpoints":args.epoch_checkpoints,
        "epoch_checkpoint_dir":str(folder) if args.epoch_checkpoints else None,
        "max_steps":args.max_steps,
        "weight_decay":args.weight_decay,
        "lora_rank":model.peft_config["default"].r,
        "lora_alpha":model.peft_config["default"].lora_alpha,
        "lora_dropout":model.peft_config["default"].lora_dropout,
        "termination_loss_weight":float(args.termination_loss_weight) if args.stage=="sft" else None,
        "sft_continuation":bool(args.continue_sft) if args.stage=="sft" else False,
        "continuation_semantics":"LoRA weight continuation; optimizer and scheduler state start fresh"
            if args.stage=="sft" and args.continue_sft else None,
    }
    if args.stage=="dpo":
        extra.update({"beta":args.beta,"reference_stage":"sft",
                      "reference_frozen":True,
                      "reference_adapter_name":"ref"})
        metrics["reference_trainable_parameters"]=0
    # V.1, V.9: record checkpoint lineage and provenance before making the artifact visible.
    manifest=write_manifest(
        staged,stage=args.stage,parent=checkpoint,base_checkpoint=base,
        dataset=train_path,seed=args.seed,training_examples=len(train_set),
        validation_examples=len(val_set),training_steps=trainer.state.global_step,metrics=metrics,
        model=trainer.model,tokenizer=tokenizer,training_arguments=extra,
    )
    from .checkpoint_manifest import validate_checkpoint
    validate_checkpoint(staged)
    backup = publish_output(staged, output, overwrite=args.overwrite_checkpoint)
    if not args.epoch_checkpoints:
        cleanup_trainer_dir(folder)
    else:
        print(f"Retained epoch snapshots: {folder}",flush=True)
    total,trainable=count_parameters(trainer.model)
    first_parameter=next(trainer.model.parameters(),None)
    hardware=host_info()
    hardware.update({"Actual model device":str(first_parameter.device) if first_parameter is not None else None,
                     "Parameter dtype":str(first_parameter.dtype) if first_parameter is not None else None,
                     "Total runtime parameters":total,"Trainable parameters":trainable,
                     "Saved weights (MiB)":round(sum(item.stat().st_size for item in output.glob("*")
                         if item.is_file() and item.suffix in {".safetensors",".bin"}) / (1024 ** 2),2)})
    report_manifest={**manifest,"validation_dataset":dataset_provenance(val_path)}
    write_stage_report(report_path,started=started,finished=datetime.now().astimezone(),
                       elapsed_seconds=time.perf_counter()-clock,manifest=report_manifest,
                       output=output,backup=backup,cli_arguments=vars(args),hardware=hardware)
    print(f"[{clock_timestamp()}] {args.stage.upper()} total elapsed: "
          f"{format_duration(time.perf_counter()-clock)} | saved {output}"
          + (f" | previous archived at {backup}" if backup else ""),flush=True)
    return output


# Parse the training recipe and dispatch one CPT, SFT or DPO stage.
def main()->None:
    train(build_parser().parse_args())


if __name__=="__main__":
    main()
