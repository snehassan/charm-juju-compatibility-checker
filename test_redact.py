from redact import hide_secrets


def test_hides_password():
    assert hide_secrets("password=hunter2") == "password=[HIDDEN]"


def test_hides_token():
    assert "abc123" not in hide_secrets("Authorization: Bearer abc123")


def test_hides_login_in_link():
    assert "hunter2" not in hide_secrets("postgresql://admin:hunter2@10.1.2.3:5432/db")


def test_keeps_normal_errors():
    error = "dial tcp 10.152.183.1:443: socket: permission denied"
    assert hide_secrets(error) == error