#!/usr/bin/env python3
"""Fetch a snapshot for the profile renderer. Run render-profile-stats.py afterwards."""
from datetime import date, datetime, timedelta, timezone
import json
import os
import urllib.request

from profile_theme import ASSETS

LOGIN = "CVSCharan"
API = "https://api.github.com/graphql"


def fetch_calendar(start: date, end: date):
    token = os.environ.get("METRICS_TOKEN")
    if not token:
        raise SystemExit("METRICS_TOKEN is required; add the existing repository secret.")
    query = """
    query($login: String!, $from: DateTime!, $to: DateTime!) {
      user(login: $login) {
        followers { totalCount }
        contributionsCollection(from: $from, to: $to) {
          totalIssueContributions
          totalPullRequestReviewContributions
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
      }
    }
    """
    payload = {
        "query": query,
        "variables": {
            "login": LOGIN,
            "from": datetime.combine(start, datetime.min.time(), timezone.utc).isoformat(),
            "to": datetime.combine(end, datetime.max.time(), timezone.utc).isoformat(),
        },
    }
    request = urllib.request.Request(
        API,
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "CVSCharan-profile-calendar",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise SystemExit(f"GitHub GraphQL error: {result['errors']}")
    user = result.get("data", {}).get("user")
    if not user:
        raise SystemExit("GitHub did not return the requested user.")
    return user


def main():
    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=364)
    user = fetch_calendar(start, today)
    collection = user["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    days = {
        item["date"]: int(item["contributionCount"])
        for week in calendar["weeks"]
        for item in week["contributionDays"]
        if start <= date.fromisoformat(item["date"]) <= today
    }
    if len(days) != 365 or sum(days.values()) != calendar["totalContributions"]:
        raise SystemExit("Incomplete calendar or mismatched contribution total.")
    snapshot = {
        "followers": user["followers"]["totalCount"],
        "issues": collection["totalIssueContributions"],
        "reviews": collection["totalPullRequestReviewContributions"],
        "days": dict(sorted(days.items())),
    }
    (ASSETS / "calendar.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
