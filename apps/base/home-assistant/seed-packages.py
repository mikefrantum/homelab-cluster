"""Ensure /config/packages/ambient_weather.yaml is loaded by Home Assistant."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

CONFIG = Path("/config/configuration.yaml")
PACKAGES = Path("/config/packages")
SEED = Path("/seed/ambient_weather.yaml")
INCLUDE = "packages: !include_dir_named packages"


def ensure_packages_include() -> None:
    text = CONFIG.read_text() if CONFIG.exists() else ""
    if "include_dir_named packages" in text:
        return
    if re.search(r"(?m)^homeassistant:\s*$", text):
        text = re.sub(
            r"(?m)^homeassistant:\s*$",
            "homeassistant:\n  " + INCLUDE,
            text,
            count=1,
        )
    elif re.search(r"(?m)^homeassistant:\s*\n", text):
        text = re.sub(
            r"(?m)^(homeassistant:\s*\n)",
            r"\1  " + INCLUDE + "\n",
            text,
            count=1,
        )
    else:
        text = "homeassistant:\n  " + INCLUDE + "\n\n" + text
    CONFIG.write_text(text)


def main() -> None:
    PACKAGES.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SEED, PACKAGES / "ambient_weather.yaml")
    ensure_packages_include()
    print("seeded ambient_weather package")


if __name__ == "__main__":
    main()
