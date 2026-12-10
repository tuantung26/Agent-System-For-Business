from functools import lru_cache

from yaml import safe_load

from .settings import ROOT


@lru_cache
def read_config(filename):
    with (ROOT / "configs" / filename).open(encoding="utf-8") as file:
        return safe_load(file)
