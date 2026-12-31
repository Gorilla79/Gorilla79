"""Refresh the "Recently updated" list in README.md from the GitHub API."""
import json
import os
import re
import urllib.request

USER = "Gorilla79"
COUNT = 5
# Repositories that would add noise to the list.
SKIP = re.compile(r"^(-|test.*|.*_test|.*-test|picture|gorilla79)$", re.IGNORECASE)

request = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed",
    headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
    },
)
with urllib.request.urlopen(request, timeout=30) as response:
    repos = json.load(response)

picked = [r for r in repos if not r["fork"] and not r["private"] and not SKIP.match(r["name"])][:COUNT]
if not picked:
    raise SystemExit("No repositories returned, README left unchanged.")

rows = ["| Repository | Language | Last push |", "|:--|:--|:--|"]
for repo in picked:
    rows.append(f"| [{repo['name']}]({repo['html_url']}) | {repo['language'] or '-'} | {repo['pushed_at'][:10]} |")

with open("README.md", encoding="utf-8") as file:
    readme = file.read()
start, end = "<!-- recent:start -->", "<!-- recent:end -->"
head, rest = readme.split(start, 1)
tail = rest.split(end, 1)[1]
with open("README.md", "w", encoding="utf-8") as file:
    file.write(f"{head}{start}\n" + "\n".join(rows) + f"\n{end}{tail}")
