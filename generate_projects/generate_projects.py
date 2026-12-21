#!/usr/bin/env python3

from pathlib import Path

PROJECTS_DIR = Path("../images/projects")
TEXT_DIR = Path("../texts")

OUTPUT_FILE = Path("projects.html")

VALID_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".gif",
}


def html_header(title):

    html = """
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport"
      content="width=device-width, initial-scale=1">

<title>__TITLE__ - GSIP</title>

<link rel="preconnect"
      href="https://fonts.googleapis.com">

<link rel="preconnect"
      href="https://fonts.gstatic.com"
      crossorigin>

<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;800&display=swap"
      rel="stylesheet">

<link rel="stylesheet" href="style.css">

<style>

.project-card {

    display:flex;
    gap:40px;
    align-items:center;

    margin-bottom:80px;
}

.project-card:nth-child(even) {

    flex-direction:row-reverse;
}

.project-images {

    flex:1;
}

.project-main-image {

    width:100%;
    border-radius:12px;
}

.project-thumbnails {

    display:flex;
    gap:10px;

    margin-top:10px;
}

.project-thumbnails img {

    width:90px;
    height:70px;

    object-fit:cover;

    border-radius:8px;

    cursor:pointer;
}

.project-info {

    flex:1;
}

.project-info h2 {

    margin-bottom:15px;
}

.project-info p {

    line-height:1.7;
}

#lightbox {

    display:none;

    position:fixed;

    top:0;
    left:0;

    width:100%;
    height:100%;

    background:rgba(0,0,0,0.9);

    z-index:1000;

    justify-content:center;
    align-items:center;
}

#lightbox img {

    max-width:90%;
    max-height:90%;

    border-radius:12px;
}

@media (max-width:900px) {

    .project-card {

        flex-direction:column !important;
    }
}

</style>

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

<section id="publications">

<h1>__TITLE__</h1>

<p>
Selected instrumentation and engineering projects
developed within GSIP.
</p>

"""

    return html.replace("__TITLE__", title)


def html_footer():

    return """
</section>

<div id="lightbox">
    <img id="lightbox-img" src="">
</div>

<script>

document.querySelectorAll("img").forEach(img => {

    img.addEventListener("click", () => {

        const lb =
            document.getElementById("lightbox");

        const lbimg =
            document.getElementById("lightbox-img");

        lbimg.src = img.src;

        lb.style.display = "flex";
    });

});

document.getElementById("lightbox")
    .addEventListener("click", () => {

        document.getElementById("lightbox")
            .style.display = "none";
});

</script>

<footer>

GSIP — Group of Sensors,
Instrumentation and Processing

</footer>

</body>
</html>
"""


def load_project_text(project_name):

    txt_file = TEXT_DIR / (project_name + ".txt")

    if not txt_file.exists():
        return project_name.replace("_", " "), ""

    lines = txt_file.read_text(
        encoding="utf-8"
    ).splitlines()

    lines = [x for x in lines if x.strip()]

    if not lines:
        return project_name, ""

    title = lines[0]
    description = "\n".join(lines[1:])

    return title, description


def get_images(project_dir):

    return sorted(
        [
            x for x in project_dir.iterdir()
            if x.is_file()
            and x.suffix.lower() in VALID_EXTENSIONS
        ]
    )


def main():

    html = html_header("Projects")

    projects = sorted(
        [
            p for p in PROJECTS_DIR.iterdir()
            if p.is_dir()
        ]
    )

    for project in projects:

        images = get_images(project)

        if not images:
            continue

        title, description = load_project_text(
            project.name
        )

        main_image = (
            "images/projects/"
            + project.name
            + "/"
            + images[0].name
        )

        html += """
<div class="project-card">

    <div class="project-images">

        <img class="project-main-image"
             src="{MAIN_IMAGE}">

        <div class="project-thumbnails">
""".replace(
            "{MAIN_IMAGE}",
            main_image
        )

        for img in images[1:]:

            path = (
                "images/projects/"
                + project.name
                + "/"
                + img.name
            )

            html += (
                '<img src="' + path + '">\n'
            )

        html += """
        </div>

    </div>
"""

        block = """
    <div class="project-info">

        <h2>{TITLE}</h2>

        <p>
        {DESCRIPTION}
        </p>

    </div>

</div>
"""

        block = block.replace(
            "{TITLE}",
            title
        )

        block = block.replace(
            "{DESCRIPTION}",
            description
        )

        html += block

    html += html_footer()

    OUTPUT_FILE.write_text(
        html,
        encoding="utf-8"
    )

    print(
        "Generated",
        OUTPUT_FILE
    )


if __name__ == "__main__":
    main()