from pathlib import Path

import pytest
from pydantic import ValidationError

from aiact.config import load_config


def test_default_config_loads() -> None:
    cfg = load_config()
    assert cfg.languages == ("en", "pl", "it")
    assert cfg.paths.raw == Path("data/raw")


def test_unknown_key_is_rejected(tmp_path: Path) -> None:
    bad = tmp_path / "bad.yaml"
    bad.write_text(
        "seed: 1\n"
        "languages: [en]\n"
        "sead: 2\n"  # typo must fail, not be silently ignored
        "paths: {raw: a, processed: b, testset: c, cache: d, results: e}\n",
        encoding="utf-8",
    )
    with pytest.raises(ValidationError, match="sead"):
        load_config(bad)


def test_unsupported_language_is_rejected(tmp_path: Path) -> None:
    bad = tmp_path / "bad.yaml"
    bad.write_text(
        "seed: 1\n"
        "languages: [en, de]\n"
        "paths: {raw: a, processed: b, testset: c, cache: d, results: e}\n",
        encoding="utf-8",
    )
    with pytest.raises(ValidationError):
        load_config(bad)
