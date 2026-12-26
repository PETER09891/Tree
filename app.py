from flask import Flask, render_template, send_from_directory

app = Flask(__name__, static_folder="styles", static_url_path="/styles")


@app.route("/")
def resume():
    profile = {
        "name": "Obafemi Temiloluwa Peter",
        "role": "Aspiring Software Engineer & Web Developer",
        "location": "Lagos, Nigeria",
        "summary": "Building interactive web apps, Python data projects, and clean UI systems with hands-on iteration.",
        "skills": ["Python", "Flask", "HTML5", "CSS3", "JavaScript", "SQLite", "Git"],
        "experience": [
            {
                "title": "Front-End & UI Builder",
                "org": "ATHLETIX & Web Projects",
                "period": "2026",
                "points": [
                    "Designed responsive dark-mode interfaces with interactive timers and state tracking.",
                    "Structured reusable templates and modular stylesheets for fast deployment.",
                ],
            },
            {
                "title": "Python & Data Projects",
                "org": "Codingal / Colab",
                "period": "2026",
                "points": [
                    "Built recommendation workflows using TF-IDF vectorization and cosine similarity.",
                    "Practiced clean data exploration and reproducible notebook pipelines.",
                ],
            },
        ],
        "education": [
            "Cambridge Lower Secondary Checkpoint — Mathematics, Science, English, Global Perspectives",
        ],
    }
    return render_template("resume.html", profile=profile)


@app.route("/styles/<path:filename>")
def custom_styles(filename):
    return send_from_directory("styles", filename)


if __name__ == "__main__":
    app.run(debug=True)