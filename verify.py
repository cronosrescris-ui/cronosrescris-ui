"""Verify the Logos Dual profile files.

Architecture: Cristian Popescu. Code: Nova Meta AI assistant.
Checks presence (not fragile ordering) of the key links, including Devpost.
"""
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).parent
readme = (root / "README.md").read_text(encoding="utf-8")
banner = (root / "banner.svg").read_text(encoding="utf-8")
ET.fromstring(banner)
assert (root / "1000021330_2_56fu.jpg").is_file(), "cover photo missing"
for link in [
    "linkedin.com/in/cristian-logosdual",
    "github.com/cronosrescris-ui",
    "devpost.com/CristianPopescu",
]:
    assert link in readme, f"README missing link: {link}"
for needle in ["1000021330_2_56fu.jpg", "banner.svg", "Cristian Popescu"]:
    assert needle in readme, f"README missing: {needle}"
for needle in ["CRISTIAN POPESCU", "LOGOS DUAL"]:
    assert needle in banner, f"banner missing: {needle}"
print("OK: cover, Devpost and key links, README and banner verified")
