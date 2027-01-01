#!/usr/bin/env python3
"""Consent / tracking network test for MeowWise legal gate.

Runs Playwright against LIVE meowwise.com and a local static build.
Records third-party tracker requests, cookies and localStorage for:
  (1) first load before interaction
  (2) after Reject (when a banner exists)
  (3) after withdraw via Cookie settings (when present)
  (4) after Accept (when a banner exists)
  plus Sec-GPC: 1
US (en-US, America/New_York) and EEA-like (de-DE, Europe/Berlin) contexts.
Note: real geo-IP cannot be simulated.
"""
from __future__ import annotations

import json
import os
import re
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TRACKER_RE = re.compile(
    r"(googletagmanager|google-analytics|googleads|pagead2|adsbygoogle|doubleclick|"
    r"fundingchoices|googlesyndication|cloudflareinsights|google-analytics\.com|"
    r"analytics\.google|gtag/js|fonts\.googleapis|fonts\.gstatic)",
    re.I,
)


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass


def start_local():
    os.chdir(ROOT)
    httpd = ThreadingHTTPServer(("127.0.0.1", 8765), QuietHandler)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, "http://127.0.0.1:8765/"


def classify(url: str) -> bool:
    return bool(TRACKER_RE.search(url))


def run_case(browser, base: str, label: str, locale: str, tz: str, gpc: bool = False):
    context = browser.new_context(
        locale=locale,
        timezone_id=tz,
        extra_http_headers={"Sec-GPC": "1"} if gpc else {},
    )
    page = context.new_page()
    hits = []

    def on_req(req):
        if classify(req.url):
            hits.append(req.url)

    page.on("request", on_req)
    page.goto(base, wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(1500)

    def snap(stage):
        cookies = context.cookies()
        try:
            ls = page.evaluate("() => Object.assign({}, localStorage)")
        except Exception:
            ls = {}
        stage_hits = [u for u in hits]
        return {
            "stage": stage,
            "tracker_request_count": len(stage_hits),
            "tracker_requests": stage_hits[:50],
            "cookies": [{"name": c["name"], "domain": c["domain"]} for c in cookies],
            "localStorage_keys": sorted(ls.keys()),
            "has_consent_banner": bool(page.query_selector("#mtm-consent")),
            "has_cookie_settings": bool(page.query_selector("[data-consent-open]")),
        }

    results = [snap("1_first_load_before_interaction")]

    # Reject if banner present
    rej = page.query_selector("#mtm-consent .rej")
    if rej:
        before = len(hits)
        rej.click()
        page.wait_for_timeout(800)
        results.append(snap("2_after_reject"))
        # withdraw via cookie settings if available
        link = page.query_selector("[data-consent-open]")
        if link:
            link.click()
            page.wait_for_timeout(400)
            rej2 = page.query_selector("#mtm-consent .rej")
            if rej2:
                rej2.click()
                page.wait_for_timeout(500)
            results.append(snap("3_after_withdraw_reject"))
        # Accept path in a fresh context later
    else:
        results.append({**snap("2_after_reject"), "note": "no consent banner (expected under tracking hold on branch)"})
        results.append({**snap("3_after_withdraw_reject"), "note": "no Cookie settings control under tracking hold"})

    # Accept path: only meaningful if banner/scripts can load
    context2 = browser.new_context(
        locale=locale,
        timezone_id=tz,
        extra_http_headers={"Sec-GPC": "1"} if gpc else {},
    )
    page2 = context2.new_page()
    hits2 = []
    page2.on("request", lambda req: hits2.append(req.url) if classify(req.url) else None)
    page2.goto(base, wait_until="networkidle", timeout=60000)
    page2.wait_for_timeout(1000)
    acc = page2.query_selector("#mtm-consent .acc")
    if acc:
        acc.click()
        page2.wait_for_timeout(1500)
        cookies = context2.cookies()
        try:
            ls = page2.evaluate("() => Object.assign({}, localStorage)")
        except Exception:
            ls = {}
        results.append({
            "stage": "4_after_accept",
            "tracker_request_count": len(hits2),
            "tracker_requests": hits2[:50],
            "cookies": [{"name": c["name"], "domain": c["domain"]} for c in cookies],
            "localStorage_keys": sorted(ls.keys()),
            "note": "Accept available",
        })
    else:
        results.append({
            "stage": "4_after_accept",
            "tracker_request_count": len(hits2),
            "tracker_requests": hits2[:50],
            "cookies": [],
            "localStorage_keys": [],
            "note": "no Accept control — tracking hold: zero nonessential scripts expected",
        })

    context.close()
    context2.close()
    zero_ok = all(r.get("tracker_request_count", 0) == 0 for r in results)
    return {
        "label": label,
        "base": base,
        "locale": locale,
        "timezone": tz,
        "gpc": gpc,
        "zero_nonessential_requests": zero_ok,
        "stages": results,
    }


def main():
    httpd, local = start_local()
    out = {
        "note": "Real geo-IP cannot be simulated; EEA-like is locale/timezone only.",
        "cases": [],
    }
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for locale, tz, tag in [
            ("en-US", "America/New_York", "US"),
            ("de-DE", "Europe/Berlin", "EEA-like"),
        ]:
            for base, name in [
                (local, "local-branch"),
                ("https://meowwise.com/", "live"),
            ]:
                out["cases"].append(run_case(browser, base, f"{name}/{tag}", locale, tz, gpc=False))
                out["cases"].append(run_case(browser, base, f"{name}/{tag}+GPC", locale, tz, gpc=True))
        browser.close()
    httpd.shutdown()
    path = ROOT / "_legal_hold" / "consent-test-results.json"
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    local_ok = all(
        c["zero_nonessential_requests"]
        for c in out["cases"]
        if c["label"].startswith("local-branch")
    )
    print(json.dumps({
        "wrote": str(path),
        "local_branch_zero_nonessential": local_ok,
        "live_zero_nonessential": all(
            c["zero_nonessential_requests"] for c in out["cases"] if c["label"].startswith("live/")
        ),
        "case_count": len(out["cases"]),
    }, indent=2))
    return 0 if local_ok else 1


if __name__ == "__main__":
    sys.exit(main())
