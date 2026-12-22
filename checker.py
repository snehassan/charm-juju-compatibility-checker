# checks every revision of a charm (used by main.py and app.py)
from charmhub import get_channels, get_metadata
from rules import rule_passes
from concurrent.futures import ThreadPoolExecutor


def get_verdict(metadata, juju):
    rules = metadata.get("assumes")
    if not rules:
        return "UNKNOWN"
    if all(rule_passes(r, juju) for r in rules):
        return "YES"
    return "NO"


def check_charm(charm, juju):
    charm_id, channels = get_channels(charm)

    revisions = {}
    for entry in channels:
        number = entry["revision"]["revision"]
        channel = entry["channel"]
        name = f"{channel['track']}/{channel['risk']}"
        revisions.setdefault(number, []).append(name)

    with ThreadPoolExecutor() as pool:
        rules_list = list(pool.map(lambda number: get_metadata(charm_id, number), revisions))

    results = []
    for (number, names), metadata in zip(revisions.items(), rules_list):
        verdict = get_verdict(metadata, juju)
        results.append({"verdict": verdict, "revision": number, "channels": names})
    return results


def working_stable(results):
    names = []
    for result in results:
        if result["verdict"] == "YES":
            names.extend(result["channels"])
    stable = [name for name in names if name.endswith("/stable")]
    return list(dict.fromkeys(stable))