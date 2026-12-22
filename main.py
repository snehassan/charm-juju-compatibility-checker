#joins the two and prints the answer

import argparse
import sys
import urllib.error
from rules import parse_version, rule_passes
from charmhub import get_channels, get_metadata


def get_verdict(metadata, juju):
    rules = metadata.get("assumes")
    if not rules:
        return "UNKNOWN"
    if all(rule_passes(r, juju) for r in rules):
        return "YES"
    return "NO"

parser = argparse.ArgumentParser(description="Will this charm deploy?")
parser.add_argument("charm")
parser.add_argument("--juju", required=True)
args = parser.parse_args()
try:
    juju = parse_version(args.juju)
except ValueError:
    sys.exit(f"'{args.juju}' is not a Juju version. Try something like 3.6.0")

try:
    charm_id, channels = get_channels(args.charm)
except urllib.error.HTTPError as error:
    if error.code == 404:
        sys.exit(f"No charm called '{args.charm}' on Charmhub.")
    sys.exit(f"Charmhub had a problem: {error}")
revisions = {}
for entry in channels:
    number = entry["revision"]["revision"]
    channel = entry["channel"]
    name = f"{channel['track']}/{channel['risk']}"
    revisions.setdefault(number, []).append(name)
good = []
for number, names in revisions.items():
    metadata = get_metadata(charm_id, number)
    verdict = get_verdict(metadata, juju)
    print(verdict, number, ", ".join(names))
    if verdict == "YES":
        good.extend(names)

stable = [name for name in good if name.endswith("stable")]

print()
if stable:
    if stable:
        choices = list(dict.fromkeys(stable))
    print(f"Stable channels that work: {', '.join(choices)}")
elif good:
    print(f"No stable channel fits, but you could test {good[0]}")
else:
    print(f"No channel is confirmed to work with Juju {args.juju}")