from pathlib import Path
from datetime import datetime

p = Path("README.md")
s = p.read_text(encoding="utf-8-sig")
if 'assets/header.svg' not in s:
    raise SystemExit("Header missing. Aborted.")

backup = Path(f"README-dashboard-backup-{datetime.now():%Y%m%d-%H%M%S}.md")
backup.write_text(s, encoding="utf-8")

Path("assets").mkdir(exist_ok=True)

def card(title, subtitle, label, width=480):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="170" viewBox="0 0 {width} 170">
<defs><linearGradient id="g"><stop stop-color="#22D3EE"/><stop offset="1" stop-color="#087653"/></linearGradient></defs>
<rect x="1" y="1" width="{width-2}" height="168" rx="16" fill="#0D1722" stroke="#17483F" stroke-width="2"/>
<rect x="20" y="20" width="4" height="130" rx="2" fill="url(#g)"/>
<text x="42" y="45" fill="#55DCCB" font-family="monospace" font-size="12" letter-spacing="2">{label}</text>
<text x="42" y="88" fill="#F0F7F5" font-family="Arial" font-size="23" font-weight="bold">{title}</text>
<text x="42" y="119" fill="#9CB5BE" font-family="Arial" font-size="14">{subtitle}</text>
<circle cx="{width-30}" cy="30" r="5" fill="#22D3EE"/>
</svg>'''

cards = {
    "identity": ("FAIZVOID", "Curiosity without limits.", "SYSTEM / IDENTITY"),
    "web": ("WEB ENGINEERING", "Interfaces / Frontend / UX", "01 / SPECIALIZATION"),
    "backend": ("BACKEND SYSTEMS", "APIs / Logic / Data", "02 / SPECIALIZATION"),
    "ai": ("AI DEVELOPMENT", "Assistants / Automation", "03 / SPECIALIZATION"),
    "security": ("SECURITY AWARE", "Understand before modifying", "04 / MINDSET"),
    "principles": ("BUILD · SECURE · INNOVATE", "Useful software. Thoughtful engineering.", "ENGINEERING DIRECTIVE"),
}
for name, values in cards.items():
    (Path("assets") / f"card-{name}.svg").write_text(card(*values), encoding="utf-8")

projects = [
("JARVIS AI", "Personal AI assistant", "PYTHON", "JarvisAI"),
("LAUNCHKIT", "Responsive SaaS landing page", "HTML · CSS · JS", "launchkit-saas-template"),
("TASK MANAGEMENT API", "REST API · CRUD · SQLite", "PYTHON · FLASK", "task-management-api"),
("ROMANTIC BOUQUET", "Interactive surprise experience", "TYPESCRIPT", "romantic-bouquet"),
("ROYAL BITES", "Web development project", "HTML · CSS · JS", "Royal-Bites"),
("BIRTHDAY V2", "Creative browser experience", "JAVASCRIPT", "birthday_v2"),
("INSTA-PHISH", "Repository review pending", "SCOPE UNVERIFIED", "Insta-phish"),
]

def project_card(item, index):
    name, desc, stack, repo = item
    return f'''<td width="50%" valign="top">
<a href="https://github.com/faizvoid/{repo}">
<img src="https://img.shields.io/badge/{name.replace(' ', '%20')}-0D1722?style=for-the-badge&labelColor=087653&color=0D1722" alt="{name}"/>
</a>
<br/>
<sub>{desc}</sub>
<br/>
<sub>MODULE {index:02d} / {stack}</sub>
<br/>
<a href="https://github.com/faizvoid/{repo}">OPEN REPOSITORY ↗</a>
</td>'''

project_rows = ""
for i in range(0, len(projects), 2):
    row = "<tr>" + project_card(projects[i], i+1)
    if i+1 < len(projects):
        row += project_card(projects[i+1], i+2)
    else:
        row += '<td width="50%"></td>'
    project_rows += row + "</tr>\n"

readme = f'''<div align="center">

<img src="./assets/header.svg" width="100%" alt="FAIZVOID animated ocean header"/>

</div>

<div align="center">

<img src="./assets/card-identity.svg" width="100%" alt="FAIZVOID identity card"/>

</div>

---

<div align="center">

<img src="./assets/card-web.svg" width="49%" alt="Web engineering card"/>
<img src="./assets/card-backend.svg" width="49%" alt="Backend systems card"/>
<img src="./assets/card-ai.svg" width="49%" alt="AI development card"/>
<img src="./assets/card-security.svg" width="49%" alt="Security mindset card"/>

</div>

---

## `// LIVE TELEMETRY`

<table>
<tr>
<td width="50%" align="center">
<img src="https://github-stats-extended-lake-three.vercel.app/api?username=faizvoid&show_icons=true&include_all_commits=true&hide_border=true&bg_color=0D1117&title_color=22D3EE&text_color=C9D1D9&icon_color=A78BFA" width="100%" alt="GitHub statistics"/>
</td>
<td width="50%" align="center">
<img src="https://github-stats-extended-lake-three.vercel.app/api/top-langs?username=faizvoid&layout=compact&hide_border=true&bg_color=0D1117&title_color=22D3EE&text_color=C9D1D9&langs_count=8" width="100%" alt="Language statistics"/>
</td>
</tr>
<tr><td colspan="2" align="center">
<img src="https://streak-stats.demolab.com?user=faizvoid&theme=dark&hide_border=true&background=0D1117&ring=22D3EE&fire=A78BFA&currStreakLabel=22D3EE" width="90%" alt="GitHub streak"/>
</td></tr>
</table>

---

## `// CONTRIBUTION INTELLIGENCE`

<div align="center">

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=faizvoid&theme=github_dark" width="100%" alt="GitHub profile contribution summary"/>

<a href="https://github.com/faizvoid?tab=overview">OPEN CONTRIBUTION HISTORY ↗</a>

</div>

---

## `// LIVE EVENT STREAM`

<div align="center">

<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Ffaizvoid%2Fevents%2Fpublic&query=%24%5B0%5D.type&label=LATEST%20PUBLIC%20EVENT&color=22D3EE&labelColor=0D1117&style=for-the-badge&logo=github" alt="Latest public event"/>

<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Ffaizvoid%2Fevents%2Fpublic&query=%24%5B0%5D.repo.name&label=LATEST%20ACTIVE%20REPOSITORY&color=087653&labelColor=0D1117&style=for-the-badge&logo=git" alt="Latest active repository"/>

</div>

---

## `// ENGINEERING TOOLKIT`

<div align="center">

<img src="https://skillicons.dev/icons?i=html,css,js,ts,python,react,vite,tailwind,nodejs,express,flask,sqlite,git,github,vscode&theme=dark" width="100%" alt="Technology toolkit"/>

</div>

---

## `// PROJECT DATABASE`

<table>
{project_rows}
</table>

<div align="center">
<a href="https://github.com/faizvoid?tab=repositories">
<img src="https://img.shields.io/badge/ACCESS_ALL_REPOSITORIES-087653?style=for-the-badge&logo=github&logoColor=white"/>
</a>
</div>

---

<div align="center">

<img src="./assets/card-principles.svg" width="100%" alt="Engineering principles"/>

<sub>UNDERSTAND SYSTEMS · BUILD USEFUL THINGS · ENGINEER RESPONSIBLY</sub>

<br/><br/>

<a href="https://github.com/faizvoid">GITHUB</a> ·
<a href="https://github.com/faizvoid?tab=repositories">REPOSITORIES</a>

</div>
'''

p.write_text(readme, encoding="utf-8")
print("Dashboard created.")
print("Backup:", backup)
print("Preserved: assets/header.svg")
print("Created: 6 custom SVG cards.")
print("Updated: README.md")
print("No commit or push performed.")
