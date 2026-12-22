#gets data from Charmhub

import json
import urllib.request
import yaml
import urllib.parse

API = "https://api.charmhub.io/v2/charms"


def get_channels(charm):
    url = f"{API}/info/{urllib.parse.quote(charm)}?fields=channel-map"
    with urllib.request.urlopen(url) as response:
        info = json.load(response)
    return info["id"], info["channel-map"]



def get_metadata(charm_id, revision):
    body = {
        "context": [],
        "actions": [{
            "action": "download",
            "instance-key": "1",
            "id": charm_id,
            "revision": revision,
        }],
        "fields": ["metadata-yaml", "revision"],
    }
    request = urllib.request.Request(
        f"{API}/refresh",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request) as response:
        reply = json.load(response)
    text = reply["results"][0]["charm"]["metadata-yaml"]
    return yaml.safe_load(text)


if __name__ == "__main__":
    charm_id, channels = get_channels("postgresql-k8s")
    print(charm_id, len(channels))
    metadata = get_metadata(charm_id, 957)
    print(metadata["assumes"])
    for entry in channels:
        channel = entry["channel"]
        print(channel["track"], channel["risk"], entry["revision"]["revision"])