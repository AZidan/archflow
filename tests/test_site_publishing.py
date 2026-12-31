"""Guards on what this public repository tracks under docs/, and on the README.

The site (archflowai.dev) used to be built from `docs/` here. It now lives in the
archflow-site repository, and the checks on its pages moved with it. What stays:

- `docs/` holds only Archflow's own records (QA reports, acceptance reports and
  release notes). Internal working docs live in `docs/internal/`, a symlink into
  a private repository that must never be tracked. A working document naming
  every known security finding was once committed here by mistake.
- The README enumerates the shipped commands and states no total.
"""

import re
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"
COMMANDS = REPO / "plugin" / "commands"
README = REPO / "README.md"

# Everything tracked under docs/. Adding to it is a deliberate act.
TRACKED_DOCS = {"qa-reports", "acceptance-reports", "releases"}


def tracked_docs():
    out = subprocess.run(["git", "ls-files", "docs/"], cwd=REPO,
                         capture_output=True, text=True).stdout
    return out.split()


def test_docs_tracks_only_the_repository_records():
    """The site moved out. A page or asset committed here would only add weight to
    every plugin install, and would not be published anywhere."""
    unexpected = sorted(f for f in tracked_docs() if Path(f).parts[1] not in TRACKED_DOCS)
    assert not unexpected, (
        f"unexpected files under docs/: {unexpected}. Site pages and assets belong in "
        "the archflow-site repository."
    )


def test_internal_docs_are_not_tracked_by_default():
    """New working docs must be ignored without anyone remembering."""
    gitignore = (REPO / ".gitignore").read_text()
    # docs/internal is a symlink into the archflow-internal repo, so the ignore rule
    # names the link itself (`docs/internal`); `docs/internal/*` would not match it.
    ignore_lines = {l.strip() for l in gitignore.splitlines()}
    assert ignore_lines & {"docs/internal", "docs/internal/", "docs/internal/*"}, (
        "docs/internal/ is not ignored by default"
    )
    exceptions = [l.strip() for l in gitignore.splitlines() if l.strip().startswith("!docs/internal/")]
    assert len(exceptions) <= 5, (
        f"{len(exceptions)} exceptions to the internal-docs ignore. Each one is a file that "
        "will be committed; keep the list short and deliberate."
    )


def test_the_security_backlog_is_not_tracked():
    """It names every known weakness, with reproduction detail."""
    out = "\n".join(tracked_docs())
    for sensitive in ("remediation-backlog", "agent-definitions-audit",
                      "security-audit-remediation"):
        assert sensitive not in out, f"{sensitive} is tracked in git"


# --------------------------------------------------------------------------
# Command inventory
#
# README said "Twelve commands" while shipping 14. A command was added and the
# prose that counts them was not. The fix was to delete the count; these tests
# keep it deleted and keep the enumeration complete.
# --------------------------------------------------------------------------

def shipped():
    return {p.stem for p in COMMANDS.glob("*.md")}


def test_readme_lists_every_shipped_command():
    body = README.read_text()
    missing = sorted(c for c in shipped() if f"/archflow:{c}" not in body)
    assert not missing, f"README documents no /archflow:<name> entry for: {missing}"


def test_readme_states_no_total_command_count():
    """A total is a second copy of the inventory, and it drifts on the next command."""
    number = r"(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|\d+)"
    totals = [
        rf"\b{number}\s+more\b",
        rf"\b{number}\s+commands?,?\s+all\b",
        rf"\b{number}\s+commands?\s+in\s+total\b",
        rf"\bthere\s+are\s+{number}\s+(?:in\s+total|commands?)\b",
    ]
    body = README.read_text()
    for pattern in totals:
        hit = re.search(pattern, body, re.I)
        assert not hit, (
            f"README.md states a total command count ({hit.group(0)!r}). "
            "Enumerate them or say nothing."
        )


def test_the_bare_argument_form_is_never_documented():
    """CLAUDE.md: all commands are /archflow:<name>; there is no /archflow <sub> form."""
    hit = re.search(r"/archflow\s+(status|feature|groom|init|onboard|release|mode)", README.read_text())
    assert not hit, f"README.md documents the retired argument form: {hit.group(0)!r}"


def test_readme_images_and_reference_links_point_at_the_site():
    """Relative docs/ paths broke when the site moved out, and an image kept here
    would be downloaded by every plugin install."""
    hits = re.findall(r'(?:src="|\]\()docs/[^")]+', README.read_text())
    assert not hits, f"README still points into docs/: {hits}"
