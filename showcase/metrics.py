"""Refresh the public data behind the profile. Requires Python 3.11+."""
from __future__ import annotations

from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from itertools import groupby
import json
import os
import re
from time import sleep
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LOGIN = "Krrishkumar125"
QUERY = f"author:{LOGIN} is:pr is:merged is:public -user:{LOGIN}"
PACKAGES = {
    "claim-once": "Deduplicate Redis jobs",
    "llm-pacer": "Limit LLM requests across workers",
    "secret-blast-radius": "Audit npm install exposure",
    "webhook-crash-lab": "Replay failed webhook deliveries",
    "webhook-crash-lab-mcp": "Test webhooks from an AI agent",
    "eslint-plugin-webhook-safety": "Lint Stripe webhook handlers",
    "create-bullmq-app": "Scaffold a TypeScript job queue",
    "eslint-plugin-bullmq": "Catch BullMQ worker mistakes",
    "zod-india": "Validate Indian IDs and payments",
}


def fetch(url: str) -> str:
    headers = {"User-Agent": "Krrishkumar125-Profile/1.0"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers=headers), timeout=25) as response:
                return response.read().decode()
        except OSError:
            if attempt == 2:
                raise
            sleep(2 ** (attempt + 1))


class Calendar(HTMLParser):
    """Match cell dates with accessible counts. Rows are weekdays, not weeks."""
    def __init__(self):
        super().__init__()
        self.dates = {}
        self.counts = {}
        self.key = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "data-date" in a:
            self.dates[a["id"]] = date.fromisoformat(a["data-date"])
        if tag == "tool-tip":
            self.key = a.get("for")

    def handle_data(self, data):
        if self.key:
            match = re.match(r"\s*(No|[\d,]+) contributions?\b", data, re.I)
            if match:
                value = match.group(1).replace(",", "")
                self.counts[self.key] = 0 if value.lower() == "no" else int(value)

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.key = None


def calendar_data(html):
    graph = Calendar()
    graph.feed(html)
    counts = {day: graph.counts[key] for key, day in graph.dates.items()}
    if len(counts) < 365:
        raise ValueError("Calendar is incomplete, keeping the last working snapshot")
    # The public, signed-out view ends on GitHub's latest visible date.
    end = max(counts)
    start = end - timedelta(days=364)
    daily = [counts[start + timedelta(days=i)] for i in range(365)]
    return {"start": start.isoformat(), "days": daily}


def streak(days):
    return max((sum(1 for _ in group) for active, group in groupby(days, bool) if active), default=0)


def pull_data():
    pulled = {}
    page = 1
    while True:
        query = urlencode(dict(q=QUERY, per_page=100, page=page, sort="created", order="desc"))
        result = json.loads(fetch("https://api.github.com/search/issues?" + query))
        if result.get("incomplete_results"):
            raise ValueError("GitHub search incomplete")
        for item in result["items"]:
            url = item["html_url"]
            match = re.fullmatch(r"https://github.com/([\w.-]+/[\w.-]+)/pull/([0-9]+)", url)
            if (not match or not item.get("pull_request", {}).get("merged_at")
                    or item["user"]["login"].lower() != LOGIN.lower()
                    or match.group(1).split("/")[0].lower() == LOGIN.lower()):
                raise ValueError("Unexpected pull request result")
            pulled[url] = match.group(1)
        if len(pulled) == result["total_count"]:
            break
        if len(result["items"]) < 100 or page == 10:
            raise ValueError("Missing PRs in GitHub search")
        page += 1
    return {"merged": len(pulled), "repos": len(set(pulled.values()))}


def downloads(result):
    for name in PACKAGES:
        entry = result[name]
        if entry["package"] != name or type(entry["downloads"]) is not int or entry["downloads"] < 0:
            raise ValueError("Invalid download count")
    intervals = {(result[p]["start"], result[p]["end"]) for p in PACKAGES}
    if len(intervals) != 1:
        raise ValueError("Mixed npm reporting periods")
    start, end = intervals.pop()
    if (date.fromisoformat(end) - date.fromisoformat(start)).days != 29:
        raise ValueError("Unexpected npm period")
    return {"start": start, "end": end, "packages": {p: result[p]["downloads"] for p in PACKAGES}}


def verify_history(npm, data):
    name = data["package"]
    days = data["downloads"]
    start = date.fromisoformat(npm["start"])
    counts = [item["downloads"] for item in days]
    if (len(counts) != 30 or sum(counts) != npm["packages"][name] or
            any(type(v) is not int or v < 0 for v in counts) or
            any(item["day"] != (start + timedelta(days=i)).isoformat() for i, item in enumerate(days))):
        raise ValueError("Invalid or inconsistent daily counts for " + name)
    return counts


def add_history(npm):
    period = npm["start"] + ":" + npm["end"]
    def read(name):
        endpoint = "https://api.npmjs.org/downloads/range/" + period + "/" + name
        data = json.loads(fetch(endpoint))
        if data["package"] != name:
            raise ValueError("Unexpected package name")
        return verify_history(npm, data)
    with ThreadPoolExecutor(max_workers=3) as pool:
        npm["daily"] = dict(zip(PACKAGES, pool.map(read, PACKAGES)))


def collect():
    github = calendar_data(fetch(f"https://github.com/users/{LOGIN}/contributions"))
    merged = pull_data()
    npm = downloads(json.loads(fetch("https://api.npmjs.org/downloads/point/last-month/" + ",".join(PACKAGES))))
    if sum(github["days"]) == 0 or merged["merged"] == 0 or not sum(npm["packages"].values()):
        raise ValueError("Unexpected empty data. Previous profile preserved.")
    add_history(npm)
    return {"github": github, "pulls": merged, "npm": npm}
