import json
from pathlib import Path

import pytest

from deployment.assets import BASE, FINGERPRINT, base_revision, check_revision


def test_base_manifest_must_match(tmp_path):
    p = tmp_path / "manifest.json"
    manifest = {"stage": "pretrained", "source_model_id": BASE,
                "source_revision": "a" * 40,
                "tokenizer": {"fingerprint": FINGERPRINT}}
    p.write_text(json.dumps(manifest), encoding="utf-8")
    assert base_revision(p) == "a" * 40
    manifest["tokenizer"]["fingerprint"] = "wrong"
    p.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="tokenizer"):
        base_revision(p)


@pytest.mark.parametrize("revision", ["main", "", None, "a" * 39])
def test_no_mutable_revision(revision):
    with pytest.raises(ValueError):
        check_revision(revision)


def test_bundle_allowlist(tmp_path):
    from deployment.publish import build_bundle
    dest = build_bundle(tmp_path / "bundle")
    assert (dest / "app.py").is_file()
    assert (dest / "src/infer.py").is_file()
    assert (dest / "THIRD_PARTY_LICENSES.md").is_file()
    assert not (dest / "trained_models").exists()
    assert not (dest / "geography").exists()
    assert not (dest / "src/train.py").exists()
