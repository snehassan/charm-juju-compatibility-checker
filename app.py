# the web version
import urllib.error
from doctor import diagnose
from ai import diagnose_with_ai
from redact import hide_secrets
from flask import Flask, render_template, request

from checker import check_charm, working_stable
from rules import parse_version

app = Flask(__name__)


@app.route("/")
def home():
    charm = request.args.get("charm", "").strip()
    version = request.args.get("juju", "").strip()
    page = {"charm": charm, "version": version}

    if not charm or not version:
        return render_template("index.html", **page)

    try:
        juju = parse_version(version)
    except ValueError:
        page["error"] = f"'{version}' is not a Juju version. Try something like 3.6.0"
        return render_template("index.html", **page)

    try:
        page["results"] = check_charm(charm, juju)
        page["stable"] = working_stable(page["results"])
    except urllib.error.HTTPError as error:
        if error.code == 404:
            page["error"] = f"No charm called '{charm}' on Charmhub."
        else:
            page["error"] = "Charmhub had a problem. Please try again."
    return render_template("index.html", **page)

@app.route("/doctor", methods=["GET", "POST"])
def doctor():
    if request.method == "GET":
        return render_template("doctor.html")

    text = hide_secrets(request.form.get("text", "")[:20000])
    try:
        issues = diagnose(text)
    except urllib.error.URLError:
        return render_template("doctor.html", error="Couldn't look that charm up on Charmhub. Please try again.")

    if not issues:
        try:
            answer = diagnose_with_ai(text)
        except Exception as error:
            print("AI problem:", type(error).__name__)
            return render_template("doctor.html", error="This isn't on our list, and the AI is busy. Please try again in a minute.")
        if answer:
            issues = [answer]

    return render_template("doctor.html", issues=issues, checked=True, text=text)
if __name__ == "__main__":
    app.run(port=8000, debug=True)