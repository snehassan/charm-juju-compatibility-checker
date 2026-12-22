#joins the two and prints the answer

import argparse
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
juju = parse_version(args.juju)

charm_id, channels = get_channels(args.charm)
revisions = {}
for entry in channels:
    number = entry["revision"]["revision"]
    channel = entry["channel"]
    name = f"{channel['track']}/{channel['risk']}"
    revisions.setdefault(number, []).append(name)
for number, names in revisions.items():
    metadata = get_metadata(charm_id, number)
    print(get_verdict(metadata, juju), number, ", ".join(names))