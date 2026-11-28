"""Shared paths for tests that inspect the optional generated smoke lineage."""

from pathlib import Path
import os

import pytest


@pytest.fixture
def smoke_root() -> Path:
    return Path(os.environ.get("SAMPLELLM_CHECKPOINT_ROOT", "checkpoints/smoke"))


@pytest.fixture
def complete_smoke_root(smoke_root: Path) -> Path:
    required = [smoke_root / name for name in ("00_pretrained", "01_cpt", "02_sft", "03_dpo")]
    if not all((path / "stage_manifest.json").is_file() for path in required):
        pytest.skip("Run the staged pipeline and set SAMPLELLM_CHECKPOINT_ROOT=checkpoints to enable integration checks")
    return smoke_root
