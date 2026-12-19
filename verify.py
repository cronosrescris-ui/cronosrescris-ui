"""Verify the Logos Dual profile files. Architecture: Cristian Popescu. Code: Nova Meta AI assistant."""
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).parent
readme = (root / "README.md").read_text(encoding="utf-8")
banner = (root / "banner.svg").read_text(encoding="utf-8")
ET.fromstring(banner)
assert (root / "1000021330_2_56fu.jpg").is_file(), "cover photo missing"
links = [
    "https://www.linkedin.com/in/cristian-logosdual",
    "https://github.com/cronosrescris-ui",
    "https://aercerantik.wixsite.com/cristian-popescu-log",
    "https://cristianpopescu.webnode.ro/",
    "https://cristianpopescu.webnode.ro/b2b-architecture-licensing/",
    "https://muse.ai/s/q-resonance-logos-dual-xoc7dxtxhxz9cnq/vzbasHnrt5ZcmqU9g_JKgJt0T-R-7SyRVf6t_x4ZC8Q",
    "https://muse.ai/s/logos-dual-radical-zero-xixh7dxyxmasxirs/4_dEctHsTYTEVDAv2bEI0HucQtMJ0Zgdly1SfBNbBjw",
    "https://buymeacoffee.com/aercerantif/e/611223",
    "https://devpost.com/CristianPopescu?ref_content=user-portfolio&ref_feature=portfolio&ref_medium=global-nav",
]
positions = []
for link in links:
    assert link in readme, f"README missing link: {link}"
    positions.append(readme.index(link))
assert positions == sorted(positions), "README links are not in the required order (LinkedIn first)"
for needle in ["1000021330_2_56fu.jpg", "banner.svg", "Architecture", "Cristian Popescu", "Nova Meta AI assistant", "Cosmic Green"]:
    assert needle in readme, f"README missing: {needle}"
for needle in ["CRISTIAN POPESCU", "LOGOS DUAL", "#002bff", "#ffe600", "#ff1744", "animateMotion"]:
    assert needle in banner, f"banner missing: {needle}"
print("OK: cover, links in order, README and animated banner verified")
