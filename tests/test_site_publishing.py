"""Guards on what reaches archflowai.dev.

`docs/` is the GitHub Pages source, so anything reachable there is published. It
used to be allow-by-default with a hand-maintained deny list in `_config.yml`,
which failed twice: the list still excluded a file that no longer existed, and a
working document naming every known security finding was committed and would have
rendered at archflowai.dev/remediation-backlog on the next build.

The site is now deny-by-default. Internal work lives in `docs/internal/`, excluded
wholesale, and these tests fail if anything escapes.
"""

from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"

# The complete published surface. Adding to it is a deliberate act.
# compare/ holds the comparison pages, linked from the homepage.
# reference/ holds the reference pages extracted from the README (installation,
# workflow, onboarding, commands, project structure, privacy and security).
PUBLISHED_MD = {"guides", "compare", "reference"}


def excludes():
    return set(yaml.safe_load((DOCS / "_config.yml").read_text()).get("exclude") or [])


def test_internal_is_excluded_wholesale():
    assert "internal" in excludes(), "docs/internal/ must be excluded from the site build"


def test_no_per_file_exclude_list():
    """A per-file list has to be edited by whoever adds a doc. It drifted before."""
    per_file = [e for e in excludes() if str(e).endswith(".md")]
    assert not per_file, (
        f"per-file excludes are back: {per_file}. Move the file into docs/internal/ instead — "
        "a list only protects the files someone remembered to add."
    )


def test_no_stray_markdown_at_the_docs_root():
    """Anything here publishes. There is no legitimate case for it."""
    stray = sorted(p.name for p in DOCS.glob("*.md"))
    assert not stray, (
        f"markdown at docs/ root would publish to archflowai.dev: {stray}. "
        "Move it to docs/internal/."
    )


def test_only_the_guides_directory_publishes_markdown():
    ex = excludes()
    rendered = []
    for path in DOCS.rglob("*.md"):
        rel = path.relative_to(DOCS)
        top = rel.parts[0]
        if top in ex or top in {"_site", "vendor", ".bundle"}:
            continue
        rendered.append(str(rel))
    unexpected = [r for r in rendered if Path(r).parts[0] not in PUBLISHED_MD]
    assert not unexpected, f"these would publish: {sorted(unexpected)}"


def test_internal_docs_are_not_tracked_by_default():
    """New working docs must be ignored without anyone remembering.

    Three design records predate this and are explicitly un-ignored; everything
    else under docs/internal/ stays out of git.
    """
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
    import subprocess
    out = subprocess.run(["git", "ls-files", "docs/"], cwd=REPO,
                         capture_output=True, text=True).stdout
    for sensitive in ("remediation-backlog", "agent-definitions-audit",
                      "security-audit-remediation"):
        assert sensitive not in out, f"{sensitive} is tracked in git"


# --------------------------------------------------------------------------
# Command inventory
#
# README said "Twelve commands" while shipping 14, and the site listed 8 of the
# 11 it claimed. Both drifted the same way: a command was added and the prose
# that counts them was not. The fix was to delete the counts; these tests keep
# them deleted and keep the enumerations complete.
# --------------------------------------------------------------------------

import re

COMMANDS = REPO / "plugin" / "commands"
README = REPO / "README.md"
INDEX = DOCS / "index.html"

# Featured separately on the site as the day-to-day loop, so they are not in the
# "plus the rest" list and must not be required there.
SITE_FEATURED = {"status", "feature", "groom"}


def shipped():
    return {p.stem for p in COMMANDS.glob("*.md")}


def test_readme_lists_every_shipped_command():
    body = README.read_text()
    missing = sorted(c for c in shipped() if f"/archflow:{c}" not in body)
    assert not missing, f"README documents no /archflow:<name> entry for: {missing}"


def test_the_site_lists_every_shipped_command():
    body = INDEX.read_text()
    missing = sorted(
        c for c in shipped() - SITE_FEATURED
        if not re.search(rf'font-mono text-xs">{re.escape(c)}</span>', body)
    )
    assert not missing, f"archflowai.dev omits these commands from the reference list: {missing}"


def test_no_document_states_a_total_command_count():
    """A total is a second copy of the inventory, and it drifts on the next command.

    Deliberately narrow. "Three commands, most days" on the site is a curated
    day-to-day loop, not an inventory claim, and it stays true when a fifteenth
    command ships. What is banned is a number that HAS to change when
    plugin/commands/ changes: "twelve commands, all namespaced", "plus eight
    more", "there are ten in total".
    """
    number = r"(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|\d+)"
    totals = [
        rf"\b{number}\s+more\b",                          # "plus eight more"
        rf"\b{number}\s+commands?,?\s+all\b",             # "twelve commands, all namespaced"
        rf"\b{number}\s+commands?\s+in\s+total\b",
        rf"\bthere\s+are\s+{number}\s+(?:in\s+total|commands?)\b",
    ]
    for path in (README, INDEX):
        body = path.read_text()
        for pattern in totals:
            hit = re.search(pattern, body, re.I)
            assert not hit, (
                f"{path.name} states a total command count ({hit.group(0)!r}). "
                "Enumerate them or say nothing — a total only ever goes stale."
            )


def test_the_bare_argument_form_is_never_documented():
    """CLAUDE.md: all commands are /archflow:<name>; there is no /archflow <sub> form."""
    pattern = re.compile(r"/archflow\s+(status|feature|groom|init|onboard|release|mode)")
    for path in (README, INDEX):
        hit = pattern.search(path.read_text())
        assert not hit, f"{path.name} documents the retired argument form: {hit.group(0)!r}"


def test_homepage_structured_data_version_matches_the_plugin():
    """softwareVersion in the homepage JSON-LD is typed by hand and drifted before."""
    import json
    import re

    html = (DOCS / "index.html").read_text()
    versions = re.findall(r'"softwareVersion"\s*:\s*"([^"]+)"', html)
    plugin = json.loads((REPO / "plugin" / ".claude-plugin" / "plugin.json").read_text())["version"]
    assert versions, "homepage JSON-LD has no softwareVersion"
    assert set(versions) == {plugin}, (
        f"homepage softwareVersion {versions} != plugin.json {plugin}; bump docs/index.html with the release"
    )


# --------------------------------------------------------------------------
# Search basics
#
# Until December 2026 only "/" carried the PostHog snippet, so no guide or
# comparison page ever recorded a view; two comparison pages rendered two
# <h1>s; and the sitemap had no lastmod. These keep each of those fixed.
# --------------------------------------------------------------------------

LAYOUT = DOCS / "_layouts" / "guide.html"
ANALYTICS = DOCS / "_includes" / "analytics.html"
SITEMAP = DOCS / "sitemap.xml"


def published_pages():
    """Every markdown page that renders with the guide layout, with its permalink."""
    pages = {}
    for top in PUBLISHED_MD:
        for path in (DOCS / top).glob("*.md"):
            front = yaml.safe_load(path.read_text().split("---", 2)[1])
            pages[path] = front
    return pages


def test_every_guide_page_loads_analytics():
    assert "{% include analytics.html %}" in LAYOUT.read_text(), (
        "the guide layout no longer includes analytics.html, so guides and "
        "comparison pages record no pageviews"
    )


def test_analytics_include_matches_the_homepage_project():
    """index.html is not run through Jekyll, so it keeps its own copy of the key."""
    def setting(name, text):
        found = re.findall(rf"window\.{name}\s*=\s*'([^']+)'", text)
        assert len(found) == 1, f"{name} should be set once, found {found}"
        return found[0]

    home, inc = INDEX.read_text(), ANALYTICS.read_text()
    for name in ("POSTHOG_KEY", "POSTHOG_HOST"):
        assert setting(name, home) == setting(name, inc), (
            f"{name} differs between docs/index.html and docs/_includes/analytics.html"
        )
    assert "persistence: 'memory'" in inc, "the include must stay cookie-free like the homepage"


def test_markdown_pages_have_no_h1_of_their_own():
    """The layout renders the h1 from `heading` or `title`. A "# " line is a second one."""
    for path in published_pages():
        in_code = False
        for line in path.read_text().split("---", 2)[2].splitlines():
            if line.startswith("```"):
                in_code = not in_code
            if not in_code and line.startswith("# "):
                raise AssertionError(
                    f"{path.relative_to(DOCS)} has its own h1 ({line!r}); move it to `heading:`"
                )


def test_sitemap_lists_every_page_with_a_lastmod():
    xml = SITEMAP.read_text()
    entries = re.findall(r"<url>(.*?)</url>", xml, re.S)
    locs = set()
    for entry in entries:
        loc = re.search(r"<loc>https://archflowai\.dev([^<]*)</loc>", entry)
        assert loc, f"sitemap entry without an archflowai.dev loc: {entry.strip()!r}"
        assert re.search(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", entry), (
            f"{loc.group(1)} has no lastmod in sitemap.xml"
        )
        locs.add(loc.group(1))
    assert "/" in locs
    missing = sorted(
        front["permalink"] for front in published_pages().values() if front["permalink"] not in locs
    )
    assert not missing, f"published pages missing from sitemap.xml: {missing}"
