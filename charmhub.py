#gets data from Charmhub

import json
import urllib.request
import yaml

API = "https://api.charmhub.io/v2/charms"


def get_channels(charm):
    # 1. open f"{API}/info/{charm}?fields=channel-map"
    # 2. load the JSON
    # 3. return the charm's id and its "channel-map" list
    pass


def get_metadata(charm_id, revision):
    # 1. build the request body as a dict (same as the second curl command)
    # 2. POST it to f"{API}/refresh"
    # 3. take results[0]["charm"]["metadata-yaml"]
    # 4. return yaml.safe_load(...) of that text
    pass


if __name__ == "__main__":
    charm_id, channels = get_channels("postgresql-k8s")
    print(charm_id, len(channels))