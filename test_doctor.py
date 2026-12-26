from doctor import find_issues


def ids(text):
    return [issue["id"] for issue in find_issues(text)]


def test_snap_cgroup():
    assert ids("/user.slice/session-3.scope is not a snap cgroup for tag snap.juju.juju") == ["snap-cgroup"]


def test_controller_exists():
    assert ids('a controller called "X" already exists on this k8s cluster') == ["controller-exists"]


def test_strict_microk8s():
    assert ids('juju "4.1.0" can only work with strictly confined microk8s') == ["strict-microk8s"]


def test_no_api_address():
    assert ids("no controller API addresses; is bootstrap still in progress?") == ["no-api-address"]


def test_apparmor_socket():
    assert ids("dial tcp 10.152.183.1:443: socket: permission denied") == ["apparmor-socket"]


def test_pending_volume():
    assert ids("FailedScheduling: binding volumes: context deadline exceeded") == ["pending-volume"]


def test_unknown_error():
    assert ids("my cat sat on the keyboard") == []


def test_timeout_alone_is_not_a_storage_problem():
    assert ids("context deadline exceeded") == []