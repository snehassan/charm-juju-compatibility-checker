from doctor import diagnose, find_issues, read_version_error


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


def test_reads_charm_and_version():
    error = '''charm requires Juju version < 4.0.0, model has version 4.1.0
ERROR failed to deploy charm "postgresql-k8s"'''
    assert read_version_error(error) == ("postgresql-k8s", "4.1.0")


def test_other_errors_are_not_version_errors():
    assert read_version_error("my cat sat on the keyboard") is None

def test_diagnose_includes_version_issue(monkeypatch):
    monkeypatch.setattr("doctor.stable_channels", lambda charm, version: ["16/stable"])
    error = 'model has version 4.1.0\nERROR failed to deploy charm "postgresql-k8s"'
    assert diagnose(error)[0]["id"] == "juju-version"