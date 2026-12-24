import pytest

from commitment_agent.dashboard import _roster_row, decrypt, encrypt


def test_encrypt_round_trip():
    payload = {"employees": [{"name": "Riya"}], "roster": []}
    blob = encrypt(payload, "correct horse battery")
    assert "Riya" not in blob["data"]
    assert decrypt(blob, "correct horse battery") == payload


def test_wrong_passphrase_fails():
    blob = encrypt({"a": 1}, "correct horse battery")
    with pytest.raises(Exception):
        decrypt(blob, "wrong passphrase!!")


def test_roster_row_normalizes():
    assert _roster_row("2026-12-25", "", "", "", "leave", " Xmas ", "") == \
        ["2026-12-25", "2026-12-25", "ALL", "", "LEAVE", "Xmas", ""]


def test_roster_row_rejects_bad_input():
    with pytest.raises(SystemExit):
        _roster_row("2026-12-25", "2026-12-20", "ALL", "", "LEAVE", "", "")
    with pytest.raises(SystemExit):
        _roster_row("2026-12-25", "", "ALL", "", "VACATION", "", "")
