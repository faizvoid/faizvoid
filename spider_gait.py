from pathlib import Path
from datetime import datetime
import xml.etree.ElementTree as ET

p = Path("assets/header.svg")
ET.register_namespace("", "http://www.w3.org/2000/svg")
tree = ET.parse(p)
root = tree.getroot()
ns = "http://www.w3.org/2000/svg"

for node in list(root):
    if node.attrib.get("id") == "faizvoid-spider":
        root.remove(node)

backup = Path(f"assets/header-before-walking-gait-{datetime.now():%Y%m%d-%H%M%S}.svg")
backup.write_bytes(p.read_bytes())

def add(parent, tag, attrs=None):
    return ET.SubElement(parent, f"{{{ns}}}{tag}", attrs or {})

spider = add(root, "g", {
    "id": "faizvoid-spider",
    "pointer-events": "none"
})

# Crawl across the banner
add(spider, "animateMotion", {
    "dur": "30s",
    "repeatCount": "indefinite",
    "rotate": "0",
    "path": "M 50,100 C 180,70 300,115 430,82 S 690,60 820,95 S 1050,110 1150,75"
})

# Silk thread
add(spider, "path", {
    "d": "M0,-90 L0,-20",
    "stroke": "#B9E9E4",
    "stroke-width": "0.8",
    "opacity": "0.65",
    "fill": "none"
})

# Eight legs, each with its own gait phase.
# Alternating phase offsets approximate a spider's coordinated walking cycle.
legs = [
    (-5,-7,-18,-22,-35,-29,-42,-37,0),
    (-7,-3,-25,-10,-42,-13,-48,-20,0.5),
    (-7,3,-24,11,-39,20,-45,29,0),
    (-5,7,-17,22,-29,32,-34,41,0.5),
    (5,-7,18,-22,35,-29,42,-37,0.5),
    (7,-3,25,-10,42,-13,48,-20,0),
    (7,3,24,11,39,20,45,29,0.5),
    (5,7,17,22,29,32,34,41,0),
]

for i, (hx,hy,kx,ky,tx,ty,fx,fy,phase) in enumerate(legs):
    side = -1 if hx < 0 else 1
    leg = add(spider, "g", {
        "transform": f"translate({hx} {hy})",
        "fill": "none",
        "stroke": "#111C24",
        "stroke-width": "3",
        "stroke-linecap": "round",
        "stroke-linejoin": "round"
    })

    # Upper and lower leg segments
    add(leg, "path", {
        "d": f"M0,0 L{kx-hx},{ky-hy} L{tx-hx},{ty-hy} L{fx-hx},{fy-hy}"
    })

    # Joint highlights
    for x,y in [(kx-hx,ky-hy),(tx-hx,ty-hy)]:
        add(leg, "circle", {
            "cx": str(x), "cy": str(y), "r": "1.8",
            "fill": "#45646B", "stroke": "#70D9C9",
            "stroke-width": "0.5"
        })

    # Leg lift and swing
    add(leg, "animateTransform", {
        "attributeName": "transform",
        "type": "translate",
        "values": "0,0;0,-5;0,0;0,1;0,0",
        "keyTimes": "0;0.25;0.5;0.75;1",
        "dur": "0.9s",
        "begin": f"{phase * 0.9}s",
        "repeatCount": "indefinite",
        "additive": "sum"
    })

    # Forward and backward leg sweep
    add(leg, "animateTransform", {
        "attributeName": "transform",
        "type": "rotate",
        "values": f"0 0 0;{side*13} 0 0;0 0 0;{side*-13} 0 0;0 0 0",
        "keyTimes": "0;0.25;0.5;0.75;1",
        "dur": "0.9s",
        "begin": f"{phase * 0.9}s",
        "repeatCount": "indefinite",
        "additive": "sum"
    })

# Body with subtle walking bob
body = add(spider, "g", {"id": "spider-body"})
add(body, "animateTransform", {
    "attributeName": "transform",
    "type": "translate",
    "values": "0,0;0,-1.4;0,0;0,1;0,0",
    "keyTimes": "0;0.25;0.5;0.75;1",
    "dur": "0.9s",
    "repeatCount": "indefinite"
})

# Abdomen
add(body, "ellipse", {
    "cx": "0", "cy": "12", "rx": "11", "ry": "15",
    "fill": "#080F15", "stroke": "#5A8185",
    "stroke-width": "1.1"
})
add(body, "path", {
    "d": "M-7,7 Q0,2 7,7 M-8,13 Q0,8 8,13 M-6,19 Q0,15 6,19",
    "fill": "none", "stroke": "#4A9B91",
    "stroke-width": "0.8", "opacity": "0.65"
})

# Cephalothorax
add(body, "ellipse", {
    "cx": "0", "cy": "-8", "rx": "8.5", "ry": "10",
    "fill": "#17242D", "stroke": "#71959A",
    "stroke-width": "1"
})

# Eyes and front appendages
for x,y in [(-4,-13),(-1,-15),(2,-15),(5,-13)]:
    add(body, "circle", {
        "cx": str(x), "cy": str(y), "r": "1.2",
        "fill": "#A2F4E7"
    })

for side in [-1,1]:
    add(body, "path", {
        "d": f"M{side*4},-4 Q{side*9},-2 {side*7},3",
        "fill": "none", "stroke": "#293F48",
        "stroke-width": "2", "stroke-linecap": "round"
    })

tree.write(p, encoding="utf-8", xml_declaration=True)
ET.parse(p)

print("Coordinated spider walking animation installed.")
print("Eight independent leg cycles and alternating gait phases.")
print("Body bob and continuous crawling preserved.")
print("Backup:", backup)
