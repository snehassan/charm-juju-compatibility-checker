#joins the two and prints the answer

import argparse
from rules import parse_version, rule_passes
from charmhub import get_channels, get_metadata

# 1. read the charm name and --juju with argparse
# 2. call get_channels
# 3. for each different revision, call get_metadata
# 4. no "assumes" -> UNKNOWN, all rules pass -> YES, otherwise NO
# 5. print the verdict, channel and revision