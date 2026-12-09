# Geography chatbot deployment progress

2026-12-09 — Deployment implementation prepared from sampleLLM main
`da310a3f623e192cb50b8ba4f22b1f1b18d7547b`.

| Step | Owner | Status |
|---|---|---|
| Inspect release and training/inference contract | AI | Complete |
| Create isolated deployment code, instructions and tests | AI | Implemented; accepted locally by user |
| Resolve local lock, package exact adapter, validate Gradio | User | Validated per user report; lockfile not yet on remote |
| Create private ZeroGPU Space and credentials | User | Pending |
| Upload private assets and serving code | User | Pending |
| Verify actual ZeroGPU startup and successive requests | User | Pending |
| Approve public access | User | Pending |

The original DPO base revision is not present in the committed adapter
manifest. Read the original local pretrained manifest when packaging.
The deployment candidate uses BF16 without quantization and CPU PEFT loading
before CUDA transfer. No local execution, dependency resolution, checkpoint
byte verification, or HF publication has been performed by this chat.
Follow [README.md](README.md) for all commands.

## Local validation

User confirmed local deployment works. Exact test count, base revision, receipt
digest and timings were not supplied. The deployment-specific uv.lock was not
present on remote main at inspection; commit it from the validated checkout.
Proceed to private ZeroGPU publication using the existing script. Do not
retrain, merge or quantize the adapter. Remote compatibility remains untested.

Next: create private Gradio Space GeographyChatbot (Blank, MIT, ZeroGPU),
authenticate with the existing write token, then run deployment.publish as
documented in README.md. Create a separate scoped read token for its assets.
