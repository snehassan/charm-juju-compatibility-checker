from known_issues import ISSUES


def find_issues(text):
    text = text.lower()
    found = []
    for issue in ISSUES:
        if all(part.lower() in text for part in issue["match"]):
            found.append(issue)
    return found


if __name__ == "__main__":
    error = 'ERROR a controller called "test" already exists on this k8s cluster.'
    for issue in find_issues(error):
        print(issue["id"], issue["diagnosis"])