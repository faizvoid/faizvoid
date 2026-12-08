from pathlib import Path
from datetime import datetime
import xml.etree.ElementTree as ET

p = Path("assets/header.svg")
p.parent.mkdir(exist_ok=True)

if p.exists():
    backup = p.with_name(
        f"header-before-cinematic-{datetime.now():%Y%m%d-%H%M%S}.svg"
    )
    backup.write_bytes(p.read_bytes())
    print("Backup created:", backup.name)

svg = r'''<svg xmlns="http://www.w3.org/2000/svg"
width="1200" height="360" viewBox="0 0 1200 360">

<defs>
 <linearGradient id="night" x2="0.8" y2="1">
  <stop stop-color="#030713"/>
  <stop offset=".55" stop-color="#111D35"/>
  <stop offset="1" stop-color="#030713"/>
 </linearGradient>
 <linearGradient id="armor" x2=".8" y2="1">
  <stop stop-color="#8EDBFF"/>
  <stop offset=".2" stop-color="#176BB5"/>
  <stop offset=".55" stop-color="#092B59"/>
  <stop offset="1" stop-color="#020B20"/>
 </linearGradient>
 <linearGradient id="crimson" x2=".6" y2="1">
  <stop stop-color="#FF8B94"/>
  <stop offset=".25" stop-color="#EC2847"/>
  <stop offset=".65" stop-color="#A00C31"/>
  <stop offset="1" stop-color="#390719"/>
 </linearGradient>
 <linearGradient id="silver" x2="0" y2="1">
  <stop stop-color="#FFFFFF"/>
  <stop offset=".5" stop-color="#C3E9FF"/>
  <stop offset="1" stop-color="#5686B4"/>
 </linearGradient>
 <radialGradient id="blueLight">
  <stop stop-color="#138DFF" stop-opacity=".6"/>
  <stop offset="1" stop-color="#138DFF" stop-opacity="0"/>
 </radialGradient>
 <radialGradient id="redLight">
  <stop stop-color="#FF173E" stop-opacity=".5"/>
  <stop offset="1" stop-color="#FF173E" stop-opacity="0"/>
 </radialGradient>
 <filter id="soft">
  <feGaussianBlur stdDeviation="12"/>
 </filter>
 <filter id="shine">
  <feGaussianBlur stdDeviation="3" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
 </filter>
 <pattern id="micro" width="9" height="9" patternUnits="userSpaceOnUse">
  <path d="M0 9L9 0" stroke="#B5E8FF" stroke-opacity=".12"/>
 </pattern>
</defs>

<!-- CINEMATIC ENVIRONMENT -->
<rect width="1200" height="360" fill="url(#night)"/>
<ellipse cx="970" cy="170" rx="300" ry="230"
 fill="url(#redLight)"/>
<ellipse cx="770" cy="200" rx="280" ry="210"
 fill="url(#blueLight)"/>

<!-- Distant skyline -->
<g fill="#050B19">
 <path d="M0 360V230H35V190H75V250H105V170H145V360Z"/>
 <path d="M130 360V250H165V205H205V230H235V160H280V360Z"/>
 <path d="M690 360V255H735V190H770V230H805V145H850V360Z"/>
 <path d="M840 360V220H880V180H915V225H950V135H1000V360Z"/>
 <path d="M990 360V240H1030V190H1065V225H1100V155H1145V360Z"/>
 <path d="M1120 360V235H1160V195H1200V360Z"/>
</g>

<!-- Atmospheric windows -->
<g fill="#75C9FF" opacity=".55">
 <path d="M108 190h5v9h-5zm15 0h5v9h-5zm-15 20h5v9h-5zm15 0h5v9h-5z"/>
 <path d="M250 180h5v8h-5zm15 0h5v8h-5zm-15 18h5v8h-5z"/>
 <path d="M810 170h5v9h-5zm15 0h5v9h-5zm-15 20h5v9h-5z"/>
 <path d="M970 160h5v9h-5zm15 0h5v9h-5zm-15 20h5v9h-5z"/>
</g>

<!-- Rooftop atmosphere -->
<path d="M0 315Q300 295 600 318T1200 310V360H0Z"
 fill="#020714"/>
<path d="M0 316Q300 296 600 318T1200 310"
 fill="none" stroke="#2377AE" opacity=".45"/>

<!-- Large architectural web -->
<g fill="none" stroke="#77BCEB" stroke-opacity=".17">
 <path d="M1200 0L950 170L1200 360M1050 0L950 170L1100 360
 M900 0L950 170L1000 360"/>
 <path d="M950 170Q1090 80 1200 90M950 170Q1090 170 1200 180
 M950 170Q1090 270 1200 280"/>
</g>

<!-- HERO: humanoid crouching silhouette -->
<g id="hero">
 <animateTransform attributeName="transform" type="translate"
 values="0 0;0 -2;0 0" dur="4s" repeatCount="indefinite"/>

 <!-- Rear leg -->
 <path d="M888 205Q855 239 835 270L790 295"
 fill="none" stroke="#020713" stroke-width="39"
 stroke-linecap="round"/>
 <path d="M888 205Q855 239 835 270L790 295"
 fill="none" stroke="url(#armor)" stroke-width="29"
 stroke-linecap="round"/>
 <path d="M790 295L745 298"
 fill="none" stroke="url(#crimson)" stroke-width="23"
 stroke-linecap="round"/>
 <path d="M820 266L842 279M802 282L823 294"
 stroke="#8CCEFF" stroke-opacity=".5" stroke-width="2"/>

 <!-- Forward leg -->
 <path d="M961 213Q1000 237 1022 271L1070 292"
 fill="none" stroke="#020713" stroke-width="40"
 stroke-linecap="round"/>
 <path d="M961 213Q1000 237 1022 271L1070 292"
 fill="none" stroke="url(#crimson)" stroke-width="30"
 stroke-linecap="round"/>
 <path d="M1070 292L1115 293"
 fill="none" stroke="url(#armor)" stroke-width="23"
 stroke-linecap="round"/>
 <path d="M1000 248L1021 262M1013 264L1034 278"
 stroke="#FFB5C0" stroke-opacity=".55" stroke-width="2"/>

 <!-- Torso outer silhouette -->
 <path d="M898 119Q929 99 971 117L1000 165
 Q1015 205 982 239Q942 252 900 229
 Q871 190 883 151Z"
 fill="#020817" stroke="#020D21" stroke-width="5"/>

 <!-- Blue torso side armor -->
 <path d="M899 124Q877 157 890 194L919 225
 Q933 211 942 190L934 123Z"
 fill="url(#armor)" stroke="#06172F" stroke-width="2"/>
 <path d="M970 122Q1002 153 991 195L972 226
 Q955 210 949 188L954 122Z"
 fill="url(#armor)" stroke="#06172F" stroke-width="2"/>

 <!-- Red chest armor -->
 <path d="M923 113Q944 102 962 117L979 170
 Q965 198 944 205Q917 190 905 161Z"
 fill="url(#crimson)" stroke="#45091E" stroke-width="2"/>
 <path d="M916 130L938 184L944 195M965 128L952 182"
 fill="none" stroke="#FFADB9" stroke-opacity=".45" stroke-width="2"/>

 <!-- Chest surface texture -->
 <path d="M923 120Q943 112 960 122L971 170
 Q955 190 942 194Q922 180 913 159Z"
 fill="url(#micro)" opacity=".8"/>

 <!-- Spider-inspired chest emblem -->
 <g transform="translate(943 157)" fill="#091321"
 stroke="#091321" stroke-width="3" stroke-linecap="round">
  <ellipse rx="5" ry="12"/>
  <path d="M-3 -6L-17 -17L-23 -11M3 -6L17 -17L23 -11
  M-5 0L-23 0L-28 8M5 0L23 0L28 8
  M-4 6L-15 19L-18 24M4 6L15 19L18 24"
  fill="none"/>
 </g>

 <!-- Left arm -->
 <path d="M902 135Q867 145 844 175L819 194"
 fill="none" stroke="#020817" stroke-width="31"
 stroke-linecap="round"/>
 <path d="M902 135Q867 145 844 175L819 194"
 fill="none" stroke="url(#armor)" stroke-width="23"
 stroke-linecap="round"/>
 <path d="M819 194L797 188"
 fill="none" stroke="url(#crimson)" stroke-width="19"
 stroke-linecap="round"/>
 <path d="M875 153L886 164L855 184"
 fill="none" stroke="#8EDBFF" stroke-opacity=".5" stroke-width="2"/>

 <!-- Right arm raised -->
 <path d="M978 137Q1010 119 1036 91L1051 64"
 fill="none" stroke="#020817" stroke-width="30"
 stroke-linecap="round"/>
 <path d="M978 137Q1010 119 1036 91L1051 64"
 fill="none" stroke="url(#crimson)" stroke-width="22"
 stroke-linecap="round"/>
 <path d="M1051 64L1058 47"
 fill="none" stroke="url(#armor)" stroke-width="18"
 stroke-linecap="round"/>
 <path d="M1010 116L1027 124"
 stroke="#FFB4C1" stroke-width="2"/>

 <!-- Neck -->
 <path d="M924 112L925 99L958 99L961 121Z"
 fill="#A90D32"/>

 <!-- Mask -->
 <path d="M912 77Q911 39 944 28Q978 40 975 79
 Q972 111 944 118Q916 108 912 77Z"
 fill="url(#crimson)" stroke="#070B17" stroke-width="4"/>

 <!-- Mask sculpting -->
 <path d="M918 50Q944 31 969 50L965 81
 Q944 101 921 81Z"
 fill="url(#micro)" opacity=".7"/>

 <!-- Web pattern -->
 <g fill="none" stroke="#4B1026" stroke-width="1.5">
  <path d="M944 30V116M915 48L972 93M972 48L916 93
  M913 73H974M925 37Q944 56 964 37
  M915 91Q944 71 972 91"/>
 </g>

 <!-- Eyes -->
 <path d="M918 72Q931 53 941 73L934 91Q924 91 918 72Z"
 fill="#F4FBFF" stroke="#071322" stroke-width="3"/>
 <path d="M970 72Q957 53 947 73L954 91Q964 91 970 72Z"
 fill="#F4FBFF" stroke="#071322" stroke-width="3"/>
 <path d="M921 70Q931 58 936 73M967 70Q957 58 952 73"
 fill="none" stroke="#FFF" stroke-width="2"/>

 <!-- Rim lighting -->
 <path d="M893 147Q879 174 897 204"
 fill="none" stroke="#5AC8FF" stroke-width="3"
 opacity=".7" filter="url(#shine)"/>
 <path d="M982 137Q1002 161 986 192"
 fill="none" stroke="#FF4566" stroke-width="3"
 opacity=".7" filter="url(#shine)"/>
</g>

<!-- Wrist web -->
<path d="M1058 47Q1100 15 1150 17T1200 5"
 fill="none" stroke="#E5F7FF" stroke-width="2"
 filter="url(#shine)">
 <animate attributeName="stroke-opacity"
 values=".2;1;.2" dur="3s" repeatCount="indefinite"/>
</path>

<!-- Hero atmospheric light -->
<ellipse cx="950" cy="160" rx="170" ry="180"
 fill="none" stroke="#EA3151" stroke-opacity=".12"
 stroke-width="22" filter="url(#soft)"/>

<!-- BRANDING -->
<g font-family="Arial, Helvetica, sans-serif">
 <text x="69" y="117" font-size="16" font-weight="bold"
 letter-spacing="7" fill="#65C9FF">THE DIGITAL UNIVERSE</text>

 <text x="64" y="206" font-size="76" font-weight="900"
 letter-spacing="2" fill="#000" opacity=".65">FAIZVOID</text>

 <text x="60" y="198" font-size="76" font-weight="900"
 letter-spacing="2" fill="url(#silver)"
 stroke="#287FB8" stroke-width="1.3">FAIZVOID</text>

 <path d="M64 219H590" stroke="#F02A4C" stroke-width="3">
  <animate attributeName="stroke-dasharray"
   values="0 530;530 0" dur="4s" repeatCount="indefinite"/>
 </path>

 <text x="67" y="251" font-size="16" letter-spacing="2"
 fill="#DCEBFA">EXPLORING TECHNOLOGY, ONE IDEA AT A TIME.</text>

 <text x="67" y="291" font-size="11" letter-spacing="4"
 fill="#68C6FF">CODE  •  CREATE  •  INNOVATE</text>
</g>

<!-- Particles -->
<g fill="#E8F7FF">
 <circle cx="610" cy="85" r="1.7">
  <animate attributeName="opacity" values=".1;1;.1"
  dur="2.5s" repeatCount="indefinite"/>
 </circle>
 <circle cx="710" cy="270" r="2">
  <animate attributeName="opacity" values="1;.15;1"
  dur="3s" repeatCount="indefinite"/>
 </circle>
 <circle cx="800" cy="105" r="1.5">
  <animate attributeName="opacity" values=".1;.9;.1"
  dur="2s" repeatCount="indefinite"/>
 </circle>
</g>

</svg>'''

ET.fromstring(svg)
p.write_text(svg, encoding="utf-8")
print("\nSUCCESS: Cinematic SVG banner created.")
print("Dimensions: 1200 x 360")
print("Animated elements:", svg.count("<animate"))
print("SVG validation: PASSED")
