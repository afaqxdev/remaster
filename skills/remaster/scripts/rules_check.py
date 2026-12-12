#!/usr/bin/env python3
"""Check a Flutter project's lib/ against common project rules. Reports file:line, exits 1 on errors.

Heuristic (regex) checks, so they catch the usual AI shortcuts, not every case — the
manual checklist still applies. Thresholds and folders come from the project's own rules.

  python3 rules_check.py <flutter-project>                       # defaults
  python3 rules_check.py <project> --max-screen-lines 200 --max-file-lines 300 --l10n auto
  python3 rules_check.py --selftest
"""
import argparse
import re
import sys
import tempfile
from pathlib import Path

SDK_IMPORTS = re.compile(r"import\s+'package:(cloud_firestore|firebase_\w+|http|dio|supabase_flutter|"
                         r"shared_preferences|sqflite|hive|purchases_flutter|google_mobile_ads)/")
UI_DIRS = ("/screens/", "/widgets/", "/components/", "/views/", "/pages/", "/presentation/")
TOKEN_FILES = ("/core/constants/", "/core/theme/", "/theme/", "/constants/")

CHECKS = [  # (id, severity, regex, message, applies-to predicate)
    ("hardcoded-color", "error", re.compile(r"\bColor\(0x|\bColors\.(?!transparent\b)\w+"),
     "hardcoded colour — use AppColors / colorScheme", lambda p: not _in(p, TOKEN_FILES)),
    ("raw-font", "error", re.compile(r"fontFamily\s*:"),
     "font family outside the theme — use textTheme / AppTextStyles", lambda p: not _in(p, TOKEN_FILES)),
    ("raw-asset", "error", re.compile(r"""['"]assets/"""),
     "inline asset path — declare it in app_images.dart / app_icons.dart",
     lambda p: not re.search(r"app_(images|icons)\.dart$", p)),
    ("sdk-in-ui", "error", SDK_IMPORTS,
     "SDK imported in UI — go through a viewmodel / repository / service", lambda p: _in(p, UI_DIRS)),
    ("manual-dark-check", "error", re.compile(r"\bisDark\b|Brightness\.dark"),
     "manual dark-mode branch in UI — use ThemeData / ThemeExtension", lambda p: _in(p, UI_DIRS)),
    ("magic-spacing", "warn",
     re.compile(r"(EdgeInsets\.(all|symmetric|only|fromLTRB)\([^)]*\d|SizedBox\((height|width):\s*\d|"
                r"BorderRadius\.circular\(\d)"),
     "number literal for spacing/radius — use AppDimens", lambda p: not _in(p, TOKEN_FILES)),
    ("map-in-children", "warn", re.compile(r"\.map\(.*\)\.toList\(\)|\.\.\.\w+\.map\("),
     "list built with .map() — use ListView.builder / GridView.builder if it can grow", lambda p: _in(p, UI_DIRS)),
    ("bare-ignore", "error", re.compile(r"//\s*ignore(_for_file)?:\s*[\w,\s]+$"),
     "// ignore: without a reason — add a one-line explanation", lambda p: True),
]
LITERAL_TEXT = re.compile(r"""\bText\(\s*['"][^'"]*[A-Za-z][^'"]*['"]""")


def _in(path, parts):
    return any(part in path for part in parts)


SCREEN_NAME = re.compile(r"_(screen|page|view|shell)\.dart$")


def check(project, max_screen_lines=200, l10n="auto", max_file_lines=300):
    lib = Path(project) / "lib"
    if not lib.is_dir():
        return [("error", f"{lib}", 0, "no lib/ folder — is this a Flutter project?")]
    use_l10n = (l10n == "on") or (l10n == "auto" and (
        (Path(project) / "l10n.yaml").exists() or any(lib.rglob("*.arb"))))
    findings = []
    for f in sorted(lib.rglob("*.dart")):
        if f.name.endswith((".g.dart", ".freezed.dart")) or "/l10n/" in f.as_posix() or "generated" in f.parts:
            continue
        rel = "/" + f.relative_to(project).as_posix()
        if not re.fullmatch(r"[a-z0-9_]+\.dart", f.name):
            findings.append(("error", rel, 1, "file name is not snake_case"))
        lines = f.read_text(errors="replace").splitlines()
        # every line counts except imports/exports/parts (blank lines too, as the rules say)
        size = sum(1 for l in lines if not l.lstrip().startswith(("import ", "export ", "part ")))
        is_screen = SCREEN_NAME.search(f.name) or _in(rel, ("/screens/", "/pages/", "/views/"))
        limit = max_screen_lines if is_screen else max_file_lines
        if size > limit:
            kind = "screen" if is_screen else "file"
            findings.append(("error", rel, 1, f"{kind} has {size} lines (limit {limit}) — split it: sections into "
                                              "the feature's widgets/, logic into the viewmodel [file-size]"))
        for n, line in enumerate(lines, 1):
            if line.lstrip().startswith("///"):
                continue
            for _id, sev, rx, msg, applies in CHECKS:
                if applies(rel) and rx.search(line):
                    findings.append((sev, rel, n, f"{msg} [{_id}]"))
            if use_l10n and LITERAL_TEXT.search(line) and not _in(rel, TOKEN_FILES):
                findings.append(("error", rel, n, "hardcoded user-facing text — use AppLocalizations [l10n]"))
    return findings


def selftest():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "lib/features/home/screens").mkdir(parents=True)
        (root / "lib/core/constants").mkdir(parents=True)
        (root / "lib/l10n").mkdir(parents=True)
        (root / "lib/l10n/app_en.arb").write_text("{}")
        (root / "lib/core/constants/app_colors.dart").write_text("const brand = Color(0xFF112233);\n")
        bad = ["import 'package:cloud_firestore/cloud_firestore.dart';", "Text('Hello')",
               "color: Colors.red,", "Image.asset('assets/logo.png')", "padding: EdgeInsets.all(16),",
               "// ignore: avoid_print"] + ["x();"] * 201
        (root / "lib/features/home/screens/home_screen.dart").write_text("\n".join(bad))
        ids = " ".join(m for _, _, _, m in check(root))
        for want in ("sdk-in-ui", "[l10n]", "hardcoded-color", "raw-asset", "magic-spacing", "bare-ignore",
                     "limit 200"):
            assert want in ids, want
        assert not any("app_colors" in p for _, p, _, _ in check(root)), "token files must be allowed"
        (root / "lib/features/home/home_shell.dart").write_text("\n" * 250)  # not named _screen, still a screen
        (root / "lib/core/big_service.dart").write_text("\n" * 400)
        sizes = [p for _, p, _, m in check(root) if "[file-size]" in m]
        assert any("home_shell" in p for p in sizes) and any("big_service" in p for p in sizes), sizes
    print("selftest OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", nargs="?")
    ap.add_argument("--max-screen-lines", type=int, default=200)
    ap.add_argument("--max-file-lines", type=int, default=300)
    ap.add_argument("--l10n", choices=["auto", "on", "off"], default="auto")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.project:
        ap.error("project path required")
    findings = check(a.project, a.max_screen_lines, a.l10n, a.max_file_lines)
    for sev, path, n, msg in findings:
        print(f"{sev.upper():5} {path.lstrip('/')}:{n}  {msg}")
    errors = sum(1 for f in findings if f[0] == "error")
    print(f"\n{errors} errors, {len(findings) - errors} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
