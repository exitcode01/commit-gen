import json
import os
from pathlib import Path

_DEFAULTS = {
    "model": "qwen/qwen3-30b-a3b:free",
    "max_diff_chars": 8000,
}

def load_config() -> dict:
    config = dict(_DEFAULTS)
    for path in [Path.home() / ".commitgen.json", Path(".commitgen.json")]:
        if path.exists():
            config.update(json.loads(path.read_text()))
    return config

def get_api_key() -> str:
    key = os.getenv("OPENROUTER_API_KEY") or load_config().get("api_key", "")
    if not key:
        raise ValueError("OPENROUTER_API_KEY is not set")
    return key

def get_model() -> str:
    return load_config().get("model", _DEFAULTS["model"])

def get_max_diff_chars() -> int:
    return int(load_config().get("max_diff_chars", _DEFAULTS["max_diff_chars"]))
