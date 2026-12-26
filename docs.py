# finds Juju docs pages that match an error
import re
import gzip
import urllib.request

INDEX = "https://canonical.com/juju/docs/juju-cli/latest/llms.txt"
BORING = {"juju", "error", "with", "that", "this", "have", "from", "been", "your", "using", "either", "please", "another", "given"}


def download(url):
    with urllib.request.urlopen(url, timeout=10) as response:
        data = response.read()
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return data.decode()


def get_words(text):
    words = re.findall(r"[a-z]{4,}", text.lower())
    return set(words) - BORING


def find_pages(error, index, limit=2):
    error_words = get_words(error)
    scored = []
    for title, url, about in re.findall(r"\[(.+?)\]\((\S+?)\)(.*)", index):
        score = 3 * len(error_words & get_words(title)) + len(error_words & get_words(about))
        if score > 2:
            scored.append((score, title, url))
    scored.sort(reverse=True)
    return [(title, url) for score, title, url in scored[:limit]]

def best_parts(page, error, size=6000):
    error_words = get_words(error)
    parts = re.split(r"\n(?=##+ )", page)
    parts.sort(key=lambda part: len(error_words & get_words(part)), reverse=True)
    return "\n".join(parts)[:size]

if __name__ == "__main__":
    error = 'ERROR No controllers registered. Please create a new controller using "juju bootstrap"'
    for title, url in find_pages(error, download(INDEX)):
        print(title, url)
        print(best_parts(download(url), error)[:500])
        print("-----")