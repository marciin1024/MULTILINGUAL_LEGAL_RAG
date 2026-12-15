"""Typed, validated project configuration loaded from YAML."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

Language = Literal["en", "pl", "it"]

DEFAULT_CONFIG_PATH = Path("config/default.yaml")


class _StrictModel(BaseModel):
    """Base for all config sections: unknown keys are errors, values are read-only."""

    model_config = ConfigDict(extra="forbid", frozen=True)


class PathsConfig(_StrictModel):
    raw: Path
    processed: Path
    testset: Path
    cache: Path
    results: Path


class Config(_StrictModel):
    seed: int
    languages: tuple[Language, ...] = Field(min_length=1)
    paths: PathsConfig


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> Config:
    """Read a YAML file and validate it against the Config schema."""
    with path.open(encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    return Config.model_validate(raw)
