#!/usr/bin/env python3
"""Bake finished: play a sound, show a notification, send an email.

Usage: bake-done-notify.py <outcome> <cwd> [detail]
Called by bake-guard.py on promise-pass / brake / budget-spent / max-blocks.

Environment:
  BAKE_NOTIFY=0           Skip everything (the test script sets this).
  BAKE_NOTIFY_SOUND       Sound file for afplay. Default /System/Library/Sounds/Hero.aiff.
  BAKE_NOTIFY_EMAIL       Recipient address. If unset, the email step is skipped.
  BAKE_GMAIL_TOKEN_JSON   Path to a Gmail OAuth token file. Required for email.
                          Shape: {"token_uri": "...", "client_id": "...",
                                  "client_secret": "...", "refresh_token": "..."}
                          This is the format workspace-mcp writes. The file is read
                          only; the refresh token is exchanged in memory.

Each step is best-effort. A failure is written to stderr and the next step runs.
The notification step needs terminal-notifier (brew install terminal-notifier).
"""
import base64
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from email.mime.text import MIMEText

TO = os.environ.get("BAKE_NOTIFY_EMAIL", "")
BLOB = os.path.expanduser(os.environ.get("BAKE_GMAIL_TOKEN_JSON", ""))
SOUND = os.path.expanduser(os.environ.get("BAKE_NOTIFY_SOUND", "/System/Library/Sounds/Hero.aiff"))

outcome = sys.argv[1] if len(sys.argv) > 1 else "done"
cwd = sys.argv[2] if len(sys.argv) > 2 else ""
detail = sys.argv[3] if len(sys.argv) > 3 else ""
project = os.path.basename(cwd.rstrip("/")) or "bake"
labels = {
    "promise-pass": "✅ rubric passes",
    "brake": "🛑 brake",
    "budget-spent": "⏱ budget spent",
    "max-blocks": "🛑 max blocks",
}
title = "Bake done — %s" % project
body = "%s\n%s\n%s" % (labels.get(outcome, outcome), cwd, detail)


def sound():
    for i in range(3):
        if i:
            time.sleep(1)
        subprocess.run(["afplay", SOUND], timeout=30)


def notify():
    subprocess.run(
        ["terminal-notifier", "-title", title, "-message", labels.get(outcome, outcome), "-sound", "default"],
        timeout=10,
    )


def access_token():
    with open(BLOB) as f:
        b = json.load(f)
    data = urllib.parse.urlencode({
        "client_id": b["client_id"], "client_secret": b["client_secret"],
        "refresh_token": b["refresh_token"], "grant_type": "refresh_token",
    }).encode()
    with urllib.request.urlopen(urllib.request.Request(b["token_uri"], data=data), timeout=20) as r:
        return json.load(r)["access_token"]


def email():
    if not TO:
        return
    if not BLOB:
        raise RuntimeError("BAKE_GMAIL_TOKEN_JSON is not set")
    msg = MIMEText(body)
    msg["To"] = TO
    msg["From"] = TO
    msg["Subject"] = title
    raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
    req = urllib.request.Request(
        "https://gmail.googleapis.com/gmail/v1/users/me/messages/send",
        data=json.dumps({"raw": raw}).encode(),
        headers={"Authorization": "Bearer " + access_token(), "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status


if os.environ.get("BAKE_NOTIFY") == "0":
    sys.exit(0)

for step in (sound, notify, email):
    try:
        step()
    except Exception as e:
        sys.stderr.write("bake-done-notify %s failed: %s\n" % (step.__name__, e))
