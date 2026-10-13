"""Executable end-to-end smoke test for all required lifecycle transitions."""

import os
from pathlib import Path
import shutil
import subprocess

import pytest

from src.checkpoint_manifest import validate_lineage


@pytest.mark.integration
def test_complete_smoke_pipeline(smoke_root: Path) -> None:
    """Run on request; otherwise validate the smoke artifacts already produced."""

    if os.environ.get("SAMPLELLM_RUN_SMOKE") == "1":
        if smoke_root.exists():
            pytest.fail(
                f"Requested smoke root already exists: {smoke_root}. "
                "Remove it explicitly before asking pytest for a clean integration run."
            )
        environment = os.environ.copy()
        environment["SMOKE_ROOT"] = str(smoke_root)
        # Windows users can run the integration test entirely from PowerShell;
        # do not accidentally resolve Windows' optional WSL `bash.exe`. POSIX
        # environments continue to exercise the Bash workflow.
        if os.name == "nt":
            pwsh = shutil.which("pwsh")
            if pwsh is None:
                pytest.fail("PowerShell 7 (pwsh) is required for the Windows smoke integration test")
            command = [
                pwsh,
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                "scripts/run_smoke_pipeline.ps1",
                "-SmokeRoot",
                str(smoke_root),
            ]
        else:
            command = ["bash", "scripts/run_smoke_pipeline.sh"]
        subprocess.run(
            command,
            check=True,
            env=environment,
            cwd=Path(__file__).resolve().parents[1],
        )
    required = [smoke_root / name for name in ("01_base", "02_sft", "03_dpo")]
    if not all((path / "stage_manifest.json").is_file() for path in required):
        pytest.skip("Set SAMPLELLM_RUN_SMOKE=1 or run scripts/run_smoke_pipeline.sh")
    validate_lineage(required)
