import re

from checker import check_charm, working_stable
from known_issues import ISSUES
from rules import parse_version
from redact import hide_secrets


def find_issues(text):
    text = text.lower()
    found = []
    for issue in ISSUES:
        if all(part.lower() in text for part in issue["match"]):
            found.append(issue)
    return found

def read_version_error(text):
    version = re.search(r"model has version (\d+\.\d+\.\d+)", text)
    charm = re.search(r'failed to deploy charm "(.+?)"', text)
    if version and charm:
        return charm.group(1), version.group(1)
    return None

def stable_channels(charm, version):
    results = check_charm(charm, parse_version(version))
    return working_stable(results)


def diagnose_version(text):
    found = read_version_error(text)
    if not found:
        return None
    charm, version = found

    fix = []
    works_now = stable_channels(charm, version)
    works_on_36 = stable_channels(charm, "3.6.0")
    if works_now:
        fix.append(f"juju deploy {charm} --channel {works_now[0]}")
    elif works_on_36:
        fix.append("sudo snap refresh juju --channel=3.6/stable")
        fix.append("juju bootstrap <your-cloud> <a-new-name>")
        fix.append(f"juju deploy {charm} --channel {works_on_36[0]}")
    else:
        fix.append(f"No stable channel is confirmed to work. Ask the authors of {charm}.")

    return {
        "id": "juju-version",
        "diagnosis": f"The {charm} channel you tried doesn't support Juju {version}.",
        "fix": fix,
    }

def diagnose(text):
    text = hide_secrets(text)
    found = find_issues(text)
    version_issue = diagnose_version(text)
    if version_issue:
        found.append(version_issue)
    return found

if __name__ == "__main__":
    error = '''charm requires Juju version < 4.0.0, model has version 4.1.0 ERROR failed to deploy charm "postgresql-k8s"'''
    result = diagnose_version(error)
    print(result["diagnosis"])
    for step in result["fix"]:
        print("-", step)