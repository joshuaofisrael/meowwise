#!/usr/bin/env python3
"""Inventory legal pages / contacts and spot-check changed pages for link health."""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEGAL = [
    "terms.html",
    "privacy.html",
    "disclaimer.html",
    "editorial-disclosure.html",
    "contact.html",
    "about.html",
    "photo-credits.html",
    "image-policy/index.html",
    "thanks.html",
    "404.html",
]
CHANGED = [
    "index.html",
    "toxic-to-cats.html",
    "privacy.html",
    "teachers/index.html",
    "disclaimer.html",
    "editorial-disclosure.html",
    "contact.html",
    "about.html",
    "games/index.html",
]


def exists(rel: str) -> bool:
    return (ROOT / rel).exists()


def local_targets(html: str, page: str):
    base = Path(page).parent
    out = []
    for m in re.finditer(r'(?:href|src)="([^"#?]+)(?:[?#][^"]*)?"', html):
        href = m.group(1)
        if href.startswith(("http://", "https://", "mailto:", "tel:", "data:", "//")):
            continue
        if href.startswith("/"):
            target = href.lstrip("/")
            if target.endswith("/") or target == "":
                target = (target + "index.html") if not target.endswith("index.html") else target
            elif not Path(target).suffix:
                # clean URLs not used in local build; skip
                pass
        else:
            target = str((base / href).as_posix())
            target = os.path.normpath(target)
        out.append(target)
    return out


def check_live(path: str):
    url = "https://meowwise.com/" + path.replace("index.html", "")
    try:
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "MeowWiseLegalGate/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return {"url": url, "status": r.status}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code}
    except Exception as e:
        return {"url": url, "status": "error", "error": str(e)}


def main():
    inventory = []
    for rel in LEGAL:
        text = (ROOT / rel).read_text(encoding="utf-8") if exists(rel) else ""
        inventory.append({
            "path": rel,
            "present": exists(rel),
            "has_llc": "Joshua Israel Ventures LLC" in text,
            "has_contact": ("contact.html" in text) or ("mailto:" in text) or ("formsubmit" in text),
            "mentions_adsense_active": bool(re.search(r"may (show|display) advertisements from Google AdSense", text, re.I)),
            "mentions_tracking_disabled": "disabled" in text.lower() and ("analytics" in text.lower() or "adsense" in text.lower() or "tracking" in text.lower()),
        })

    link_issues = []
    for rel in CHANGED:
        if not exists(rel):
            link_issues.append({"page": rel, "issue": "missing page"})
            continue
        html = (ROOT / rel).read_text(encoding="utf-8")
        for t in local_targets(html, rel):
            if t.endswith((".html", ".css", ".svg", ".webp", ".png", ".jpg", ".jpeg", ".txt", ".xml")) or t.endswith("/index.html"):
                if not exists(t) and not exists(t.rstrip("/")):
                    # allow directory indexes
                    if not (t.endswith("/") and exists(t + "index.html")):
                        if Path(t).suffix:
                            link_issues.append({"page": rel, "broken_local": t})

    live = [check_live(p) for p in ["", "toxic-to-cats.html", "privacy.html", "teachers/", "games/"]]

    child = {
        "games_pages": sorted(str(p.relative_to(ROOT)) for p in (ROOT / "games").rglob("*.html")),
        "teachers_pages": sorted(str(p.relative_to(ROOT)) for p in (ROOT / "teachers").rglob("*.html")),
        "privacy_documents_child_directed": "#child-directed" in (ROOT / "privacy.html").read_text(encoding="utf-8"),
    }

    out = {
        "legal_pages": inventory,
        "local_link_issues_on_changed_pages": link_issues,
        "live_url_checks": live,
        "child_directed_inventory": child,
        "notes": [
            "Live Cloudflare Pages build may be ahead of repo (GA4 loads on live as of fetch).",
            "ads.txt kept (currently empty / AdSense detached) and not deleted.",
        ],
    }
    path = ROOT / "_legal_hold" / "legal-pages-check.json"
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({
        "wrote": str(path),
        "legal_present": all(i["present"] for i in inventory),
        "local_link_issue_count": len(link_issues),
        "live_statuses": [x.get("status") for x in live],
    }, indent=2))
    return 0 if all(i["present"] for i in inventory) else 1


if __name__ == "__main__":
    sys.exit(main())
