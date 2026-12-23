#!/usr/bin/env python3
"""Fetch a snapshot for the profile renderer. Run render-profile-stats.py afterwards."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

from profile_theme import ASSETS

LOGIN = "CVSCharan"
API = "https://api.github.com"


def api_json(path, token):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "CVSCharan-profile-language-chart",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(5):
        try:
            request = urllib.request.Request(API + path, headers=headers)
            with urllib.request.urlopen(request, timeout=35) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return {}
            if error.code in (403, 429, 502, 503) and attempt < 4:
                time.sleep(2 ** attempt)
                continue
            raise
    raise RuntimeError(f"GitHub API retries exhausted for {path}")


def get_repositories(token):
    repositories, page = [], 1
    while True:
        batch = api_json(
            f"/users/{LOGIN}/repos?type=owner&sort=created&direction=desc&per_page=100&page={page}",
            token,
        )
        if not batch:
            break
        repositories.extend(
            repo for repo in batch
            if not repo.get("fork")
            and not repo.get("private", False)
            and repo.get("visibility", "public") == "public"
        )
        if len(batch) < 100:
            break
        page += 1
    return repositories


def get_languages(repository, token):
    full_name = urllib.parse.quote(repository["full_name"], safe="/")
    return repository["full_name"], api_json(f"/repos/{full_name}/languages", token)


def main():
    token = os.environ.get("GITHUB_TOKEN")
    repositories = get_repositories(token)
    if not repositories:
        raise SystemExit("No public non-fork repositories returned.")

    language_maps = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(get_languages, repo, token) for repo in repositories]
        for future in as_completed(futures):
            name, languages = future.result()
            language_maps[name] = languages or {}

    totals = Counter()
    for repo in repositories:
        totals.update(language_maps.get(repo["full_name"], {}))

    total_bytes = sum(totals.values())
    if not total_bytes:
        raise SystemExit("GitHub returned no language byte data.")

    ranked = totals.most_common(8)
    remainder = total_bytes - sum(value for _, value in ranked)
    if remainder:
        ranked.append(("Other", remainder))

    data = {
        "repositories": sum(bool(values) for values in language_maps.values()),
        "languages": len(totals),
        "mib": round(total_bytes / (1024 * 1024), 1),
        "shares": {name: round(value * 100 / total_bytes, 1) for name, value in ranked},
    }
    (ASSETS / "languages.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
