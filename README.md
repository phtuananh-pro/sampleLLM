<a id="top"></a>

# sampleLLM

This repository illustrates Part V of the [Frontier Models guide](https://frontiermodels.guide) by building from scratch, a small chatbot specialised in answering questions about the guide itself. It follows the same conceptual lifecycle used throughout the guide:

```text
public data + guide data
        |
        v
    tokenizer
        |
        v
     01_base
        |
        v
      02_sft
        |
        v
      03_dpo
        |
        +-----------------------------+
        |                             |
        v                             v
 direct inference          retrieval + runtime
                                      |
                                      v
                               guide assistant
```

The repository is deliberately usable at several depths. You do **not** need to retrain the model to learn from it.

## Choose how you want to explore the repository

| Way | Best for | What you do | Main result |
|---|---|---|---|
| **[1. Play with the finished assistant](#way-1-play)** | Most readers | Load prebuilt checkpoints and try direct inference, retrieval, and runtime | Experience the model/system distinction immediately |
| **[2. Smoke-test the whole stack](#way-2-smoke)** | Readers who want to verify the mechanics quickly | Run a tiny end-to-end pipeline | Confirm that data preparation, Base, SFT, DPO, and inference all work |
| **[3. Rebuild the full pipeline](#way-3-pipeline)** | Readers who want one-command reproducibility | Run Base -> SFT -> DPO with the reference settings | Reproduce the complete training lineage |
| **[4. Study and probe each stage](#way-4-study)** | Readers who want to understand or debug training | Run each stage manually, inspect datasets, compare checkpoints, and use the SFT/DPO probes | Reconstruct why each stage changes behavior |

The four paths are independent. Repetition in this README is intentional: each path contains the commands and context needed to follow it without reading the others first.

### Reference sections

[Install](#install) · [Repository map](#repository-map) · [Dataset model](#dataset-model) ·
[Reference data vs probes](#reference-vs-probes) · [Retrieval & runtime model](#retrieval-runtime-model) ·
[Hardware & scale](#hardware-scale) · [Validation](#validation) ·
[Restartability & hygiene](#restartability) · [What changes / stays fixed](#changes-fixed) ·
[Scope & limitations](#scope-limitations)

> Every section below is collapsed by default. Click a section title to expand it.

---

<a id="install"></a>

<details>
<summary><strong>Install</strong></summary>

<br>

All four paths use the same Python environment.

### PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Bash

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Both shells work in Windows Terminal. Use a PowerShell tab for `.ps1` commands and a Bash/WSL tab for `bash` commands.

A Hugging Face token is optional but recommended for higher download limits when public datasets must be downloaded.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="way-1-play"></a>

<details>
<summary><strong>Way 1 - Play with the finished assistant</strong></summary>

<br>

Choose this path if you primarily want to **use the checkpoints and inspect model/system behavior**.

You do not need to understand the training pipeline first.

The three checkpoint stages are:

```text
checkpoints/01_base
checkpoints/02_sft
checkpoints/03_dpo
```

Conceptually:

```text
01_base
learns broad next-token structure

02_sft
learns assistant-style guide question answering

03_dpo
shifts preference toward better responses
while starting from the SFT model
```

The final assistant is not just `03_dpo`.

At request time:

```text
03_dpo
+ current question
+ optional conversation history
+ retrieved guide evidence
+ bounded context construction
+ runtime logic
= final assistant behavior
```

Conversation state is routed explicitly at runtime:

```text
conversation state
      |
      +--> retrieval-query context
      |
      +--> selected history mode
                |
                v
        final model context
```

Training changes learned weights. Retrieval and runtime do not.

## 1.1 Try direct inference

Direct inference shows what is stored in the checkpoint itself.

### Final DPO checkpoint

PowerShell or Bash:

```bash
python -m src.infer --checkpoint checkpoints/03_dpo --mode chat
```

Each prompt in this direct interactive command is an independent turn by
default, matching one-shot `--prompt` behavior. Direct inference supports
`--history-mode none`, `user-context`, and `full`; its default is `none`.
The legacy `--conversation` flag remains an alias for `--history-mode full`.
The current tiny checkpoint can imitate its previous generated answer in
`full` mode, so that mode is mainly useful for comparison experiments.

Try questions such as:

```text
What is a base checkpoint?
What is the difference between training and inference?
What is a KV cache?
What is the difference between a checkpoint and a deployment artifact?
Does retrieval change a model's weights?
```

You can also pass one prompt directly:

```bash
python -m src.infer \
  --checkpoint checkpoints/03_dpo \
  --mode chat \
  --prompt "What changes during inference while learned weights stay fixed?"
```

On PowerShell, the same command can be written on one line:

```powershell
python -m src.infer --checkpoint checkpoints/03_dpo --mode chat --prompt "What changes during inference while learned weights stay fixed?"
```

## 1.2 Compare Base, SFT, and DPO directly

The checkpoints expose the training progression.

```powershell
python -m src.infer --checkpoint checkpoints/01_base --mode completion
python -m src.infer --checkpoint checkpoints/02_sft --mode chat
python -m src.infer --checkpoint checkpoints/03_dpo --mode chat
```

Use the same conceptual question when possible.

`01_base` is a completion model, so do not expect polished assistant behavior from it. `02_sft` and `03_dpo` use chat formatting.

For a systematic held-out comparison:

```powershell
python -m src.compare_stages `
  --base checkpoints/01_base `
  --sft checkpoints/02_sft `
  --assistant checkpoints/03_dpo `
  --eval-data guide/dataset/data/eval/guide_eval.jsonl
```

Bash:

```bash
python -m src.compare_stages \
  --base checkpoints/01_base \
  --sft checkpoints/02_sft \
  --assistant checkpoints/03_dpo \
  --eval-data guide/dataset/data/eval/guide_eval.jsonl
```

## 1.3 Inspect retrieval without generation

Retrieval is a runtime operation. It reads from the canonical guide:

```text
guide/fullguide.md
```

It does not update checkpoint weights.

Inspect retrieval candidates and selected evidence:

```powershell
python -m src.retrieve_guide `
  --query "What is Transformer?" `
  --candidate-k 10 `
  --top-k 3 `
  --max-tokens 420 `
  --show-text `
  --show-debug
```

Bash:

```bash
python -m src.retrieve_guide \
  --query "What is Transformer?" \
  --candidate-k 10 \
  --top-k 3 \
  --max-tokens 420 \
  --show-text \
  --show-debug
```

The retrieval path is approximately:

```text
query normalization / aliases
        |
        v
broad candidate pool
        |
        v
Part / Chapter / Section reranking
        |
        v
compact non-redundant evidence
        |
        v
sufficiency status
```

The index is reused when the guide hash and chunking configuration still match.

## 1.4 Add retrieval to a fixed checkpoint

This is the cleanest way to see that **request-time evidence can change behavior without changing weights**.

```powershell
python -m src.infer_with_retrieval `
  --checkpoint checkpoints/03_dpo `
  --prompt "What is the difference between a checkpoint and a deployment artifact?" `
  --candidate-k 10 `
  --top-k 3 `
  --show-runtime `
  --show-sources `
  --show-debug
```

Bash:

```bash
python -m src.infer_with_retrieval \
  --checkpoint checkpoints/03_dpo \
  --prompt "What is the difference between a checkpoint and a deployment artifact?" \
  --candidate-k 10 \
  --top-k 3 \
  --show-runtime \
  --show-sources \
  --show-debug
```

The same retrieval implementation works with all three checkpoint stages:

```powershell
python -m src.infer_with_retrieval --checkpoint checkpoints/01_base --prompt "What is a Transformer?" --show-runtime
python -m src.infer_with_retrieval --checkpoint checkpoints/02_sft --prompt "What is a Transformer?" --show-runtime
python -m src.infer_with_retrieval --checkpoint checkpoints/03_dpo --prompt "What is a Transformer?" --show-runtime
```

This comparison holds retrieval approximately fixed while changing the learned weights.

## 1.5 Run the full interactive runtime

This is the closest thing in the repository to the final guide chatbot.

```powershell
python -m src.runtime_chat `
  --checkpoint checkpoints/03_dpo `
  --history-mode user-context `
  --candidate-k 10 `
  --top-k 3 `
  --show-runtime `
  --show-sources
```

Bash:

```bash
python -m src.runtime_chat \
  --checkpoint checkpoints/03_dpo \
  --history-mode user-context \
  --candidate-k 10 \
  --top-k 3 \
  --show-runtime \
  --show-sources
```

Useful commands inside the session:

```text
/help
/clear
/sources
/status
/exit
/quit
```

The retrieval runtimes default to `--history-mode user-context`:

| Mode | Retrieval query | Model-generation context |
|---|---|---|
| `full` | Recent user turns | Recent user and assistant turns |
| `user-context` | Recent user turns | Compact prior-user topic context; previous assistant generations are excluded |
| `none` | Current question only | Current question only |

History is bounded to two recent user turns by default. Change the bound with
`--history-user-turns N`. The Base completion checkpoint is intentionally
stateless and uses `none`.

Add:

```text
--show-runtime-detail
```

for normalized/expanded retrieval diagnostics, selected chunk IDs, evidence reasons, and detailed context accounting.

Add:

```text
--show-evidence
```

to print the selected guide passages.

Add:

```text
--show-context-text
```

to print the final structured messages, rendered prompt, decoded tokenized
input IDs, and token accounting used by generation. This is request-time model
input, not hidden chain-of-thought. In `synthesize` mode each generated pass has
its own input.

Add:

```text
--trace-json path/to/trace.json
```

to save structured runtime events.

A typical runtime trace looks like:

```text
[checkpoint] checkpoints/03_dpo
[stage] dpo
[inference] mode=chat
[retrieve] candidates=10 selected=2 sufficiency=sufficient
[runtime] sufficiency=sufficient coverage=0.80 supporting_chunks=2
[evidence] chunks=2 source_text_tokens=334 serialized_evidence_tokens=372 retriever_budget=420
[context] limit=1024 prompt=603 generation_reserve=256 remaining=165
[inference] generating...
```

These lines expose runtime operations. They are not hidden model chain-of-thought.

Sufficiency is a post-retrieval runtime policy:

```text
sufficient -> generate normally
uncertain  -> generate and expose the uncertainty in traces
insufficient -> return a deterministic message without invoking model generation
```

This gate evaluates the current question against the selected evidence. It does
not change candidate scores, heading reranking, or retrieval ordering.

## 1.6 Try the experimental evidence workspace

For chat checkpoints:

```powershell
python -m src.runtime_chat `
  --checkpoint checkpoints/03_dpo `
  --reasoning-mode synthesize `
  --show-runtime `
  --show-sources
```

Bash:

```bash
python -m src.runtime_chat \
  --checkpoint checkpoints/03_dpo \
  --reasoning-mode synthesize \
  --show-runtime \
  --show-sources
```

This adds a temporary textual evidence-synthesis step inside the runtime.

It is still request-time state, not a weight update.

## 1.7 Compare model versus system behavior

Use one checkpoint and vary only the runtime around it:

```powershell
python -m src.compare_runtime `
  --checkpoint checkpoints/03_dpo `
  --eval-data guide/dataset/data/eval/guide_eval.jsonl `
  --candidate-k 10 `
  --top-k 3 `
  --max-prompts 3 `
  --include-synthesis
```

Bash:

```bash
python -m src.compare_runtime \
  --checkpoint checkpoints/03_dpo \
  --eval-data guide/dataset/data/eval/guide_eval.jsonl \
  --candidate-k 10 \
  --top-k 3 \
  --max-prompts 3 \
  --include-synthesis
```

The learned weights remain fixed.

Only things such as these change:

```text
query interpretation
retrieved evidence
conversation state
context construction
number of inference passes
runtime orchestration
```

That comparison is one of the main lessons of the repository.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="way-2-smoke"></a>

<details>
<summary><strong>Way 2 - Smoke-test the whole stack</strong></summary>

<br>

Choose this path if you want to know:

> Does the entire repository work on my machine?

The smoke run uses the same code paths as the main pipeline, but with reduced data, a tiny configuration, and minimal updates.

It is a **mechanical test**, not a quality training run.

## 2.1 Run the smoke pipeline

PowerShell:

```powershell
.\scripts\run_smoke_pipeline.ps1
```

Bash:

```bash
bash scripts/run_smoke_pipeline.sh
```

The smoke run exercises:

```text
guide bundle validation
public-data preparation
Base dataset preparation
tokenizer/model plumbing
Base training
SFT training
DPO training
checkpoint loading
inference
stage comparison
```

Expected outputs include:

```text
generated smoke data
checkpoints/smoke/01_base
checkpoints/smoke/02_sft
checkpoints/smoke/03_dpo
console inference/comparison output
```

Do not judge chatbot quality from these checkpoints.

Their role is simply:

```text
same machinery
+ tiny workload
= fast integration check
```

## 2.2 Prepare smoke datasets without training

PowerShell:

```powershell
.\scripts\prepare_base_data.ps1 -Profile test
.\scripts\prepare_sft_data.ps1 -Profile test
.\scripts\prepare_dpo_data.ps1 -Profile test
```

Bash:

```bash
bash scripts/prepare_base_data.sh --profile test
bash scripts/prepare_sft_data.sh --profile test
bash scripts/prepare_dpo_data.sh --profile test
```

This is useful when you are debugging dataset preparation separately from training.

## 2.3 Validate the prepared datasets

```powershell
python scripts/validate_datasets.py all
```

The same command works in Bash:

```bash
python scripts/validate_datasets.py all
```

It checks schemas, IDs, manifests, source isolation, and the stage-specific invariants implemented by the repository.

## 2.4 Validate the runtime

```powershell
python scripts/validate_runtime.py
```

or:

```bash
python scripts/validate_runtime.py
```

If the smoke pipeline and runtime validation pass, move to Way 1 if you only want to explore behavior, Way 3 if you want to reproduce the full training run, or Way 4 if you want to inspect individual mechanisms.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="way-3-pipeline"></a>

<details>
<summary><strong>Way 3 - Rebuild the full pipeline</strong></summary>

<br>

Choose this path if you want:

> one command that reconstructs the complete model lineage.

The pipeline is:

```text
prepare / validate data
        |
        v
train tokenizer
        |
        v
01_base
        |
        v
02_sft
        |
        v
03_dpo
        |
        v
compare stages
```

This path favors **reproducibility and convenience**.

If you want to inspect every causal gate manually, use Way 4 instead.

## 3.1 Run everything

PowerShell:

```powershell
.\scripts\run_pipeline.ps1
```

Bash:

```bash
bash scripts/run_pipeline.sh
```

The pipeline validates the supplied guide bundle, prepares the configured public and guide data, trains the three stages in order, and runs the final checkpoint comparison.

Expected outputs:

```text
data/base/
data/sft/
data/dpo/

tokenizer/

checkpoints/01_base/
checkpoints/02_sft/
checkpoints/03_dpo/

reports/run_pipeline_YYYY-MM-dd_HH-mm-ss.md
```

The launch report records the resolved configuration, hardware, stage settings, checkpoint sizes, metrics, and elapsed time. Failed launches also report completed stages and the failure reason.

Training refuses to silently overwrite existing learned checkpoints.

## 3.2 Run selected stages

`run_pipeline` is also the common entry point for partial training.

PowerShell:

```powershell
.\scripts\run_pipeline.ps1                         # base -> sft -> dpo
.\scripts\run_pipeline.ps1 -Stages base           # base only
.\scripts\run_pipeline.ps1 -Stages base+sft       # base -> sft
.\scripts\run_pipeline.ps1 -Stages sft            # requires 01_base
.\scripts\run_pipeline.ps1 -Stages sft+dpo        # requires 01_base
.\scripts\run_pipeline.ps1 -Stages dpo            # requires 02_sft
```

Bash:

```bash
bash scripts/run_pipeline.sh
bash scripts/run_pipeline.sh --stages base
bash scripts/run_pipeline.sh --stages base+sft
bash scripts/run_pipeline.sh --stages sft
bash scripts/run_pipeline.sh --stages sft+dpo
bash scripts/run_pipeline.sh --stages dpo
```

Use:

```text
-Profile test
```

or:

```text
--profile test
```

for reduced dataset preparation.

Use:

```text
-SkipCompare
```

or:

```text
--skip-compare
```

to omit the final three-checkpoint comparison.

## 3.3 What the pipeline trains

The lineage is intentionally explicit:

```text
01_base
parent: random initialization
objective: causal next-token prediction

02_sft
parent: 01_base
objective: supervised assistant-completion loss

03_dpo
parent: 02_sft
objective: reference-relative preference optimization
```

The architecture, tokenizer contract, and context assumptions remain coherent across one lineage.

What changes between stages is primarily:

```text
training data
training objective
learned parameter values
resulting behavior
```

## 3.4 Dataset roles

The repository separates broad Base learning from post-training.

Conceptually:

```text
BASE
general text + guide exposure
-> broad continuation ability and guide terminology

SFT
guide-grounded demonstrations
-> assistant behavior and guide-question answering

DPO
chosen / rejected answer pairs
-> preference shaping

EVALUATION
held-out guide questions
-> never mixed into training
```

Guide-derived records live under:

```text
guide/dataset/
```

Prepared trainer-facing artifacts live under:

```text
data/
```

The pipeline should not silently rewrite the authored guide source bundle.

## 3.5 Try the resulting assistant

After training:

```powershell
python -m src.infer --checkpoint checkpoints/03_dpo --mode chat
```

Then add retrieval/runtime:

```powershell
python -m src.runtime_chat `
  --checkpoint checkpoints/03_dpo `
  --candidate-k 10 `
  --top-k 3 `
  --show-runtime `
  --show-sources
```

This is an important transition:

```text
training pipeline
ends at 03_dpo

assistant system
starts with 03_dpo
and adds request-time machinery
```

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="way-4-study"></a>

<details>
<summary><strong>Way 4 - Study and probe each stage</strong></summary>

<br>

Choose this path if you want to understand:

> What exactly changed at Base, SFT, and DPO, and how do I know?

This is the most inspectable path.

You can stop after any stage, examine the data and checkpoint, run the evaluators, and continue only after the previous stage passes.

This section intentionally repeats preparation and inference commands from the other paths.

---

## 4.1 Build and inspect `01_base`

### 4.1.1 Prepare Base data

PowerShell:

```powershell
.\scripts\prepare_base_data.ps1
```

Bash:

```bash
bash scripts/prepare_base_data.sh
```

This stage combines the configured public Base corpus with the guide-derived Base documents.

Each logical document is serialized with an explicit EOS boundary:

```text
<document text>
<|eos|>
<next document text>
<|eos|>
```

EOS marks a semantic document boundary, not an arbitrary 1024-token packing boundary.

Expected outputs include:

```text
data/base/public/
data/base/train.txt
data/base/validation.txt
data/base/dataset_manifest.json
```

### 4.1.2 Validate Base data

```powershell
python scripts/validate_datasets.py base
```

Check:

```text
files exist
logical document boundaries are present
source proportions match the manifest
validation isolation is correct
provenance is recorded
```

### 4.1.3 Train the final tokenizer

```powershell
python -m src.train_tokenizer `
  --input data/base/train.txt `
  --output tokenizer `
  --vocab-size 4096 `
  --model-max-length 1024
```

Bash:

```bash
python -m src.train_tokenizer \
  --input data/base/train.txt \
  --output tokenizer \
  --vocab-size 4096 \
  --model-max-length 1024
```

If `tokenizer/` is complete, the command can reuse it. Use `--force` only when you intentionally want to replace it.

### 4.1.4 Pretrain Base

PowerShell:

```powershell
python -m src.pretrain `
  --config configs/tiny_llama.json `
  --tokenizer tokenizer `
  --train-data data/base/train.txt `
  --validation-data data/base/validation.txt `
  --output checkpoints/01_base
```

Bash:

```bash
python -m src.pretrain \
  --config configs/tiny_llama.json \
  --tokenizer tokenizer \
  --train-data data/base/train.txt \
  --validation-data data/base/validation.txt \
  --output checkpoints/01_base
```

### 4.1.5 Inspect Base behavior

```powershell
python -m src.infer --checkpoint checkpoints/01_base --mode completion
```

Useful continuation prompts:

```text
Paris is the capital of
The purpose of pretraining is
Machine learning models are trained by
A Transformer processes a sequence by
A base checkpoint is
```

Do not continue blindly if Base generation is pathologically repetitive or completely incoherent.

The important lesson is that Base is still a **completion model**. It has not yet been trained to behave like a guide assistant.

---

## 4.2 Build and inspect `02_sft`

### 4.2.1 Prepare SFT data

PowerShell:

```powershell
.\scripts\prepare_sft_data.ps1 -GuidePercent 100
```

Bash:

```bash
bash scripts/prepare_sft_data.sh --guide-percent 100
```

The guide-only path is useful when you want to isolate the effect of supervised post-training from unrelated public chat data.

Expected trainer-facing files:

```text
data/sft/train.jsonl
data/sft/validation.jsonl
data/sft/dataset_manifest.json
```

The trainer schema is:

```json
{
  "prompt": [
    {"role": "user", "content": "..."}
  ],
  "completion": [
    {"role": "assistant", "content": "..."}
  ]
}
```

### 4.2.2 Validate SFT data

```powershell
python scripts/validate_datasets.py sft
```

The validator checks prompt/completion structure, assistant boundaries, IDs, source counts, and configured isolation rules.

### 4.2.3 Train SFT

PowerShell:

```powershell
python -m src.posttrain_sft `
  --checkpoint checkpoints/01_base `
  --train-data data/sft/train.jsonl `
  --validation-data data/sft/validation.jsonl `
  --output checkpoints/02_sft
```

Bash:

```bash
python -m src.posttrain_sft \
  --checkpoint checkpoints/01_base \
  --train-data data/sft/train.jsonl \
  --validation-data data/sft/validation.jsonl \
  --output checkpoints/02_sft
```

The SFT checkpoint must have `01_base` as its parent.

### 4.2.4 Run the controlled SFT probe

The repository also keeps a deliberately small diagnostic curriculum.

Its purpose is not to train the best possible chatbot. It is to make SFT failure modes measurable.

The successful contrastive probe uses:

```text
25 concepts
300 training prompts
50 held-out validation prompts
```

It combines:

```text
prompt diversity
+
explicit nearby-concept boundaries
```

The probe is useful for questions such as:

```text
Can the model memorize the mappings?
Does it generalize to unseen paraphrases?
Which concepts are confused?
Did adding contrastive examples improve semantic routing?
```

Evaluate it with:

```powershell
python -m src.eval_sft_probe `
  --checkpoint checkpoints/02_sft `
  --train-data guide/dataset/data/sft/guide_train_sft.jsonl `
  --validation-data guide/dataset/data/sft/guide_validation_sft.jsonl
```

Bash:

```bash
python -m src.eval_sft_probe \
  --checkpoint checkpoints/02_sft \
  --train-data guide/dataset/data/sft/guide_train_sft.jsonl \
  --validation-data guide/dataset/data/sft/guide_validation_sft.jsonl
```

The evaluator uses fresh greedy inference for each example. It does not carry chat history between rows and does not use an external LLM judge.

It reports:

```text
exact canonical-answer matches
correct prototype selections
wrong prototype selections
prototype confusions
first divergence position
next-token probabilities around divergences
```

The probe is intentionally stricter and narrower than ordinary human evaluation.

### 4.2.5 Inspect SFT behavior manually

```powershell
python -m src.infer --checkpoint checkpoints/02_sft --mode chat
```

Try both familiar and fresh formulations:

```text
What is a checkpoint?
Why can I change the prompt without changing the model?
Why isn't the KV cache part of the trained model?
If I quantize a model, did I create a new checkpoint?
How is training different from inference?
```

A useful SFT checkpoint should produce recognizably assistant-like guide answers, even if a very small model still confuses some nearby concepts.

Do not start DPO merely because SFT loss decreased. Continue only when SFT behavior is meaningfully useful.

---

## 4.3 Build and inspect `03_dpo`

### 4.3.1 Prepare DPO data

PowerShell:

```powershell
.\scripts\prepare_dpo_data.ps1
```

Bash:

```bash
bash scripts/prepare_dpo_data.sh
```

The DPO trainer schema is:

```json
{
  "prompt": [
    {"role": "user", "content": "..."}
  ],
  "chosen": [
    {"role": "assistant", "content": "..."}
  ],
  "rejected": [
    {"role": "assistant", "content": "..."}
  ]
}
```

The conceptual role of DPO is narrower than SFT:

```text
SFT
teaches useful response mappings

DPO
changes relative preference among plausible responses
```

DPO should not be expected to manufacture missing SFT capability.

### 4.3.2 Validate DPO data

```powershell
python scripts/validate_datasets.py dpo
```

Check especially:

```text
chosen != rejected
held-out prompts are isolated
pair provenance is present
the preferred answer is actually preferable
```

### 4.3.3 Train DPO

PowerShell:

```powershell
python -m src.posttrain_dpo `
  --checkpoint checkpoints/02_sft `
  --train-data data/dpo/train.jsonl `
  --validation-data data/dpo/validation.jsonl `
  --output checkpoints/03_dpo
```

Bash:

```bash
python -m src.posttrain_dpo \
  --checkpoint checkpoints/02_sft \
  --train-data data/dpo/train.jsonl \
  --validation-data data/dpo/validation.jsonl \
  --output checkpoints/03_dpo
```

The DPO checkpoint must start from `02_sft`.

### 4.3.4 Run the clean DPO probe

The controlled DPO probe uses:

```text
50 train preference pairs
25 held-out validation pairs
25 guide concepts
```

Its purpose is to measure preference movement without hiding behind one training loss.

Run:

```powershell
python -m src.eval_dpo_probe `
  --reference-checkpoint checkpoints/02_sft `
  --dpo-checkpoint checkpoints/03_dpo `
  --train-data guide/dataset/data/dpo/guide_train_dpo.jsonl `
  --validation-data guide/dataset/data/dpo/guide_validation_dpo.jsonl
```

Bash:

```bash
python -m src.eval_dpo_probe \
  --reference-checkpoint checkpoints/02_sft \
  --dpo-checkpoint checkpoints/03_dpo \
  --train-data guide/dataset/data/dpo/guide_train_dpo.jsonl \
  --validation-data guide/dataset/data/dpo/guide_validation_dpo.jsonl
```

The evaluator scores completion tokens only and compares the DPO policy with the frozen SFT reference.

The most useful quantity is the reference-relative preference shift:

```text
[DPO logP(chosen) - DPO logP(rejected)]
-
[SFT logP(chosen) - SFT logP(rejected)]
```

Raw sequence-level chosen/rejected comparisons can be confounded by response length, so do not interpret them alone.

A good DPO run should show:

```text
preference movement toward chosen responses
+
few chosen -> rejected regressions
+
preserved SFT capability
```

### 4.3.5 Re-run the SFT benchmark on DPO

This is an important regression test.

```powershell
python -m src.eval_sft_probe `
  --checkpoint checkpoints/03_dpo `
  --train-data guide/dataset/data/sft/guide_train_sft.jsonl `
  --validation-data guide/dataset/data/sft/guide_validation_sft.jsonl
```

DPO objective success is not enough if SFT behavior collapses.

The useful pattern is:

```text
preference objective improves
while
SFT concept-routing capability is preserved
```

### 4.3.6 Inspect DPO manually

```powershell
python -m src.infer --checkpoint checkpoints/03_dpo --mode chat
```

Compare the same fresh questions against `02_sft`.

Judge:

```text
correctness
directness
precision
concept distinction
coherence
repetition
regression
```

Do not require DPO to reproduce a chosen training answer word for word.

---

## 4.4 Compare the complete training lineage

After all three checkpoints exist:

```powershell
python -m src.compare_stages `
  --base checkpoints/01_base `
  --sft checkpoints/02_sft `
  --assistant checkpoints/03_dpo `
  --eval-data guide/dataset/data/eval/guide_eval.jsonl
```

The comparison is more useful as a lifecycle inspection than as a single winner score.

Ask:

```text
What can Base continue?
What did SFT make answerable?
What did DPO change?
What remains limited by model capacity?
```

Then move horizontally into retrieval and runtime:

```text
03_dpo direct
03_dpo + retrieval
03_dpo + full runtime
```

That separates improvements in learned weights from improvements in the surrounding system.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="repository-map"></a>

<details>
<summary><strong>Repository map</strong></summary>

<br>

```text
guide/fullguide.md
    canonical guide used by local retrieval

guide/dataset/
    authored and audited guide datasets / probes / held-out evaluation

scripts/
    preparation, validation, smoke, and pipeline entry points

src/
    tokenizer, training, inference, retrieval, runtime, evaluators

configs/
    model configurations

tests/
    unit and integration tests

data/
    generated trainer-facing datasets and runtime indexes

checkpoints/
    learned model states

reports/
    pipeline reports and machine-readable evaluations
```

Generated artifacts under `data/`, `checkpoints/`, and `reports/` may be ignored or distributed separately depending on repository policy.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="dataset-model"></a>

<details>
<summary><strong>Dataset model</strong></summary>

<br>

The repository distinguishes three different roles for data.

## Base data

Base pretraining teaches broad next-token structure.

Conceptually:

```text
general educational text
+
guide text
->
causal language-model training
```

The guide Base corpus uses semantic document boundaries. Each logical document receives one explicit EOS marker before packing.

## Post-training data

SFT and DPO shape behavior after Base pretraining.

SFT:

```text
prompt
+
desired assistant completion
```

DPO:

```text
prompt
+
chosen answer
+
rejected answer
```

The post-training data should be guide-grounded and auditable.

## Held-out evaluation

Held-out guide questions are never merged into training.

They are used to compare stages and inspect whether behavior generalizes beyond exact training prompts.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="reference-vs-probes"></a>

<details>
<summary><strong>Reference data versus probes</strong></summary>

<br>

The repository can contain both:

```text
REFERENCE DATASETS
broad enough to train the useful shipped checkpoints

PROBE DATASETS
small controlled experiments for causal diagnosis
```

Do not confuse them.

The 300-row SFT contrastive set and the 50-pair clean DPO set are valuable because they make behavior easy to inspect.

They are diagnostic instruments, not a claim that a few hundred examples are sufficient for the best possible guide chatbot on a larger model.

When the guide receives a new version, regenerate guide-derived data according to:

```text
guide_dataset_specs.md
```

That specification separates:

```text
whole-guide Base exposure
broad reference SFT/DPO data
small stable probe curricula
```

Dataset regeneration should stop before training unless training is explicitly requested.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="retrieval-runtime-model"></a>

<details>
<summary><strong>Retrieval and runtime model</strong></summary>

<br>

Retrieval is intentionally local and deterministic.

It reads:

```text
guide/fullguide.md
```

and writes/reuses runtime index artifacts under:

```text
data/runtime/retrieval/
```

Retrieval can change:

```text
evidence in the prompt
selected source passages
available request context
```

It does not change:

```text
checkpoint weights
architecture
tokenizer vocabulary
```

The runtime can additionally maintain:

```text
conversation history
context budgets
selected evidence
temporary evidence synthesis
KV cache
```

For the tiny chat checkpoint, `user-context` is the default runtime policy:
recent user turns can contextualize retrieval and the current question, but
previous assistant generations are not inserted into the model context.
`full` and `none` remain available for explicit comparisons.

Human-facing source output keeps full heading paths, chunk IDs, scores, and
selection reasons. Model-facing evidence uses compact markers such as
`[Source 1: KV Cache]`. The runtime retains a mapping from each marker to full
provenance and reports raw passage tokens separately from serialized evidence
tokens. Context serialization is runtime engineering; it does not modify the
checkpoint.

These state types should not be conflated:

| State | Created by | Lifetime | Learned weight update? |
|---|---|---|---:|
| Checkpoint parameters | training | persistent | yes, during training |
| Retrieved chunks | runtime | request/session | no |
| Conversation history | runtime | session | no |
| Evidence workspace | runtime | temporary | no |
| KV cache | inference | temporary | no |

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="hardware-scale"></a>

<details>
<summary><strong>Hardware and scale</strong></summary>

<br>

The repository has two different notions of scale.

## Teaching / probe scale

The tiny model and small datasets are useful when the goal is:

```text
understand the mechanics
run controlled experiments
inspect failure modes
iterate cheaply
```

## Reference checkpoint scale

The shipped reference checkpoints may use a materially larger model and larger guide-grounded post-training datasets when hardware permits.

Readers do not need to reproduce the largest reference training run to use the finished checkpoints.

A useful repository can therefore support all of these at once:

```text
prebuilt reference checkpoints
        -> best reader experience

full pipeline
        -> reproducibility

tiny/probe lineage
        -> education and debugging

smoke profile
        -> mechanical validation
```

Within any one training lineage, keep these coherent:

```text
architecture
tokenizer
model context
training block length
SFT/DPO maximum length
runtime context assumptions
```

Do not silently change them halfway through:

```text
01_base -> 02_sft -> 03_dpo
```

If memory is constrained, reduce microbatch size and use gradient accumulation before changing the semantics of the experiment.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="validation"></a>

<details>
<summary><strong>Validation</strong></summary>

<br>

Validate every prepared dataset:

```powershell
python scripts/validate_datasets.py all
```

Validate runtime/retrieval:

```powershell
python scripts/validate_runtime.py
```

The repository also provides stage-specific evaluators:

```text
src.eval_sft_probe
src.eval_dpo_probe
src.compare_stages
src.compare_runtime
```

They answer different questions. No single metric proves that the chatbot is good.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="restartability"></a>

<details>
<summary><strong>Restartability and repository hygiene</strong></summary>

<br>

Preparation should reuse artifacts only when their source fingerprints, guide hash, generator version, seed, and profile still match.

Use `--force` or `-Force` only for intentional rebuilds.

Training refuses to silently overwrite existing learned checkpoints.

A clean clone should make it clear which artifacts are:

```text
tracked source
downloaded source
generated data
learned checkpoints
runtime indexes
reports
```

If large prebuilt checkpoints are distributed with the project, keep their version and provenance explicit so readers can identify the exact lineage they are using.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="changes-fixed"></a>

<details>
<summary><strong>What changes and what stays fixed?</strong></summary>

<br>

Across one training lineage:

```text
01_base -> 02_sft -> 03_dpo
```

the architecture and tokenizer contract stay fixed.

Training changes:

```text
learned parameter values
```

Different stages also use different:

```text
training objectives
training datasets
```

During ordinary inference, learned weights stay fixed.

Request-time state may still change:

```text
prompt
conversation history
retrieved evidence
activations
generated tokens
KV cache
runtime workspace
```

This distinction is central to both the repository and Part V of the guide.

---

<p align="right"><a href="#top">Back to top</a></p>

</details>

---

<a id="scope-limitations"></a>

<details>
<summary><strong>Scope and limitations</strong></summary>

<br>

`sampleLLM` is a specialized guide assistant and teaching system, not a general-purpose agent platform.

The runtime currently focuses on local guide retrieval and model orchestration. It does not attempt to provide the full tool surface of a frontier AI product.

The project is also intentionally transparent about scale:

```text
same classes of operations
!=
same scale as a frontier model
```

It demonstrates real:

```text
pretraining
supervised fine-tuning
preference optimization
checkpoint lineage
retrieval
runtime state
inference
```

with configurations small enough that motivated readers can inspect and reproduce the lifecycle.

The most important distinction is therefore:

```text
checkpoint
!=
complete assistant
```

The checkpoint supplies learned computation.

The surrounding system supplies request-time evidence, context construction, state, and orchestration.

That is the object this repository is designed to make concrete.

<p align="right"><a href="#top">Back to top</a></p>

</details>
