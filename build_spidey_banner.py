from pathlib import Path
from datetime import datetime

p = Path("assets/header.svg")
p.parent.mkdir(parents=True, exist_ok=True)

if p.exists():
    backup = p.with_name(
        f"header-before-full-spidey-redesign-{datetime.now():%Y%m%d-%H%M%S}.svg"
    )
    backup.write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
    print("Previous banner backed up:", backup)

svg = r'''<svg xmlns="http://www.w3.org/2000/svg"
 width="1200" height="360" viewBox="0 0 1200 360">

<defs>
 <linearGradient id="bg" x2="1" y2="1">
  <stop stop-color="#080D20"/>
  <stop offset=".5" stop-color="#11152D"/>
  <stop offset="1" stop-color="#06162D"/>
 </linearGradient>
 <radialGradient id="redGlow">
  <stop stop-color="#F42B46" stop-opacity=".45"/>
  <stop offset="1" stop-color="#F42B46" stop-opacity="0"/>
 </radialGradient>
 <radialGradient id="blueGlow">
  <stop stop-color="#087DEB" stop-opacity=".5"/>
  <stop offset="1" stop-color="#087DEB" stop-opacity="0"/>
 </radialGradient>
 <linearGradient id="suitRed" x2=".8" y2="1">
  <stop stop-color="#FF5365"/>
  <stop offset=".45" stop-color="#D51235"/>
  <stop offset="1" stop-color="#690D27"/>
 </linearGradient>
 <linearGradient id="suitBlue" x2="0" y2="1">
  <stop stop-color="#42B9FF"/>
  <stop offset=".5" stop-color="#0866C8"/>
  <stop offset="1" stop-color="#082B68"/>
 </linearGradient>
 <linearGradient id="title" x2="0" y2="1">
  <stop stop-color="#FFFFFF"/>
  <stop offset="1" stop-color="#A8DFFF"/>
 </linearGradient>
 <filter id="glow">
  <feGaussianBlur stdDeviation="5" result="blur"/>
  <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
 </filter>
</defs>

<!-- Background -->
<rect width="1200" height="360" fill="url(#bg)"/>
<ellipse cx="180" cy="90" rx="390" ry="280" fill="url(#blueGlow)"/>
<ellipse cx="1030" cy="200" rx="390" ry="300" fill="url(#redGlow)"/>

<!-- Stars -->
<g fill="#D7EEFF">
 <circle cx="70" cy="45" r="1.5"/>
 <circle cx="220" cy="90" r="1"/>
 <circle cx="410" cy="35" r="1.3"/>
 <circle cx="550" cy="300" r="1"/>
 <circle cx="850" cy="55" r="1.5"/>
 <circle cx="1100" cy="45" r="1"/>
 <circle cx="1160" cy="280" r="1.4"/>
 <circle cx="720" cy="110" r="1"/>
</g>

<!-- City skyline -->
<g fill="#080F20" opacity=".9">
 <path d="M0 300V245H35V220H65V270H95V235H125V285H155V210H185V300Z"/>
 <path d="M830 300V260H860V220H885V270H915V190H945V300Z"/>
 <path d="M950 300V245H980V215H1010V260H1040V180H1075V300Z"/>
 <path d="M1080 300V235H1110V205H1140V250H1170V220H1200V300Z"/>
</g>

<!-- Glowing building windows -->
<g fill="#3B91C9" opacity=".6">
 <path d="M160 225h5v5h-5zm12 0h5v5h-5zm-12 14h5v5h-5zm12 0h5v5h-5z"/>
 <path d="M920 210h5v5h-5zm12 0h5v5h-5zm-12 14h5v5h-5zm12 0h5v5h-5z"/>
</g>

<!-- Large web in background -->
<g fill="none" stroke="#77B9E8" stroke-opacity=".23">
 <path d="M0 0L600 180L1200 0M0 120L600 180L1200 120
 M0 240L600 180L1200 240M200 0L600 180L1000 0
 M0 360L600 180L1200 360"/>
 <path d="M0 60Q300 170 600 180Q900 170 1200 60
 M0 180Q300 180 600 180Q900 180 1200 180
 M0 300Q300 190 600 180Q900 190 1200 300"/>
</g>

<!-- Animated web strands -->
<g fill="none" stroke="#70C7FF" stroke-width="1.5" filter="url(#glow)">
 <path d="M0 0Q350 150 600 180Q900 190 1200 0">
  <animate attributeName="stroke-opacity"
   values=".15;.8;.15" dur="4s" repeatCount="indefinite"/>
 </path>
 <path d="M1200 0Q850 160 600 180Q300 200 0 360">
  <animate attributeName="stroke-opacity"
   values=".7;.15;.7" dur="5s" repeatCount="indefinite"/>
 </path>
</g>

<!-- Character shadow -->
<ellipse cx="930" cy="302" rx="110" ry="17"
 fill="#000" opacity=".5"/>

<!-- Generic spider-superhero silhouette -->
<g id="hero" transform="translate(925 170) rotate(-12)">
 <animateTransform attributeName="transform" type="translate"
  values="925 170;925 164;925 170" dur="3s" repeatCount="indefinite"/>

 <!-- Rear legs -->
 <g fill="none" stroke="#080E20" stroke-width="17"
  stroke-linecap="round" stroke-linejoin="round">
  <path d="M-32 22L-90 54L-137 91"/>
  <path d="M-30 35L-72 92L-112 117"/>
  <path d="M32 22L91 54L139 87"/>
  <path d="M30 35L75 91L116 117"/>
 </g>
 <g fill="none" stroke="url(#suitBlue)" stroke-width="11"
  stroke-linecap="round" stroke-linejoin="round">
  <path d="M-32 22L-90 54L-137 91"/>
  <path d="M-30 35L-72 92L-112 117"/>
  <path d="M32 22L91 54L139 87"/>
  <path d="M30 35L75 91L116 117"/>
 </g>

 <!-- Front legs -->
 <g fill="none" stroke="#080E20" stroke-width="18"
  stroke-linecap="round" stroke-linejoin="round">
  <path d="M-31 -18L-88 -58L-126 -99"/>
  <path d="M-25 -28L-62 -91L-73 -137"/>
  <path d="M31 -18L88 -58L126 -99"/>
  <path d="M25 -28L62 -91L73 -137"/>
 </g>
 <g fill="none" stroke="url(#suitRed)" stroke-width="12"
  stroke-linecap="round" stroke-linejoin="round">
  <path d="M-31 -18L-88 -58L-126 -99"/>
  <path d="M-25 -28L-62 -91L-73 -137"/>
  <path d="M31 -18L88 -58L126 -99"/>
  <path d="M25 -28L62 -91L73 -137"/>
 </g>

 <!-- Torso -->
 <path d="M-38 -30Q-54 -3 -39 37Q0 65 39 37
  Q54 -3 38 -30Q0 -55 -38 -30Z"
  fill="url(#suitBlue)" stroke="#050A19" stroke-width="4"/>

 <!-- Chest -->
 <path d="M-30 -24Q0 -42 30 -24L24 17Q0 38 -24 17Z"
  fill="url(#suitRed)" stroke="#071020" stroke-width="2"/>

 <!-- Spider emblem -->
 <g transform="translate(0 -1)" fill="#07101E"
  stroke="#07101E" stroke-width="3" stroke-linecap="round">
  <ellipse rx="6" ry="12"/>
  <path d="M-3 -7L-19 -17L-24 -12
   M3 -7L19 -17L24 -12
   M-5 -2L-23 -1L-27 7
   M5 -2L23 -1L27 7
   M-4 6L-15 19L-17 24
   M4 6L15 19L17 24"
   fill="none"/>
 </g>

 <!-- Mask -->
 <path d="M-33 -48Q-36 -91 0 -104Q36 -91 33 -48
  Q27 -20 0 -18Q-27 -20 -33 -48Z"
  fill="url(#suitRed)" stroke="#050A19" stroke-width="4"/>

 <!-- Mask web details -->
 <g fill="none" stroke="#450D23" stroke-width="1.4">
  <path d="M0 -103V-20M-27 -83L27 -37M27 -83L-27 -37
   M-32 -60H32M-24 -91Q0 -70 24 -91
   M-30 -47Q0 -65 30 -47"/>
 </g>

 <!-- Expressive white mask eyes -->
 <path d="M-28 -66Q-15 -85 -5 -68L-12 -49Q-23 -48 -28 -66Z"
  fill="#F5FBFF" stroke="#061020" stroke-width="3"/>
 <path d="M28 -66Q15 -85 5 -68L12 -49Q23 -48 28 -66Z"
  fill="#F5FBFF" stroke="#061020" stroke-width="3"/>

 <path d="M-23 -66Q-15 -78 -9 -68"
  fill="none" stroke="#FFFFFF" stroke-width="2"/>
 <path d="M23 -66Q15 -78 9 -68"
  fill="none" stroke="#FFFFFF" stroke-width="2"/>
</g>

<!-- Brand text -->
<g font-family="Arial, Helvetica, sans-serif">
 <text x="78" y="157" font-size="19" letter-spacing="7"
  fill="#69C8FF" font-weight="bold">THE DIGITAL UNIVERSE</text>

 <text x="72" y="222" font-size="70" font-weight="900"
  letter-spacing="3" fill="#000" opacity=".45">FAIZVOID</text>

 <text x="68" y="215" font-size="70" font-weight="900"
  letter-spacing="3" fill="url(#title)" stroke="#2479B8"
  stroke-width="1">FAIZVOID</text>

 <path d="M72 235H520" stroke="#E52C49" stroke-width="3">
  <animate attributeName="stroke-dasharray"
   values="0 450;450 0" dur="3s" repeatCount="indefinite"/>
 </path>

 <text x="74" y="266" font-size="17" letter-spacing="2.5"
  fill="#D5E7F7">EXPLORING TECHNOLOGY, ONE IDEA AT A TIME.</text>

 <text x="74" y="310" font-size="11" letter-spacing="4"
  fill="#65BDF5">CODE  •  CREATE  •  INNOVATE</text>
</g>

<!-- Small animated particles -->
<g fill="#F34B66">
 <circle cx="510" cy="100" r="2">
  <animate attributeName="opacity" values=".2;1;.2"
   dur="2s" repeatCount="indefinite"/>
 </circle>
 <circle cx="700" cy="270" r="2">
  <animate attributeName="opacity" values="1;.2;1"
   dur="3s" repeatCount="indefinite"/>
 </circle>
</g>

</svg>'''

p.write_text(svg, encoding="utf-8")
print("FULL BANNER REPLACED:", p)
print("Dimensions: 1200 x 360")
print("Animated superhero spider theme installed.")
print("No external images or downloads used.")
