"""se_control — SE-Prozess Compliance Control.

Quantitative + qualitative compliance control over SE-Aufträge:
deterministic rules, document triage (flag only, human decides),
finding loop with reminder/reply tracking and verified closure.
The secondary legacy workbook formula checker also lives here.
Inputs are opened read-only and never modified.

Fictional lab project — see README.md. Synthetic data only.
"""

__version__ = "0.1.0"

from .engine import Finding, run_checks
from .rules import Rule, RuleError, load_rules
from .se_auftraege import (
    Auffaelligkeit,
    SEAuftrag,
    SEConfig,
    SEError,
    load_export,
    load_se_config,
    run_se_checks,
    triage_document,
    verify_findings,
)
from .workbook import WorkbookError, WorkbookView

__all__ = [
    "Auffaelligkeit",
    "Finding",
    "Rule",
    "RuleError",
    "SEAuftrag",
    "SEConfig",
    "SEError",
    "WorkbookError",
    "WorkbookView",
    "__version__",
    "load_export",
    "load_rules",
    "load_se_config",
    "run_checks",
    "run_se_checks",
    "triage_document",
    "verify_findings",
]
