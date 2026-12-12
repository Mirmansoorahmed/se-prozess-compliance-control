"""Senior-review fixes 12 Dec 2026: silent-failure paths."""

from datetime import date

import pytest

from se_control.ai_triage import ai_triage_findings
from se_control.documents import extract_document
from se_control.se_auftraege import (
    Auffaelligkeit,
    DocumentExtract,
    SEAuftrag,
    SEConfig,
    SEError,
    load_se_config,
    verify_findings,
)
from se_control.workflow import WorkflowConfig, WorkflowError

AS_OF = date(2026, 12, 12)


def _order(**kw):
    base = dict(se_id="SE-1", application="App", bearbeiter="Anna",
                verantwortlicher="Ben", status="abgeschlossen",
                created=date(2026, 9, 1),
                documents=("Architektur", "Sicherheit",
                           "Testkonzept", "Freigabe"))
    base.update(kw)
    return SEAuftrag(**base)


def test_four_eyes_finding_not_verified_by_closure():
    prev = [Auffaelligkeit(
        id="AFF-SE-1-FOUR-EYES", control="c", type="quantitative",
        se_auftrag="SE-1", expected="e", actual="a", severity="high")]
    fresh = [_order(freigeber="Anna")]  # closed+docs, still self-approved
    out = verify_findings(prev, fresh, SEConfig(), AS_OF)
    assert out[0].status == "open"


def test_ai_triage_never_verified_by_export():
    prev = [Auffaelligkeit(
        id="AFF-SE-1-AI-SICHERHEIT", control="c", type="ai-triage",
        se_auftrag="SE-1", expected="e", actual="a", severity="medium")]
    out = verify_findings(prev, [_order()], SEConfig(), AS_OF)
    assert out[0].status == "open"


def test_age_finding_still_verifies_when_closed_complete():
    prev = [Auffaelligkeit(
        id="AFF-SE-1-AGE", control="c", type="quantitative",
        se_auftrag="SE-1", expected="e", actual="a", severity="high")]
    out = verify_findings(prev, [_order()], SEConfig(), AS_OF)
    assert out[0].status == "verified"


def test_quoted_false_in_yaml_fails_loudly(tmp_path):
    path = tmp_path / "r.yaml"
    path.write_text('se_auftraege:\n  four_eyes: "false"\n')
    with pytest.raises(SEError):
        load_se_config(path)


def test_empty_required_documents_fails_loudly(tmp_path):
    path = tmp_path / "r.yaml"
    path.write_text("se_auftraege:\n  required_documents: []\n")
    with pytest.raises(SEError):
        load_se_config(path)


def test_evidence_empty_criticalities_rejected():
    with pytest.raises(SEError):
        SEConfig(evidence_freshness=(("Sicherheitstest", 12, ()),))


def test_ai_finding_ids_unique_for_duplicate_extracts():
    extract = DocumentExtract(se_id="SE-1", document="Sicherheit",
                              text="tbd")
    findings = ai_triage_findings([extract, extract], SEConfig(), AS_OF)
    assert len({f.id for f in findings}) == len(findings) == 2


def test_workflow_config_rejects_bool_and_string_ints():
    with pytest.raises(WorkflowError):
        WorkflowConfig(reminder_days=True)
    with pytest.raises(WorkflowError):
        WorkflowConfig(max_loops="4")


def test_docx_doctype_refused(tmp_path):
    import zipfile
    path = tmp_path / "evil.docx"
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("word/document.xml",
                   '<?xml version="1.0"?><!DOCTYPE x [<!ENTITY a "b">]>'
                   "<w:document/>")
    result = extract_document(path)
    assert "DOCTYPE" in result.error
