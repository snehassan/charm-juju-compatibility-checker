#compares versions and checks rules (no internet)


def parse_version(text):
    # "3.6" -> (3, 6, 0)
    nums = [int(x) for x in text.split(".")]
    return tuple((nums + [0] * 3)[:3])


def rule_passes(rule, juju):
    if isinstance(rule, dict):
        if "any-of" in rule:
            return any(rule_passes(r, juju) for r in rule["any-of"])
        if "all-of" in rule:
            return all(rule_passes(r, juju) for r in rule["all-of"])
        raise ValueError(f"I don't understand this group: {rule}")

    if rule == "k8s-api":
        return True

    name, operator, wanted = rule.split()
    wanted = parse_version(wanted)

    if operator == ">=":
        return juju >= wanted
    if operator == "<":
        return juju < wanted
    raise ValueError(f"I don't understand this rule: {rule}")