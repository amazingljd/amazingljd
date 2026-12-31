"""Refresh public upstream contributions in the GitHub profile README."""
import html
import json
import os
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

USER = "amazingljd"
START = "<!-- CONTRIBUTIONS:START -->"
END = "<!-- CONTRIBUTIONS:END -->"


def search(qualifiers):
    """Fetch complete public search results; don't overwrite on partial data."""
    records = []
    for page in range(1, 11):
        query = urlencode({
            "q": f"author:{USER} is:public {qualifiers}",
            "sort": "created", "order": "desc", "per_page": 100, "page": page,
        })
        req = Request(f"https://api.github.com/search/issues?{query}", headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "profile-contributions-refresh",
        })
        with urlopen(req, timeout=30) as response:
            data = json.load(response)
        if data.get("incomplete_results") or data["total_count"] > 1000:
            raise RuntimeError("Incomplete or oversized GitHub search; README unchanged")
        records.extend(data["items"])
        if len(data["items"]) < 100 or len(records) >= data["total_count"]:
            if len({row["id"] for row in records}) != data["total_count"]:
                raise RuntimeError("Search results changed during pagination; retry later")
            return records
    raise RuntimeError("GitHub search pagination limit reached")


def normalize(row, merged_urls, is_pr, approved_urls=frozenset()):
    url = row["html_url"]
    match = re.fullmatch(r"https://github\.com/([^/]+/[^/]+)/(?:pull|issues)/(\d+)", url)
    if not match:
        raise ValueError(f"Unexpected GitHub URL: {url}")
    repo, number = match.groups()
    if repo.split("/")[0].lower() == USER.lower():
        return None
    state = "Merged" if is_pr and url in merged_urls else (
        "Closed" if row["state"] == "closed" else
        "Draft" if is_pr and row.get("draft") else
        "Approved" if is_pr and url in approved_urls else "Open")
    return dict(repo=repo, number=int(number), title=row["title"],
                url=url, state=state, created_at=row["created_at"])


def safe(text):
    text = html.escape(" ".join(text.split()), quote=False)
    return re.sub(r"([\\\[\]|*_`])", r"\\\1", text)


def short_title(title):
    # Strip PR category tags (e.g. [Bugfix][Kernel]) while keeping actual titles.
    return re.sub(r"^(?:\s*\[[^\]]+\])+\s*:?\s*", "", title).strip()


def link(row):
    return f"[#{row['number']}]({row['url']})"


def item(row):
    return f"{link(row)} {safe(short_title(row['title']))}"


def rows_by_repo(entries):
    groups = defaultdict(list)
    for row in entries:
        groups[row["repo"]].append(row)
    lines = ["| Project | Pull requests |", "| --- | --- |"]
    for repo, rows in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0].lower())):
        links = "<br>".join(item(row) + (" (Draft)" if row["state"] == "Draft" else "")
                             for row in sorted(rows, key=lambda r: r["created_at"], reverse=True))
        lines.append(f"| [{safe(repo)}](https://github.com/{repo}) | {links} |")
    return lines


def render(prs, issues):
    merged = [r for r in prs if r["state"] == "Merged"]
    approved = [r for r in prs if r["state"] == "Approved"]
    active = [r for r in prs if r["state"] in ("Open", "Draft")]
    closed = [r for r in prs if r["state"] == "Closed"]
    summary = (f"**{len(merged)} merged · {len(approved)} approved, pending merge · {len(active)} other open · "
               f"{len(closed)} closed without merge · {len(issues)} issues**")
    parts = [summary, "", "### Merged", ""]
    parts.extend(rows_by_repo(merged) if merged else ["No merged pull requests yet."])
    if approved:
        parts.extend(["", "### Approved · Pending Merge", "",
                      "Review approved; required CI or other merge gates may still be pending.", ""])
        parts.extend(rows_by_repo(approved))
    parts.extend(["", "### Other open pull requests", ""])
    parts.extend(rows_by_repo(active) if active else ["No open pull requests."])
    parts.extend(["", "<details>", f"<summary>Closed without merge ({len(closed)})</summary>", ""])
    parts.extend(f"- [{safe(r['repo'])}](https://github.com/{r['repo']}) · {item(r)}" for r in closed)
    parts.extend(["", "</details>", "", "<details>", f"<summary>Issues ({len(issues)})</summary>", ""])
    parts.extend(f"- [{safe(r['repo'])}](https://github.com/{r['repo']}) · {item(r)} — {r['state']}" for r in issues)
    parts.extend(["", "</details>", ""])
    return "\n".join(parts)


def main():
    raw_prs = search("is:pr")
    raw_merged = search("is:pr is:merged")
    raw_approved = search("is:pr is:open review:approved")
    raw_issues = search("is:issue")
    merged_urls = {r["html_url"] for r in raw_merged}
    if not merged_urls.issubset({r["html_url"] for r in raw_prs}):
        raise RuntimeError("Inconsistent PR search results; retry later")
    approved_urls = {r["html_url"] for r in raw_approved}
    open_urls = {r["html_url"] for r in raw_prs if r["state"] == "open"}
    if not approved_urls.issubset(open_urls) or approved_urls & merged_urls:
        raise RuntimeError("Inconsistent approved PR search results; retry later")
    prs = [r for row in raw_prs if (r := normalize(row, merged_urls, True, approved_urls))]
    issues = [r for row in raw_issues if (r := normalize(row, set(), False))]
    if not prs:
        raise RuntimeError("No upstream PRs returned; README unchanged")
    path = Path("README.md")
    before = path.read_text(encoding="utf-8")
    if before.count(START) != 1 or before.count(END) != 1:
        raise RuntimeError("Missing or duplicate contribution markers")
    prefix, rest = before.split(START)
    _, suffix = rest.split(END)
    after = prefix + START + "\n" + render(prs, issues) + END + suffix
    if after != before:
        path.write_text(after, encoding="utf-8")


if __name__ == "__main__":
    main()
