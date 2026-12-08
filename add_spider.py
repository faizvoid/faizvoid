from pathlib import Path
from datetime import datetime
import xml.etree.ElementTree as ET

p = Path("assets/header.svg")
ET.register_namespace("", "http://www.w3.org/2000/svg")

tree = ET.parse(p)
root = tree.getroot()
ns = "http://www.w3.org/2000/svg"

if root.attrib.get("viewBox") != "0 0 1200 360":
    raise SystemExit("Unexpected header dimensions. Aborted.")

if any(e.attrib.get("id") == "faizvoid-spider" for e in root.iter()):
    raise SystemExit("Spider already exists. No duplicate added.")

backup = Path(f"assets/header-before-spider-{datetime.now():%Y%m%d-%H%M%S}.svg")
backup.write_bytes(p.read_bytes())

def el(parent, tag, attrs=None):
    return ET.SubElement(parent, f"{{{ns}}}{tag}", attrs or {})

spider = el(root, "g", {
    "id": "faizvoid-spider",
    "pointer-events": "none"
})

# Fine silk thread
el(spider, "path", {
    "d": "M 0 -70 L 0 -13",
    "stroke": "#B9F5EA",
    "stroke-width": "1.2",
    "opacity": "0.8",
    "fill": "none"
})

# Spider movement across the upper banner
el(spider, "animateMotion", {
    "dur": "22s",
    "repeatCount": "indefinite",
    "rotate": "0",
    "path": "M 45,88 C 180,35 290,118 420,75 S 680,35 790,82 S 1030,115 1160,58"
})

# Soft cyan glow
el(spider, "ellipse", {
    "cx": "0", "cy": "0", "rx": "23", "ry": "17",
    "fill": "#22D3EE", "opacity": "0.13"
})

# Eight articulated legs
legs = [
    ("M -7,-5 Q -19,-13 -27,-24", -22),
    ("M -9,-2 Q -24,-5 -33,-13", 18),
    ("M -8,3 Q -23,9 -31,20", -18),
    ("M -5,7 Q -16,19 -22,28", 20),
    ("M 7,-5 Q 19,-13 27,-24", 22),
    ("M 9,-2 Q 24,-5 33,-13", -18),
    ("M 8,3 Q 23,9 31,20", 18),
    ("M 5,7 Q 16,19 22,28", -20),
]

for index, (d, angle) in enumerate(legs):
    leg = el(spider, "path", {
        "d": d,
        "fill": "none",
        "stroke": "#101820",
        "stroke-width": "3.2",
        "stroke-linecap": "round"
    })
    el(leg, "animateTransform", {
        "attributeName": "transform",
        "attributeType": "XML",
        "type": "rotate",
        "values": f"0 0 0;{angle} 0 0;0 0 0",
        "dur": f"{0.65 + (index % 3) * 0.12:.2f}s",
        "repeatCount": "indefinite",
        "begin": f"{index * 0.07:.2f}s"
    })

# Abdomen and head
el(spider, "ellipse", {
    "cx": "0", "cy": "5", "rx": "10", "ry": "13",
    "fill": "#071018",
    "stroke": "#22D3EE",
    "stroke-width": "1.3"
})
el(spider, "ellipse", {
    "cx": "0", "cy": "-10", "rx": "7", "ry": "7",
    "fill": "#101820",
    "stroke": "#72E8D8",
    "stroke-width": "1"
})

# Eyes
for x in (-2.5, 2.5):
    el(spider, "circle", {
        "cx": str(x), "cy": "-12",
        "r": "1.2", "fill": "#7CF7E8"
    })

tree.write(p, encoding="utf-8", xml_declaration=True)

# Verify generated SVG remains valid XML
ET.parse(p)
print("SUCCESS: Animated spider added.")
print("Backup:", backup)
print("Header dimensions preserved: 1200 x 360")
print("Spider: 8 legs, silk thread, cyan details, 22-second crawl.")
print("No Git commit or push performed.")
