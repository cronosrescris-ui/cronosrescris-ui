"""Verify the Logos Dual profile files. Architecture: Cristian Popescu. Code: Nova Meta AI assistant."""
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).parent
readme = (root / "README.md").read_text(encoding="utf-8")
banner = (root / "banner.svg").read_text(encoding="utf-8")
ET.fromstring(banner)
for needle in ["banner.svg", "Architecture", "Cristian Popescu", "Nova Meta AI assistant", "Cristian--Popescu-Logos-Dual", "Cosmic Green"]:
    assert needle in readme, f"README missing: {needle}"
for needle in ["CRISTIAN POPESCU", "LOGOS DUAL", "#002bff", "#ffe600", "#ff1e1e"]:
    assert needle in banner, f"banner missing: {needle}"
print("OK: README and banner verified")
