# the terminal version
import argparse
import sys
import urllib.error

from checker import check_charm, working_stable
from rules import parse_version

parser = argparse.ArgumentParser(description="Will this charm deploy?")
parser.add_argument("charm")
parser.add_argument("--juju", required=True)
args = parser.parse_args()

try:
    juju = parse_version(args.juju)
except ValueError:
    sys.exit(f"'{args.juju}' is not a Juju version. Try something like 3.6.0")

try:
    results = check_charm(args.charm, juju)
except urllib.error.HTTPError as error:
    if error.code == 404:
        sys.exit(f"No charm called '{args.charm}' on Charmhub.")
    sys.exit(f"Charmhub had a problem: {error}")

for result in results:
    print(result["verdict"], result["revision"], ", ".join(result["channels"]))

stable = working_stable(results)
print()
if stable:
    print(f"Stable channels that work: {', '.join(stable)}")
else:
    print(f"No stable channel is confirmed to work with Juju {args.juju}")