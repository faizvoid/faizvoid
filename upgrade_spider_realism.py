from pathlib import Path
from datetime import datetime
import re
import math

file = Path("assets/header.svg")
svg = file.read_text(encoding="utf-8")

if 'id="faizvoid-spider"' not in svg:
    raise SystemExit("Spider group not found. No changes made.")

backup = file.with_name(
    f"header-before-spider-upgrade-{datetime.now():%Y%m%d-%H%M%S}.svg"
)
backup.write_text(svg, encoding="utf-8")

parts = []

parts.append("""
<g id="faizvoid-spider" pointer-events="none">
  <defs>
    <radialGradient id="spider-abdomen" cx="35%" cy="28%" r="75%">
      <stop offset="0%" stop-color="#71818A"/>
      <stop offset="28%" stop-color="#293943"/>
      <stop offset="68%" stop-color="#101820"/>
      <stop offset="100%" stop-color="#03070B"/>
    </radialGradient>
    <radialGradient id="spider-head" cx="35%" cy="25%" r="80%">
      <stop offset="0%" stop-color="#647984"/>
      <stop offset="45%" stop-color="#263640"/>
      <stop offset="100%" stop-color="#080E14"/>
    </radialGradient>
    <linearGradient id="spider-leg-shine" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#91A1A5"/>
      <stop offset="35%" stop-color="#26353E"/>
      <stop offset="75%" stop-color="#080E13"/>
      <stop offset="100%" stop-color="#65777D"/>
    </linearGradient>
  </defs>

  <animateMotion dur="34s" repeatCount="indefinite"
    rotate="auto"
    path="M 55,105 C 190,68 300,112 430,80 S 680,60 820,95 S 1050,112 1150,75"/>

  <g id="spider-walk">
""")

# Eight legs: four on each side, each with two articulated segments.
for side in (-1, 1):
    for i in range(4):
        y = -13 + i * 9
        hip_x = side * 7
        knee_x = side * (22 + (1 if i in (0,3) else 0))
        foot_x = side * (39 + (i % 2) * 5)
        knee_y = y + (-15 + i * 10)
        foot_y = knee_y + (-12 if i < 2 else 12)
        idx = (0 if side < 0 else 4) + i
        delay = (idx % 2) * 0.22 + (i // 2) * 0.11
        direction = -1 if (idx % 2 == 0) else 1

        parts.append(f"""
    <g id="spider-leg-{idx}">
      <path d="M {hip_x},{y} L {knee_x},{knee_y} L {foot_x},{foot_y}"
        fill="none" stroke="#03070B" stroke-width="5.2"
        stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M {hip_x},{y} L {knee_x},{knee_y} L {foot_x},{foot_y}"
        fill="none" stroke="url(#spider-leg-shine)" stroke-width="3.1"
        stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M {hip_x},{y} L {knee_x},{knee_y}"
        fill="none" stroke="#A0B1B5" stroke-opacity=".35"
        stroke-width=".8"/>
      <circle cx="{hip_x}" cy="{y}" r="3.1"
        fill="#17242D" stroke="#71868C" stroke-width=".8"/>
      <circle cx="{knee_x}" cy="{knee_y}" r="2.3"
        fill="#263943" stroke="#9BAEB0" stroke-width=".7"/>
      <g stroke="#9BAEB0" stroke-opacity=".48" stroke-width=".55">
        <path d="M {knee_x-2},{knee_y-2} l -4,-5"/>
        <path d="M {knee_x+2},{knee_y+2} l 4,5"/>
        <path d="M {foot_x-2},{foot_y-2} l -5,-4"/>
        <path d="M {foot_x+1},{foot_y+1} l 5,3"/>
      </g>
      <animateTransform attributeName="transform" type="rotate"
        values="0 {hip_x} {y};{direction*12} {hip_x} {y};0 {hip_x} {y};{-direction*9} {hip_x} {y};0 {hip_x} {y}"
        dur="1.15s" begin="{delay}s" repeatCount="indefinite"/>
    </g>
""")

parts.append("""
    <g id="spider-body">
      <animateTransform attributeName="transform" type="translate"
        values="0,0;0,-1.4;0,0;0,1;0,0"
        dur="1.15s" repeatCount="indefinite"/>

      <!-- Abdomen -->
      <ellipse cx="-9" cy="3" rx="17" ry="13"
        fill="url(#spider-abdomen)" stroke="#87999D" stroke-opacity=".55"
        stroke-width="1"/>
      <ellipse cx="-14" cy="-2" rx="7" ry="4"
        fill="#C0D0D0" opacity=".13"/>
      <path d="M-23,1 Q-12,-8 2,-2 M-22,7 Q-10,0 5,5 M-18,12 Q-8,7 0,10"
        fill="none" stroke="#9AAEB0" stroke-opacity=".38"
        stroke-width=".8"/>

      <!-- Fine abdomen hairs -->
      <g stroke="#B6C3C2" stroke-opacity=".52" stroke-width=".55"
         fill="none">
""")

# Fine hairs around the abdomen, generated deterministically.
for i in range(28):
    angle = (i / 28) * math.pi * 2
    x1 = -9 + math.cos(angle) * 13
    y1 = 3 + math.sin(angle) * 9
    x2 = x1 + math.cos(angle) * 3
    y2 = y1 + math.sin(angle) * 3
    parts.append(f'<path d="M{x1:.1f},{y1:.1f} l{(x2-x1):.1f},{(y2-y1):.1f}"/>')

parts.append("""
      </g>

      <!-- Cephalothorax -->
      <ellipse cx="8" cy="-3" rx="10.5" ry="9.5"
        fill="url(#spider-head)" stroke="#89999D" stroke-opacity=".6"
        stroke-width=".9"/>
      <path d="M1,-7 Q8,-13 15,-7"
        fill="none" stroke="#C0D0D0" stroke-opacity=".25"
        stroke-width="1.2"/>

      <!-- Eight reflective eyes -->
      <g fill="#020609" stroke="#A5B7B9" stroke-width=".65">
        <circle cx="2" cy="-8" r="2.2"/>
        <circle cx="7" cy="-10" r="2.8"/>
        <circle cx="13" cy="-9" r="2.5"/>
        <circle cx="17" cy="-5" r="1.6"/>
        <circle cx="1" cy="-3" r="1.3"/>
        <circle cx="5" cy="-2" r="1.2"/>
      </g>
      <g fill="#E7FFFF">
        <circle cx="6.2" cy="-11" r=".8"/>
        <circle cx="12.2" cy="-10" r=".7"/>
        <circle cx="1.5" cy="-8.7" r=".6"/>
      </g>

      <!-- Pedipalps and mouthparts -->
      <g fill="none" stroke="#927E72" stroke-width="1.5"
         stroke-linecap="round">
        <path d="M12,4 Q17,7 15,11"/>
        <path d="M7,5 Q3,8 6,11"/>
      </g>
    </g>
  </g>
</g>
""")

new_group = "".join(parts) + "</svg>"

updated, count = re.subn(
    r'<g id="faizvoid-spider".*</g></svg>',
    new_group,
    svg,
    count=1,
    flags=re.S
)

if count != 1:
    raise SystemExit("Could not safely replace spider group. Original preserved.")

file.write_text(updated, encoding="utf-8")

print("Spider upgraded.")
print("Backup:", backup)
print("Header:", file)
print("Ocean animation and existing text were preserved.")
