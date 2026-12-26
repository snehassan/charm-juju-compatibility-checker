from doctor import find_issues


def ids(text):
    return [issue["id"] for issue in find_issues(text)]


def test_controller_exists():
    assert ids('a controller called "X" already exists on this k8s cluster') == ["controller-exists"]


def test_strict_microk8s():
    assert ids('juju "4.1.0" can only work with strictly confined microk8s') == ["strict-microk8s"]


def test_unknown_error():
    assert ids("my cat sat on the keyboard") == []