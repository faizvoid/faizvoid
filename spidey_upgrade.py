from pathlib import Path
from datetime import datetime
import re

p = Path("assets/header.svg")
s = p.read_text(encoding="utf-8")

pattern = r'<g id="faizvoid-spider".*</g></svg>'
if not re.search(pattern, s, re.S):
    raise SystemExit("Spider group not found. No changes made.")

backup = p.with_name(
    f"header-before-spidey-{datetime.now():%Y%m%d-%H%M%S}.svg"
)
backup.write_text(s, encoding="utf-8")

parts = ["""
<g id="faizvoid-spider" pointer-events="none">
<defs>
 <radialGradient id="spidey-red" cx="30%" cy="25%">
  <stop offset="0" stop-color="#FF7777"/>
  <stop offset=".5" stop-color="#E32636"/>
  <stop offset="1" stop-color="#810D20"/>
 </radialGradient>
 <linearGradient id="spidey-blue" x2="0" y2="1">
  <stop stop-color="#53B9FF"/>
  <stop offset=".45" stop-color="#0865C5"/>
  <stop offset="1" stop-color="#092B70"/>
 </linearGradient>
</defs>

<animateMotion dur="34s" repeatCount="indefinite" rotate="auto"
 path="M55,105 C190,68 300,112 430,80 S680,60 820,95 S1050,112 1150,75"/>

<!-- Eight superhero-style articulated legs -->
"""]

legs = [
(-6,-5,-20,-22,-39,-34),(-7,-2,-26,-10,-48,-15),
(-7,3,-25,13,-45,24),(-5,6,-18,24,-32,40),
(6,-5,20,-22,39,-34),(7,-2,26,-10,48,-15),
(7,3,25,13,45,24),(5,6,18,24,32,40)
]

for i,(hx,hy,kx,ky,fx,fy) in enumerate(legs):
    blue = i in (1,2,5,6)
    color = "url(#spidey-blue)" if blue else "url(#spidey-red)"
    delay = (i % 2) * .25
    swing = 12 if i % 2 == 0 else -12

    parts.append(f"""
<g id="spidey-leg-{i}">
 <path d="M{hx},{hy} L{kx},{ky} L{fx},{fy}"
  fill="none" stroke="#080D19" stroke-width="5.8"
  stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M{hx},{hy} L{kx},{ky} L{fx},{fy}"
  fill="none" stroke="{color}" stroke-width="3.8"
  stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M{hx},{hy} L{kx},{ky}"
  fill="none" stroke="#FFFFFF" stroke-opacity=".24" stroke-width=".8"/>
 <circle cx="{kx}" cy="{ky}" r="2.2" fill="#111827"
  stroke="#E8F5FF" stroke-width=".6"/>
 <animateTransform attributeName="transform" type="rotate"
  values="0 {hx} {hy};{swing} {hx} {hy};0 {hx} {hy};{-swing} {hx} {hy};0 {hx} {hy}"
  dur="1.1s" begin="{delay}s" repeatCount="indefinite"/>
</g>
""")

parts.append("""
<!-- Red-and-blue superhero body -->
<g id="spidey-body">
 <animateTransform attributeName="transform" type="translate"
  values="0,0;0,-1.5;0,0;0,1;0,0"
  dur="1.1s" repeatCount="indefinite"/>

<!-- Abdomen -->
<ellipse cx="-9" cy="5" rx="17" ry="14"
 fill="url(#spidey-red)" stroke="#090D18" stroke-width="1.5"/>

<!-- Abdomen web pattern -->
<g fill="none" stroke="#190F19" stroke-width=".8" opacity=".9">
 <path d="M-9,5 L-22,-3 M-9,5 L-24,5 M-9,5 L-21,14
 M-9,5 L-9,-9 M-9,5 L3,-5 M-9,5 L7,5 M-9,5 L2,16"/>
 <path d="M-20,-1 Q-9,-5 0,-1 M-23,5 Q-9,1 5,6
 M-19,12 Q-8,8 1,12"/>
</g>

<!-- Blue thorax -->
<path d="M-1,-5 Q5,-13 15,-8 Q22,-2 16,8
 Q9,13 1,5 Z"
 fill="url(#spidey-blue)" stroke="#090D18" stroke-width="1.5"/>

<!-- Red mask -->
<path d="M4,-11 Q12,-16 19,-8 Q23,-1 17,5
 Q10,10 3,3 Q-1,-3 4,-11Z"
 fill="url(#spidey-red)" stroke="#080D19" stroke-width="1.3"/>

<!-- Mask web lines -->
<g fill="none" stroke="#260E18" stroke-width=".65">
 <path d="M11,-12 L9,5 M4,-10 L19,1 M2,-5 L20,-5
 M5,1 L17,-10 M8,-13 Q12,-7 19,-8"/>
</g>

<!-- White Spidey eyes -->
<path d="M5,-7 Q9,-12 12,-8 L10,-2 Q7,-1 5,-7Z"
 fill="#F7FFFF" stroke="#07101D" stroke-width=".8"/>
<path d="M14,-8 Q19,-11 20,-5 L15,-2 Q12,-4 14,-8Z"
 fill="#F7FFFF" stroke="#07101D" stroke-width=".8"/>

<!-- Small chest spider emblem -->
<g transform="translate(-7,5)" stroke="#10101A"
 stroke-width="1.1" fill="#111827" stroke-linecap="round">
 <ellipse rx="2.2" ry="3.2"/>
 <path d="M-1,-2 L-5,-5 L-7,-4 M1,-2 L5,-5 L7,-4
 M-2,0 L-6,1 L-7,4 M2,0 L6,1 L7,4
 M-1,2 L-3,6 M1,2 L3,6"/>
</g>
</g>
</g>
</g></svg>
""")

new = "".join(parts)
result, count = re.subn(pattern, new, s, count=1, flags=re.S)

if count != 1:
    raise SystemExit("Replacement failed. Original header preserved.")

p.write_text(result, encoding="utf-8")
print("Spidey-inspired spider installed.")
print("Backup:", backup)
print("Header updated:", p)
print("Ocean animation and existing text preserved.")
