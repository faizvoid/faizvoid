from pathlib import Path
from datetime import datetime
import xml.etree.ElementTree as ET

p = Path("assets/header.svg")
ET.register_namespace("", "http://www.w3.org/2000/svg")
tree = ET.parse(p)
root = tree.getroot()
ns = "http://www.w3.org/2000/svg"

# Remove only the previous spider
for node in list(root):
    if node.attrib.get("id") == "faizvoid-spider":
        root.remove(node)

backup = Path(f"assets/header-before-realistic-spider-{datetime.now():%Y%m%d-%H%M%S}.svg")
backup.write_bytes(p.read_bytes())

def add(parent, tag, attrs=None):
    return ET.SubElement(parent, f"{{{ns}}}{tag}", attrs or {})

spider = add(root, "g", {"id": "faizvoid-spider", "pointer-events": "none"})

# Natural crawling route
add(spider, "animateMotion", {
    "dur": "26s",
    "repeatCount": "indefinite",
    "rotate": "0",
    "path": "M 55,82 C 180,55 270,105 390,76 S 630,48 760,82 S 990,108 1150,62"
})

# Silk thread
add(spider, "path", {
    "d": "M0,-78 C1,-57 -1,-38 0,-19",
    "fill": "none",
    "stroke": "#C7E9E7",
    "stroke-width": "0.8",
    "opacity": "0.8"
})

# Leg pairs: four on each side, with knees and pointed feet
leg_data = [
    (-5,-8,-17,-20,-35,-28,-40,-35),
    (-7,-3,-23,-10,-39,-13,-45,-20),
    (-7,3,-23,8,-38,17,-43,25),
    (-5,8,-17,20,-30,29,-34,38),
    (5,-8,17,-20,35,-28,40,-35),
    (7,-3,23,-10,39,-13,45,-20),
    (7,3,23,8,38,17,43,25),
    (5,8,17,20,30,29,34,38),
]

for i, (x,y,kx,ky,tx,ty,fx,fy) in enumerate(leg_data):
    side = -1 if x < 0 else 1
    g = add(spider, "g", {
        "fill": "none",
        "stroke": "#10171C",
        "stroke-width": "3.1",
        "stroke-linecap": "round",
        "stroke-linejoin": "round"
    })
    add(g, "path", {"d": f"M{x},{y} L{kx},{ky} L{tx},{ty} L{fx},{fy}"})
    add(g, "path", {
        "d": f"M{x},{y} L{kx},{ky}",
        "stroke": "#40535B",
        "stroke-width": "1.1"
    })
    add(g, "circle", {
        "cx": str(kx), "cy": str(ky), "r": "2.4",
        "fill": "#263C45", "stroke": "#75DCCF", "stroke-width": "0.6"
    })
    add(g, "circle", {
        "cx": str(tx), "cy": str(ty), "r": "1.4",
        "fill": "#17242B", "stroke": "#5AA99F", "stroke-width": "0.5"
    })
    add(g, "animateTransform", {
        "attributeName": "transform",
        "type": "rotate",
        "values": f"0 0 0;{side * (7 if i % 2 == 0 else -7)} 0 0;0 0 0",
        "dur": f"{0.75 + (i % 4) * 0.09:.2f}s",
        "repeatCount": "indefinite",
        "begin": f"{i * 0.055:.2f}s",
        "additive": "sum"
    })

# Main body shadow and cephalothorax
add(spider, "ellipse", {
    "cx": "0", "cy": "1", "rx": "12", "ry": "17",
    "fill": "#02070B", "opacity": "0.45"
})
add(spider, "ellipse", {
    "cx": "0", "cy": "-8", "rx": "8.5", "ry": "10",
    "fill": "#17232C", "stroke": "#64818A", "stroke-width": "1"
})
add(spider, "ellipse", {
    "cx": "-2", "cy": "-11", "rx": "3", "ry": "4",
    "fill": "#B7EDE4", "opacity": "0.12"
})

# Glossy abdomen
add(spider, "ellipse", {
    "cx": "0", "cy": "12", "rx": "11.5", "ry": "16",
    "fill": "#071017", "stroke": "#56747B", "stroke-width": "1.1"
})
add(spider, "path", {
    "d": "M-7,7 Q-1,-1 7,6 Q10,14 4,23 Q-3,27 -8,17 Z",
    "fill": "#18313A", "opacity": "0.85"
})
add(spider, "path", {
    "d": "M-6,8 Q0,4 6,9 M-7,14 Q0,10 7,14 M-5,20 Q0,17 5,20",
    "stroke": "#52A99F", "stroke-width": "0.8",
    "fill": "none", "opacity": "0.65"
})
add(spider, "ellipse", {
    "cx": "-4", "cy": "5", "rx": "3", "ry": "7",
    "fill": "#B9F7EB", "opacity": "0.10"
})

# Eight subtle eyes
for x,y,r in [(-4,-13,1.3),(-1,-15,1.1),(2,-15,1.1),(5,-13,1.3),
              (-3,-10,0.8),(3,-10,0.8)]:
    add(spider, "circle", {
        "cx": str(x), "cy": str(y), "r": str(r),
        "fill": "#9AF6E7", "opacity": "0.9"
    })

# Pedipalps / front appendages
for side in (-1,1):
    add(spider, "path", {
        "d": f"M{side*4},-5 Q{side*8},-2 {side*7},2",
        "fill": "none", "stroke": "#263B43",
        "stroke-width": "2", "stroke-linecap": "round"
    })

# Small body bob
add(spider, "animateTransform", {
    "attributeName": "transform",
    "type": "translate",
    "values": "0,0;0,1.8;0,0;0,-1.2;0,0",
    "dur": "1.4s",
    "repeatCount": "indefinite",
    "additive": "sum"
})

tree.write(p, encoding="utf-8", xml_declaration=True)
ET.parse(p)

print("REALISTIC SPIDER INSTALLED")
print("Eight articulated legs with visible joints")
print("Glossy abdomen, body markings and multiple eyes")
print("Alternating leg animation and natural body movement")
print("Backup:", backup)
