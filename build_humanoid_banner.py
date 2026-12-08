from pathlib import Path
from datetime import datetime
import xml.etree.ElementTree as ET

p = Path("assets/header.svg")
p.parent.mkdir(parents=True, exist_ok=True)

if p.exists():
    backup = p.with_name(
        f"header-before-humanoid-upgrade-{datetime.now():%Y%m%d-%H%M%S}.svg"
    )
    backup.write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
    print("Backup:", backup)

svg = r'''<svg xmlns="http://www.w3.org/2000/svg"
 xmlns:xlink="http://www.w3.org/1999/xlink"
 width="1200" height="360" viewBox="0 0 1200 360">

<defs>
 <linearGradient id="bg" x2="1" y2="1">
  <stop stop-color="#050A18"/>
  <stop offset=".55" stop-color="#10172D"/>
  <stop offset="1" stop-color="#020917"/>
 </linearGradient>
 <linearGradient id="red" x2=".8" y2="1">
  <stop stop-color="#FF6979"/>
  <stop offset=".45" stop-color="#E0183C"/>
  <stop offset="1" stop-color="#710D2B"/>
 </linearGradient>
 <linearGradient id="blue" x2=".2" y2="1">
  <stop stop-color="#55C8FF"/>
  <stop offset=".5" stop-color="#0876D5"/>
  <stop offset="1" stop-color="#062654"/>
 </linearGradient>
 <linearGradient id="metal" x2="0" y2="1">
  <stop stop-color="#FFFFFF"/>
  <stop offset=".5" stop-color="#B8E5FF"/>
  <stop offset="1" stop-color="#5A91BD"/>
 </linearGradient>
 <radialGradient id="blueGlow">
  <stop stop-color="#087FEA" stop-opacity=".65"/>
  <stop offset="1" stop-color="#087FEA" stop-opacity="0"/>
 </radialGradient>
 <radialGradient id="redGlow">
  <stop stop-color="#F52249" stop-opacity=".55"/>
  <stop offset="1" stop-color="#F52249" stop-opacity="0"/>
 </radialGradient>
 <filter id="glow">
  <feGaussianBlur stdDeviation="5" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
 </filter>
 <filter id="shadow">
  <feGaussianBlur stdDeviation="8"/>
 </filter>
</defs>

<!-- Cinematic background -->
<rect width="1200" height="360" fill="url(#bg)"/>
<ellipse cx="920" cy="165" rx="310" ry="240" fill="url(#redGlow)"/>
<ellipse cx="370" cy="180" rx="370" ry="230" fill="url(#blueGlow)"/>

<!-- Moonlight -->
<circle cx="970" cy="95" r="64" fill="#72BFFF" opacity=".07"/>
<circle cx="970" cy="95" r="85" fill="none" stroke="#8BCFFF"
 opacity=".12"/>

<!-- City skyline -->
<g fill="#050B19">
 <path d="M0 360V250H38V220H75V260H100V190H145V360Z"/>
 <path d="M140 360V245H175V205H205V235H230V170H270V360Z"/>
 <path d="M760 360V250H795V205H825V250H850V175H895V360Z"/>
 <path d="M875 360V230H910V195H950V235H980V155H1020V360Z"/>
 <path d="M1010 360V250H1040V210H1070V245H1100V180H1140V360Z"/>
 <path d="M1130 360V250H1160V220H1200V360Z"/>
</g>

<!-- Building lights -->
<g fill="#69C8FF" opacity=".65">
 <path d="M112 215h5v9h-5zm14 0h5v9h-5zm-14 22h5v9h-5zm14 0h5v9h-5z"/>
 <path d="M242 195h5v8h-5zm14 0h5v8h-5zm-14 20h5v8h-5zm14 0h5v8h-5z"/>
 <path d="M875 205h5v8h-5zm14 0h5v8h-5zm-14 20h5v8h-5zm14 0h5v8h-5z"/>
 <path d="M1050 225h5v8h-5zm14 0h5v8h-5zm-14 20h5v8h-5z"/>
</g>

<!-- Atmospheric web architecture -->
<g fill="none" stroke="#79C8F8" stroke-opacity=".2" stroke-width="1.2">
 <path d="M0 0L600 180L1200 0M0 110L600 180L1200 110
 M0 260L600 180L1200 260M170 0L600 180L1030 0
 M0 360L600 180L1200 360"/>
 <path d="M0 60Q300 170 600 180Q900 170 1200 60
 M0 180Q300 180 600 180Q900 180 1200 180
 M0 300Q300 190 600 180Q900 190 1200 300"/>
</g>

<!-- Animated web strand -->
<g fill="none" stroke="#9DDAFF" stroke-width="2" filter="url(#glow)">
 <path d="M1200 0Q1070 65 1000 150T850 250">
  <animate attributeName="stroke-opacity"
   values=".15;.9;.15" dur="4s" repeatCount="indefinite"/>
 </path>
 <path d="M840 0Q900 90 1000 150">
  <animate attributeName="stroke-opacity"
   values=".8;.2;.8" dur="5s" repeatCount="indefinite"/>
 </path>
</g>

<!-- Rooftop -->
<path d="M700 310H1200V360H700Z" fill="#030815"/>
<path d="M700 310H1200" stroke="#4AB7FF" stroke-width="2"
 opacity=".6"/>

<!-- Hero shadow -->
<ellipse cx="940" cy="316" rx="145" ry="17"
 fill="#000" opacity=".65" filter="url(#shadow)"/>

<!-- Humanoid superhero -->
<g id="hero">
 <animateTransform attributeName="transform" type="translate"
 values="0 0;0 -3;0 0" dur="3.2s" repeatCount="indefinite"/>

 <!-- Rear leg -->
 <path d="M914 222Q875 244 860 278L817 301"
 fill="none" stroke="#020815" stroke-width="34"
 stroke-linecap="round"/>
 <path d="M914 222Q875 244 860 278L817 301"
 fill="none" stroke="url(#blue)" stroke-width="25"
 stroke-linecap="round"/>
 <path d="M817 301L770 301"
 fill="none" stroke="url(#red)" stroke-width="20"
 stroke-linecap="round"/>

 <!-- Front leg -->
 <path d="M964 224Q1005 242 1020 275L1060 300"
 fill="none" stroke="#020815" stroke-width="35"
 stroke-linecap="round"/>
 <path d="M964 224Q1005 242 1020 275L1060 300"
 fill="none" stroke="url(#red)" stroke-width="26"
 stroke-linecap="round"/>
 <path d="M1060 300L1100 300"
 fill="none" stroke="url(#blue)" stroke-width="21"
 stroke-linecap="round"/>

 <!-- Torso silhouette -->
 <path d="M908 125Q935 108 968 126L1000 190
 Q1008 219 982 243L916 241Q887 220 895 188Z"
 fill="#020817" stroke="#07162B" stroke-width="5"/>

 <!-- Blue side suit panels -->
 <path d="M908 132Q889 151 898 197L916 225
 Q930 210 939 192L934 137Z" fill="url(#blue)"/>
 <path d="M970 132Q993 151 993 192L977 224
 Q959 211 950 191L953 137Z" fill="url(#blue)"/>

 <!-- Red chest -->
 <path d="M925 126Q941 116 956 126L975 180
 Q956 198 939 194Q918 181 908 159Z"
 fill="url(#red)" stroke="#450B20" stroke-width="2"/>

 <!-- Suit panel highlights -->
 <path d="M915 143L930 181M969 143L957 181"
 stroke="#FF9BAA" stroke-width="2" opacity=".45"/>

 <!-- Spider emblem -->
 <g transform="translate(942 158)" fill="#07101D"
 stroke="#07101D" stroke-width="3" stroke-linecap="round">
  <ellipse rx="5" ry="11"/>
  <path d="M-3 -5L-18 -16L-23 -11
   M3 -5L18 -16L23 -11
   M-5 0L-23 1L-27 8
   M5 0L23 1L27 8
   M-4 6L-15 19L-18 23
   M4 6L15 19L18 23" fill="none"/>
 </g>

 <!-- Left arm reaching forward -->
 <path d="M908 140Q876 149 849 178L825 193"
 fill="none" stroke="#020817" stroke-width="28"
 stroke-linecap="round"/>
 <path d="M908 140Q876 149 849 178L825 193"
 fill="none" stroke="url(#blue)" stroke-width="21"
 stroke-linecap="round"/>
 <path d="M825 193L804 187"
 fill="none" stroke="url(#red)" stroke-width="18"
 stroke-linecap="round"/>

 <!-- Right arm shooting web -->
 <path d="M977 139Q1010 127 1034 105L1050 78"
 fill="none" stroke="#020817" stroke-width="28"
 stroke-linecap="round"/>
 <path d="M977 139Q1010 127 1034 105L1050 78"
 fill="none" stroke="url(#red)" stroke-width="21"
 stroke-linecap="round"/>
 <path d="M1050 78L1057 59"
 fill="none" stroke="url(#blue)" stroke-width="17"
 stroke-linecap="round"/>

 <!-- Head and neck -->
 <path d="M927 119L927 103L956 103L958 128Z"
 fill="#A80F32"/>

 <!-- Mask -->
 <path d="M913 85Q911 46 944 37Q977 47 974 85
 Q969 116 944 121Q919 114 913 85Z"
 fill="url(#red)" stroke="#050B19" stroke-width="4"/>

 <!-- Mask web pattern -->
 <g fill="none" stroke="#560C24" stroke-width="1.5" opacity=".85">
  <path d="M944 39V117M918 58L969 99M970 58L918 99
   M914 78H974M925 48Q944 64 963 48
   M917 96Q944 77 971 96"/>
 </g>

 <!-- White expressive eyes -->
 <path d="M918 77Q930 59 940 76L934 94Q924 94 918 77Z"
 fill="#F5FCFF" stroke="#10182B" stroke-width="3"/>
 <path d="M970 77Q958 59 948 76L954 94Q964 94 970 77Z"
 fill="#F5FCFF" stroke="#10182B" stroke-width="3"/>

 <!-- Eye highlights -->
 <path d="M922 76Q930 64 936 77M966 76Q958 64 952 77"
 fill="none" stroke="#FFF" stroke-width="2"/>

 <!-- Glowing suit edge -->
 <path d="M908 135Q884 159 900 198"
 fill="none" stroke="#55BFFF" stroke-width="2"
 opacity=".8" filter="url(#glow)"/>
</g>

<!-- Web shooting from wrist -->
<path d="M1057 59Q1090 25 1145 10Q1170 4 1200 15"
 fill="none" stroke="#D9F3FF" stroke-width="2"
 filter="url(#glow)">
 <animate attributeName="stroke-opacity"
 values=".25;1;.25" dur="2.8s" repeatCount="indefinite"/>
</path>

<!-- Brand typography -->
<g font-family="Arial, Helvetica, sans-serif">
 <text x="70" y="118" font-size="17" letter-spacing="7"
 fill="#69C9FF" font-weight="bold">THE DIGITAL UNIVERSE</text>

 <text x="65" y="204" font-size="76" font-weight="900"
 letter-spacing="2" fill="#000" opacity=".65">FAIZVOID</text>

 <text x="60" y="197" font-size="76" font-weight="900"
 letter-spacing="2" fill="url(#metal)"
 stroke="#267EB9" stroke-width="1.2">FAIZVOID</text>

 <path d="M65 218H580" stroke="#F02C50" stroke-width="3">
  <animate attributeName="stroke-dasharray"
   values="0 520;520 0" dur="3.5s" repeatCount="indefinite"/>
 </path>

 <text x="68" y="250" font-size="16" letter-spacing="2"
 fill="#E0ECFA">EXPLORING TECHNOLOGY, ONE IDEA AT A TIME.</text>

 <text x="68" y="292" font-size="11" letter-spacing="4"
 fill="#69BDF5">CODE  •  CREATE  •  INNOVATE</text>
</g>

<!-- Floating particles -->
<g fill="#FF526E">
 <circle cx="550" cy="80" r="2">
  <animate attributeName="opacity" values=".1;1;.1"
   dur="2s" repeatCount="indefinite"/>
 </circle>
 <circle cx="690" cy="255" r="2">
  <animate attributeName="opacity" values="1;.1;1"
   dur="3s" repeatCount="indefinite"/>
 </circle>
 <circle cx="800" cy="110" r="1.5">
  <animate attributeName="opacity" values=".2;1;.2"
   dur="2.5s" repeatCount="indefinite"/>
 </circle>
</g>
</svg>'''

ET.fromstring(svg)
p.write_text(svg, encoding="utf-8")
print("SUCCESS: Humanoid superhero banner generated.")
print("Dimensions: 1200 x 360")
print("SVG validation: passed")
print("Animated elements:", svg.count("<animate"))
