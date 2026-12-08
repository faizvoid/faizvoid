from pathlib import Path
from datetime import datetime
import re, math

p = Path("assets/header.svg")
s = p.read_text(encoding="utf-8")

pattern = r'<g id="faizvoid-spider".*</g></svg>'
if not re.search(pattern, s, re.S):
    raise SystemExit("Spider group not found. Header unchanged.")

backup = p.with_name(f"header-before-anatomy-{datetime.now():%Y%m%d-%H%M%S}.svg")
backup.write_text(s, encoding="utf-8")

a = ["""
<g id="faizvoid-spider" pointer-events="none">
<defs>
 <radialGradient id="arachnid-abdomen" cx="32%" cy="25%" r="80%">
  <stop offset="0" stop-color="#82949A"/>
  <stop offset=".22" stop-color="#465961"/>
  <stop offset=".58" stop-color="#17242D"/>
  <stop offset="1" stop-color="#030609"/>
 </radialGradient>
 <radialGradient id="arachnid-head" cx="30%" cy="20%" r="85%">
  <stop offset="0" stop-color="#87999C"/>
  <stop offset=".35" stop-color="#35474F"/>
  <stop offset="1" stop-color="#080E13"/>
 </radialGradient>
 <linearGradient id="arachnid-leg" x2="0.8" y2="1">
  <stop stop-color="#91A5A7"/>
  <stop offset=".3" stop-color="#394A51"/>
  <stop offset=".75" stop-color="#10191F"/>
  <stop offset="1" stop-color="#71868A"/>
 </linearGradient>
</defs>
<animateMotion dur="34s" repeatCount="indefinite" rotate="auto"
 path="M55,105 C190,68 300,112 430,80 S680,60 820,95 S1050,112 1150,75"/>
"""]

# Anatomically arranged four pairs, mirrored across the body.
legs = [
 (-5,-5,-20,-22,-38,-34), (-7,-2,-25,-10,-47,-15),
 (-7,3,-24,13,-44,23), (-4,6,-17,24,-31,40),
 (5,-5,20,-22,38,-34), (7,-2,25,-10,47,-15),
 (7,3,24,13,44,23), (4,6,17,24,31,40)
]

for i,(hx,hy,kx,ky,fx,fy) in enumerate(legs):
    delay = (i % 2) * .28 + (i // 4) * .08
    swing = 13 if i % 2 == 0 else -13
    a.append(f"""
<g id="spider-leg-{i}">
 <path d="M{hx},{hy} L{kx},{ky} L{fx},{fy}"
       fill="none" stroke="#030609" stroke-width="5"
       stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M{hx},{hy} L{kx},{ky} L{fx},{fy}"
       fill="none" stroke="url(#arachnid-leg)" stroke-width="3.1"
       stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M{hx},{hy} L{kx},{ky}"
       fill="none" stroke="#C0D0CE" stroke-opacity=".35" stroke-width=".8"/>
 <circle cx="{hx}" cy="{hy}" r="3" fill="#17242B" stroke="#84999B" stroke-width=".8"/>
 <circle cx="{kx}" cy="{ky}" r="2.2" fill="#273A42" stroke="#A1B2B1" stroke-width=".7"/>
 <g fill="none" stroke="#A9B9B8" stroke-opacity=".5" stroke-width=".55">
  <path d="M{kx},{ky} l-4,-5 M{kx},{ky} l4,5"/>
  <path d="M{fx},{fy} l-5,-3 M{fx},{fy} l5,3"/>
 </g>
 <animateTransform attributeName="transform" type="rotate"
  values="0 {hx} {hy};{swing} {hx} {hy};0 {hx} {hy};{-swing} {hx} {hy};0 {hx} {hy}"
  dur="1.15s" begin="{delay}s" repeatCount="indefinite"/>
</g>
""")

a.append("""
<g id="spider-body">
 <animateTransform attributeName="transform" type="translate"
  values="0,0;0,-1.2;0,0;0,1;0,0" dur="1.15s" repeatCount="indefinite"/>
 <!-- Abdomen -->
 <ellipse cx="-9" cy="5" rx="16" ry="13"
  fill="url(#arachnid-abdomen)" stroke="#879A9D" stroke-opacity=".65" stroke-width="1"/>
 <ellipse cx="-14" cy="0" rx="7" ry="4" fill="#D0DEDC" opacity=".13"/>
 <path d="M-23,4 Q-10,-5 4,2 M-22,9 Q-10,2 5,8 M-18,14 Q-8,8 0,13"
  fill="none" stroke="#9BAEAD" stroke-opacity=".4" stroke-width=".8"/>
 <!-- Cephalothorax -->
 <ellipse cx="9" cy="-3" rx="10" ry="8.5"
  fill="url(#arachnid-head)" stroke="#91A4A5" stroke-opacity=".65" stroke-width=".9"/>
 <path d="M2,-8 Q9,-14 16,-7" fill="none" stroke="#D1DEDB" stroke-opacity=".3"/>
 <!-- Multiple eyes -->
 <g fill="#020609" stroke="#A5B7B7" stroke-width=".65">
  <circle cx="2" cy="-8" r="1.8"/>
  <circle cx="7" cy="-10" r="2.6"/>
  <circle cx="13" cy="-9" r="2.3"/>
  <circle cx="17" cy="-5" r="1.5"/>
  <circle cx="3" cy="-3" r="1.1"/>
  <circle cx="8" cy="-2" r="1.1"/>
 </g>
 <g fill="#F0FFFF">
  <circle cx="6.2" cy="-11" r=".75"/>
  <circle cx="12.2" cy="-10" r=".65"/>
  <circle cx="1.5" cy="-8.6" r=".5"/>
 </g>
 <!-- Pedipalps -->
 <g fill="none" stroke="#9A887B" stroke-width="1.5" stroke-linecap="round">
  <path d="M12,4 Q18,7 15,11"/>
  <path d="M7,5 Q3,8 6,11"/>
 </g>
 <!-- Fine body hairs -->
 <g stroke="#C2CECC" stroke-opacity=".55" stroke-width=".55">
""")

for i in range(36):
    t = 2 * math.pi * i / 36
    x = -9 + 14 * math.cos(t)
    y = 5 + 11 * math.sin(t)
    a.append(f'<path d="M{x:.2f},{y:.2f} l{2*math.cos(t):.2f},{2*math.sin(t):.2f}"/>')

a.append("""
 </g>
</g>
</g>
</g></svg>
""")

new = "".join(a)
result, n = re.subn(pattern, new, s, count=1, flags=re.S)
if n != 1:
    raise SystemExit("Replacement failed. Original header unchanged.")

p.write_text(result, encoding="utf-8")
print("Spider anatomy updated.")
print("Eight articulated legs:", result.count('id="spider-leg-'))
print("Backup:", backup)
print("Ocean and profile text preserved.")
