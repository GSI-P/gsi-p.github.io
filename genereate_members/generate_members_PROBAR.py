#!/usr/bin/env python3
from pathlib import Path
import html

folder = Path(__file__).parent


def read_profile(txtfile):
    data = {}
    fields = {"name", "position", "institution", "department", "group", "email", "orcid", "website", "scholar", "github", "photo", "updated", "research", "bio", "thesis", "interests"}
    current_field = None
    for line in txtfile.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if ":" in stripped and stripped.split(":", 1)[0].lower() in fields:
            key, value = stripped.split(":", 1)
            current_field = key.lower()
            data[current_field] = value.strip()
        elif current_field:
            data[current_field] = f"{data.get(current_field, '')} {stripped}".strip()

    photo = data.get("photo", "auto")
    image = folder / photo if photo != "auto" else None
    if not image or not image.is_file():
        image = next((folder / f"{txtfile.stem}{ext}" for ext in (".png", ".jpg", ".jpeg") if (folder / f"{txtfile.stem}{ext}").is_file()), folder / "no_pic.png")
    data["image"] = image.name
    return data


def esc(value):
    return html.escape(value, quote=True)


cards = []
for profile_file in sorted(folder.glob("*.txt")):
    p = read_profile(profile_file)
    name = esc(p.get("name", ""))
    position = esc(p.get("position", ""))
    image = esc(f"genereate_members/{p['image']}")
    details = []
    for key, label in (("institution", "Institution"), ("department", "Department")):
        if p.get(key):
            details.append(f"<p><strong>{label}:</strong> {esc(p[key])}</p>")
    if p.get("bio"):
        details.append(f"<p>{esc(p['bio'])}</p>")
    if p.get("thesis"):
        details.append(f'<p><strong>Doctoral thesis:</strong> <a href="{esc(p["thesis"])}">View thesis in the UNS repository</a></p>')
    if p.get("research"):
        details.append(f"<p><strong>Research:</strong> {esc(p['research'])}</p>")
    if p.get("updated"):
        details.append(f"<p class=\"member-updated\"><small>Last updated: {esc(p['updated'])}</small></p>")
    cards.append(f"""<article class="member-card">
    <img src="{image}" alt="Portrait of {name}" loading="lazy">
    <div class="member-info">
        <h3>{name}</h3>
        <h4>{position}</h4>
        {''.join(details)}
    </div>
</article>""")

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>People - GSIP</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
<nav>
    <a href="index.html#research">Research</a>
    <a href="people.html">People</a>
    <a href="publications.html">Publications</a>
    <a href="theses_projects.html">Theses &amp; Projects</a>
    <a href="projects.html">Developments</a>
    <a href="workshops_activities.html">Workshops &amp; Activities</a>
    <a href="gallery.html">Gallery</a>
    <a href="index.html#contact">Contact</a>
</nav>
</header>
<main class="people-page">
<h1>People</h1>
<p class="people-intro">Meet the researchers of the Group of Sensors, Instrumentation and Processing.</p>
{''.join(cards)}
</main>
<footer>GSIP — Group of Sensors, Instrumentation and Processing</footer>
</body>
</html>
"""

outfile = folder.parent / "people.html"
outfile.write_text(page, encoding="utf-8")
print("Generated:", outfile)
