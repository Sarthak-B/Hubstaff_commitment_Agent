import base64
import datetime as dt
import json

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from commitment_agent import roster_import as ri
from commitment_agent.team import Team

TEAM = Team.from_json(json.dumps([
    {"name": "Riya Sharma", "department": "Content", "type": "Full-time"},
    {"name": "Aman Gupta", "department": "Content", "type": "Intern", "hubstaff_name": "Aman G"},
    {"name": "Neha Rao", "department": "Design", "type": "Full-time"},
]), "[]").employees
TODAY = dt.date(2026, 12, 24)


def e(**kw):
    base = {"from": "2026-12-28", "to": "2026-12-28", "employee": "", "department": "", "status": "LEAVE",
            "label": "", "min_hours": "", "source_text": ""}
    return {**base, **kw}


def test_names_map_to_employees():
    out, warn = ri.normalize([e(employee="riya"), e(employee="Aman G", status="WEEK OFF"), e(employee="Neha  Rao.")], TEAM, TODAY)
    assert [(x["employee"], x["department"]) for x in out] == [("Aman Gupta", "Content"), ("Riya Sharma", "Content"), ("Neha Rao", "Design")]
    assert warn == []


def test_unknown_people_and_departments_are_reported_not_saved():
    out, warn = ri.normalize([e(employee="Vikram"), e(employee="Vikram", from_="x"), e(department="Sales")], TEAM, TODAY)
    assert out == []
    assert any("Vikram" in w and "2 entries" in w for w in warn)
    assert any("Sales" in w for w in warn)


def test_department_and_everyone_entries():
    out, _ = ri.normalize([e(department="content", status="HOLIDAY", label="Diwali holiday"), e(department="All", status="SUNDAY")], TEAM, TODAY)
    assert {(x["department"], x["status"], x["label"]) for x in out} == {("Content", "HOLIDAY", "Diwali holiday"), ("ALL", "SUNDAY", "")}


def test_consecutive_days_merge_and_duplicates_drop():
    raw = [e(employee="Riya Sharma", **{"from": d, "to": d}) for d in ("2026-12-28", "2026-12-29", "2026-12-30", "2026-12-30")]
    raw.append(e(employee="Riya Sharma", **{"from": "2027-01-02", "to": "2027-01-02"}))
    out, _ = ri.normalize(raw, TEAM, TODAY)
    assert [(x["from"], x["to"]) for x in out] == [("2026-12-28", "2026-12-30"), ("2027-01-02", "2027-01-02")]


def test_working_needs_minimum_and_bad_values_are_dropped():
    out, warn = ri.normalize([
        e(employee="Neha Rao", status="WORKING"),                      # no minimum: dropped
        e(employee="Neha Rao", status="WORKING", min_hours="4 hrs"),   # kept as 4:00
        e(employee="Neha Rao", status="HALF DAY", label="ignored"),
        e(employee="Neha Rao", status="PARTY"),                        # unknown status
        e(employee="Neha Rao", **{"from": "soon"}),                    # unreadable date
    ], TEAM, TODAY)
    assert [(x["status"], x["min_hours"], x["label"]) for x in out] == [("HALF DAY", "", ""), ("WORKING", "4:00", "")]
    assert any("unreadable date" in w for w in warn)


def test_sheet_chunks_repeat_headers_and_skip_empty_rows():
    rows = [["Name", "1 Dec", "2 Dec"], ["", "Mon", "Tue"], [""] * 3, ["Dept", "", ""]] + [[f"Person {i}", "WO", ""] for i in range(400)]
    chunks = ri.sheet_chunks([("Dec", rows), ("Empty", [["", ""]])], max_chars=2000)
    assert len(chunks) > 3
    assert all(c.startswith("### Tab: Dec\nR1: Name | 1 Dec | 2 Dec\nR2:  | Mon | Tue\nR4: Dept") for c in chunks)
    assert all(len(c) <= 2100 for c in chunks)
    assert "R3:" not in chunks[0]
    assert sum(c.count("Person ") for c in chunks) == 400


def test_encryption_round_trip_matches_dashboard_format():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
    aes = b"k" * 32
    wrapped = key.public_key().encrypt(aes, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    assert ri.unwrap_key(pem, base64.b64encode(wrapped).decode()) == aes
    assert ri.decrypt(aes, ri.encrypt(aes, b"roster")) == b"roster"


def test_run_import_image_path(monkeypatch):
    aes = b"a" * 32
    upload = ri.encrypt(aes, json.dumps({"mime": "image/png", "data": base64.b64encode(b"img").decode()}).encode())
    seen = {}

    def fake_read_image(client, model, image, mime, employees, today):
        seen.update(model=model, image=image, mime=mime)
        return [e(employee="Riya"), e(employee="Ghost")], ["Row 7 was blurry."]

    monkeypatch.setattr(ri, "read_image", fake_read_image)
    monkeypatch.setenv("GROQ_API_KEY", "test")
    result = ri.run_import("image", aes, None, upload, TEAM, TODAY, None, "text-model", "vision-model")
    assert seen == {"model": "vision-model", "image": b"img", "mime": "image/png"}
    assert [x["employee"] for x in result["entries"]] == ["Riya Sharma"]
    assert result["notes"] == ["Row 7 was blurry."] and "Ghost" in result["warnings"][0]
