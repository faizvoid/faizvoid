from pathlib import Path
from datetime import datetime

p = Path("README.md")
old = p.read_text(encoding="utf-8-sig")
if not old.lstrip().startswith('<div align="center">'):
    raise SystemExit("Unexpected README structure. Nothing changed.")

backup = Path(f"README-before-live-cards-{datetime.now():%Y%m%d-%H%M%S}.md")
backup.write_text(old, encoding="utf-8")

readme = r'''<div align="center">

<img src="./assets/header.svg" width="100%" alt="FAIZVOID — Midnight Blue and Dark Emerald animated ocean header"/>

</div>

---

## `01 / SYSTEM IDENTITY`

<table>
<tr>
<td width="62%" valign="top">

### Hello, I'm Faizan.

I build practical software, modern web experiences, backend systems and AI-powered tools.

I enjoy working across the stack — from user interfaces to application logic, APIs and system design.

**CURRENT FOCUS**

</td>
<td width="38%" valign="top" align="center">

<img src="https://img.shields.io/badge/PROFILE-faizvoid-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
<br/><br/>
<img src="https://img.shields.io/badge/WEB-ENGINEERING-087653?style=flat-square"/>
<img src="https://img.shields.io/badge/BACKEND-DEVELOPMENT-0D1117?style=flat-square"/>
<br/>
<img src="https://img.shields.io/badge/AI-TOOLS-0D1117?style=flat-square"/>
<img src="https://img.shields.io/badge/SECURITY-AWARE-087653?style=flat-square"/>

</td>
</tr>
</table>

> I build for the web and think like an attacker, so what I build holds up.

---

## `02 / LIVE TELEMETRY`

<p align="center">
  <sub>LIVE REPOSITORY METRICS · LANGUAGE DISTRIBUTION</sub>
</p>

<table>
<tr>
<td width="50%" align="center">
  <img src="https://github-stats-extended-lake-three.vercel.app/api?username=faizvoid&show_icons=true&include_all_commits=true&hide_border=true&bg_color=0D1117&title_color=22D3EE&text_color=C9D1D9&icon_color=A78BFA" width="100%" alt="Live GitHub statistics"/>
</td>
<td width="50%" align="center">
  <img src="https://github-stats-extended-lake-three.vercel.app/api/top-langs?username=faizvoid&layout=compact&hide_border=true&bg_color=0D1117&title_color=22D3EE&text_color=C9D1D9&langs_count=8" width="100%" alt="Live programming language statistics"/>
</td>
</tr>
<tr>
<td colspan="2" align="center">
  <img src="https://streak-stats.demolab.com?user=faizvoid&theme=dark&hide_border=true&background=0D1117&ring=22D3EE&fire=A78BFA&currStreakLabel=22D3EE" width="90%" alt="GitHub contribution streak"/>
</td>
</tr>
</table>

<p align="center"><sub>LIVE DATA · EXTERNAL SERVICE RENDERING · AVAILABILITY MAY VARY</sub></p>

---

## `03 / CONTRIBUTION SIGNAL`

<table>
<tr>
<td align="center">

### Consistency. Progress. Continuous building.

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=faizvoid&theme=github_dark" width="100%" alt="GitHub contribution and profile activity summary"/>

<a href="https://github.com/faizvoid?tab=overview">
  <img src="https://img.shields.io/badge/OPEN_FULL_CONTRIBUTION_HISTORY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE" alt="Open contribution history"/>
</a>

</td>
</tr>
</table>

---

## `04 / RECENT ACTIVITY`

<table>
<tr>
<td align="center">

<sub>PUBLIC GITHUB EVENT STREAM</sub>

<br/><br/>

<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Ffaizvoid%2Fevents%2Fpublic&query=%24%5B0%5D.type&label=LATEST%20PUBLIC%20EVENT&color=22D3EE&labelColor=0D1117&style=for-the-badge&logo=github&logoColor=white" alt="Latest public GitHub event"/>

<br/><br/>

<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Ffaizvoid%2Fevents%2Fpublic&query=%24%5B0%5D.repo.name&label=LATEST%20ACTIVE%20REPOSITORY&color=087653&labelColor=0D1117&style=for-the-badge&logo=git&logoColor=white" alt="Latest active repository"/>

<br/><br/>

<a href="https://github.com/faizvoid?tab=overview">
  <img src="https://img.shields.io/badge/EXPLORE-ACTIVITY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE" alt="Explore GitHub activity"/>
</a>

</td>
</tr>
</table>

<p align="center"><sub>PUBLIC EVENTS ONLY · API CACHE AND AVAILABILITY APPLY</sub></p>

---

## `05 / ENGINEERING TOOLKIT`

<table>
<tr>
<td width="50%" valign="top">

### LANGUAGES

<img src="https://skillicons.dev/icons?i=html,css,js,ts,python&theme=dark" alt="HTML, CSS, JavaScript, TypeScript and Python"/>

</td>
<td width="50%" valign="top">

### FRAMEWORKS

<img src="https://skillicons.dev/icons?i=react,vite,tailwind,nodejs,express,flask&theme=dark" alt="React, Vite, Tailwind, Node, Express and Flask"/>

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### TOOLS & DATA

<p align="center">
<img src="https://skillicons.dev/icons?i=git,github,sqlite,vscode&theme=dark" alt="Git, GitHub, SQLite and VS Code"/>
</p>

</td>
</tr>
</table>

---

## `06 / PROJECT SHOWCASE`

<p align="center"><sub>SELECTED BUILDS · EXPERIMENTS · DEVELOPMENT</sub></p>

<table>
<tr>
<td width="50%" valign="top">

### JarvisAI

Personal AI assistant project.

<img src="https://img.shields.io/badge/PYTHON-3776AB?style=flat-square&logo=python&logoColor=white"/>

<a href="https://github.com/faizvoid/JarvisAI">
<img src="https://img.shields.io/badge/VIEW_REPOSITORY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>

</td>
<td width="50%" valign="top">

### LaunchKit

Responsive SaaS landing-page template.

<img src="https://img.shields.io/badge/HTML%20%2F%20CSS%20%2F%20JS-087653?style=flat-square"/>

<a href="https://github.com/faizvoid/launchkit-saas-template">
<img src="https://img.shields.io/badge/VIEW_REPOSITORY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Task Management API

REST API with CRUD, validation and SQLite.

<img src="https://img.shields.io/badge/PYTHON%20%2F%20FLASK-3776AB?style=flat-square"/>

<a href="https://github.com/faizvoid/task-management-api">
<img src="https://img.shields.io/badge/VIEW_REPOSITORY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>

</td>
<td width="50%" valign="top">

### Romantic Bouquet

Cinematic interactive surprise website.

<img src="https://img.shields.io/badge/TYPESCRIPT-3178C6?style=flat-square&logo=typescript&logoColor=white"/>

<a href="https://github.com/faizvoid/romantic-bouquet">
<img src="https://img.shields.io/badge/REPOSITORY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>
<a href="https://replit.com/@faizanehtesham/Romantic-Bouquet-Surprise">
<img src="https://img.shields.io/badge/LIVE_DEMO-087653?style=for-the-badge"/>
</a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Royal Bites

Web development project.

<img src="https://img.shields.io/badge/HTML%20%2F%20CSS%20%2F%20JS-087653?style=flat-square"/>

<a href="https://github.com/faizvoid/Royal-Bites">
<img src="https://img.shields.io/badge/VIEW_REPOSITORY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>

</td>
<td width="50%" valign="top">

### Birthday V2

Creative browser-based project.

<img src="https://img.shields.io/badge/JAVASCRIPT-F7DF1E?style=flat-square&logo=javascript&logoColor=111"/>

<a href="https://github.com/faizvoid/birthday_v2">
<img src="https://img.shields.io/badge/VIEW_REPOSITORY-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### Insta-phish

Existing repository — purpose and security scope pending review.

<a href="https://github.com/faizvoid/Insta-phish">
<img src="https://img.shields.io/badge/REPOSITORY_REVIEW-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>

</td>
</tr>
</table>

<p align="center">
<a href="https://github.com/faizvoid?tab=repositories">
<img src="https://img.shields.io/badge/EXPLORE_ALL_REPOSITORIES-087653?style=for-the-badge&logo=github&logoColor=white"/>
</a>
</p>

---

## `07 / ENGINEERING PRINCIPLES`

<table>
<tr>
<td width="50%" valign="top">

**01 — USEFULNESS**

Build useful things and keep learning.

</td>
<td width="50%" valign="top">

**02 — MAINTAINABILITY**

Prefer clear interfaces and maintainable code.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**03 — UNDERSTANDING**

Understand systems before modifying them.

</td>
<td width="50%" valign="top">

**04 — SECURITY**

Treat security as part of engineering.

</td>
</tr>
</table>

---

<div align="center">

### `FAIZVOID // BUILD · SECURE · INNOVATE`

<a href="https://github.com/faizvoid">
<img src="https://img.shields.io/badge/GITHUB-FAIZVOID-0D1117?style=for-the-badge&logo=github&logoColor=22D3EE"/>
</a>
<a href="https://github.com/faizvoid?tab=repositories">
<img src="https://img.shields.io/badge/ALL_REPOSITORIES-087653?style=for-the-badge&logo=git&logoColor=white"/>
</a>

<sub>CURIOUS BY NATURE · BUILT THROUGH EXPERIMENTATION</sub>

</div>
'''

p.write_text(readme, encoding="utf-8")
print("Live-card README written successfully.")
print("Backup:", backup)
print("Header preserved: assets/header.svg")
print("No Git commit or push was performed.")
