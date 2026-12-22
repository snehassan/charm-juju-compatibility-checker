#tests for rules.py

from rules import parse_version, rule_passes

def test_parse_version():
    assert parse_version("3.6") == (3, 6, 0)
    assert parse_version("3.10") > parse_version("3.9")

def test_simple_rules():
    assert rule_passes("juju >= 3.5", (3, 6, 0))
    assert not rule_passes("juju < 4", (4, 0, 0))

def test_nested_rule():
    rule = {"any-of": ["juju < 3", "juju >= 3.5"]}
    assert rule_passes(rule, (3, 6, 0))
    assert not rule_passes(rule, (3, 1, 0))
def test_all_of():
    rule = {"all-of": ["juju >= 3.5", "juju < 4"]}
    assert rule_passes(rule, (3, 6, 0))
    assert not rule_passes(rule, (4, 0, 0))