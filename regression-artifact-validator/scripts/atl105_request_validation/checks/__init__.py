"""Rule-family check modules. Every module in this package is imported so its @check functions register."""

import importlib
import pkgutil


def load_all():
    loaded = []
    for info in pkgutil.iter_modules(__path__):
        if not info.name.startswith("_"):
            importlib.import_module(f"{__name__}.{info.name}")
            loaded.append(info.name)
    return loaded
