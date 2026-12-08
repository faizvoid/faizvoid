from pathlib import Path
from datetime import datetime
import xml.etree.ElementTree as ET

p = Path("assets/header.svg")
ET.register_namespace("", "http://www.w3.org/2000/svg")
tree = ET.parse(p)
root = tree.getroot()
ns = "http://www.w3.org/2000/svg"

backup = Path(f"assets/header-before-spider-v4-{datetime.now():%Y%m%d-%H%M%S}.svg")
backup.write_bytes(p.read_bytes())

for node in list(root):
    if node.attrib.get("id") == "faizvoid-spider":
        root.remove(node)

def add(parent, tag, attrs=None):
    return ET.SubElement(parent, f"{{{ns}}}{tag}", attrs or {})

spider = add(root, "g", {
    "id": "faizvoid-spider",
    "pointer-events": "none"
})

# Continuous crawling path
add(spider, "animateMotion", {
    "dur": "30s",
    "repeatCount": "indefinite",
    "rotate": "0",
    "path": "M 55,105 C 190,68 300,112 430,80 S 680,60 820,95 S 1050,112 1150,75"
})

# Silk thread
add(spider, "path", {
    "d": "M0,-83 Q2,-55 0,-23",
    "stroke": "#C6EAE5",
    "stroke-width": "0.8",
    "opacity": "0.7",
    "fill": "none"
})

# Gait phase: alternating groups of four legs
legs = [
    (-5,-7,-18,-20,-34,-28,-43,-37,0.00),
    (-7,-3,-24,-9,-40,-12,-49,-19,0.50),
    (-7,3,-23,10,-39,19,-46,28,0.00),
    (-5,7,-17,20,-29,31,-36,40,0.50),
    (5,-7,18,-20,34,-28,43,-37,0.50),
    (7,-3,24,-9,40,-12,49,-19,0.00),
    (7,3,23,10,39,19,46,28,0.50),
    (5,7,17,20,29,31,36,40,0.00),
]

for i, (hx,hy,kx,ky,tx,ty,fx,fy,phase) in enumerate(legs):
    side = -1 if hx < 0 else 1

    hip = add(spider, "g", {"id": f"spider-leg-{i}"})

    # Hip pivot and first segment
    add(hip, "path", {
        "d": f"M{hx},{hy} L{kx},{ky}",
        "fill": "none",
        "stroke": "#0A1118",
        "stroke-width": "3.2",
        "stroke-linecap": "round"
    })

    # Hip joint
    add(hip, "circle", {
        "cx": str(hx), "cy": str(hy), "r": "2.8",
        "fill": "#243942",
        "stroke": "#6AAFA8",
        "stroke-width": "0.7"
    })

    # Knee and distal segment
    lower = add(hip, "g", {"id": f"spider-knee-{i}"})

    add(lower, "path", {
        "d": f"M{kx},{ky} L{tx},{ty} L{fx},{fy}",
        "fill": "none",
        "stroke": "#111B23",
        "stroke-width": "2.7",
        "stroke-linecap": "round",
        "stroke-linejoin": "round"
    })

    add(lower, "path", {
        "d": f"M{kx},{ky} L{tx},{ty}",
        "fill": "none",
        "stroke": "#49646C",
        "stroke-width": "0.8",
        "opacity": "0.8"
    })

    add(lower, "circle", {
        "cx": str(kx), "cy": str(ky), "r": "2.2",
        "fill": "#263D45",
        "stroke": "#78CFC1",
        "stroke-width": "0.65"
    })

    add(lower, "circle", {
        "cx": str(tx), "cy": str(ty), "r": "1.5",
        "fill": "#17252C",
        "stroke": "#558E89",
        "stroke-width": "0.5"
    })

    # Hip swing: stance and recovery
    add(hip, "animateTransform", {
        "attributeName": "transform",
        "type": "rotate",
        "values": f"0 {hx} {hy};{side*11} {hx} {hy};{side*11} {hx} {hy};0 {hx} {hy};{side*-5} {hx} {hy};0 {hx} {hy}",
        "keyTimes": "0;0.12;0.42;0.5;0.75;1",
        "dur": "0.9s",
        "begin": f"{phase*0.9}s",
        "repeatCount": "indefinite"
    })

    # Knee flexion and extension
    add(lower, "animateTransform", {
        "attributeName": "transform",
        "type": "rotate",
        "values": f"0 {kx} {ky};{side*17} {kx} {ky};{side*17} {kx} {ky};0 {kx} {ky};{side*-8} {kx} {ky};0 {kx} {ky}",
        "keyTimes": "0;0.12;0.42;0.5;0.75;1",
        "dur": "0.9s",
        "begin": f"{phase*0.9}s",
        "repeatCount": "indefinite"
    })

# Body group
body = add(spider, "g", {"id": "spider-body"})

add(body, "animateTransform", {
    "attributeName": "transform",
    "type": "translate",
    "values": "0,0;0,-1.3;0,0;0,1.1;0,0",
    "keyTimes": "0;0.25;0.5;0.75;1",
    "dur": "0.9s",
    "repeatCount": "indefinite"
})

# Abdomen with glossy highlights
add(body, "ellipse", {
    "cx": "0", "cy": "12",
    "rx": "12", "ry": "16",
    "fill": "#080E14",
    "stroke": "#66878B",
    "stroke-width": "1"
})

add(body, "path", {
    "d": "M-7,4 Q-1,0 6,5 M-9,11 Q0,5 9,11 M-7,19 Q0,14 7,19",
    "fill": "none",
    "stroke": "#418E86",
    "stroke-width": "0.8",
    "opacity": "0.65"
})

add(body, "ellipse", {
    "cx": "-4", "cy": "6",
    "rx": "2.8", "ry": "7",
    "fill": "#B5F0E7",
    "opacity": "0.12"
})

# Cephalothorax
add(body, "ellipse", {
    "cx": "0", "cy": "-8",
    "rx": "8.5", "ry": "10",
    "fill": "#17232C",
    "stroke": "#71989B",
    "stroke-width": "1"
})

# Multiple eyes
for x,y,r in [
    (-5,-13,1.2), (-2,-15,1.0), (2,-15,1.0),
    (5,-13,1.2), (-3,-10,0.8), (3,-10,0.8)
]:
    add(body, "circle", {
        "cx": str(x), "cy": str(y),
        "r": str(r), "fill": "#A6F4E7"
    })

# Pedipalps
for side in (-1,1):
    add(body, "path", {
        "d": f"M{side*4},-4 Q{side*9},-2 {side*7},3",
        "fill": "none",
        "stroke": "#344D54",
        "stroke-width": "2",
        "stroke-linecap": "round"
    })

tree.write(p, encoding="utf-8", xml_declaration=True)
ET.parse(p)

print("SPIDER V4 INSTALLED")
print("8 legs: independent hip and knee articulation")
print("Alternating four-leg support phases")
print("Detailed abdomen, eyes, joints and pedipalps")
print("Backup:", backup)
