"""Read recent GitHub evidence for Codex reviews without posting a request."""

import argparse
import json
import re
import subprocess
import sys

QUERY = """
query($owner:String!, $name:String!, $number:Int!) {
  repository(owner:$owner, name:$name) {
    pullRequest(number:$number) {
      state isDraft url headRefOid
      comments(last:50) {
        pageInfo { hasPreviousPage }
        nodes { author { login __typename } body url }
      }
      reviews(last:30) {
        pageInfo { hasPreviousPage }
        nodes { author { login __typename } state url commit { oid } }
      }
    }
  }
}
"""
BOT = {"login": "chatgpt-codex-connector", "__typename": "Bot"}


def metadata(body):
    """This observed comment marker is optional and can change."""
    match = re.search(r"<!-- codex-review-state:v1 (.*?) -->", body)
    if match:
        try:
            value = json.loads(match[1])["code_review"]
        except (ValueError, KeyError, TypeError):
            return {}
        if isinstance(value, dict):
            return value
    return {}


def evidence(pr):
    head = pr["headRefOid"]
    yield f"{pr['url']} {pr['state']} draft={pr['isDraft']} head={head}"
    for source in ("comments", "reviews"):
        connection = pr[source]
        if connection["pageInfo"]["hasPreviousPage"]:
            yield f"Incomplete {source} history. Check the timeline."
        for node in connection["nodes"]:
            url = node["url"]
            body = node.get("body") or ""
            if node["author"] != BOT:
                if re.match(r"@codex\s+review\b", body.strip(), re.IGNORECASE):
                    yield f"Request observed, commit unverified {url}"
                continue
            if source == "reviews":
                sha = (node["commit"] or {}).get("oid")
                detail = f"formal review {node['state']}"
            else:
                if body.startswith("<!-- codex-review-receipt:v1 -->"):
                    match = re.search(
                        r"\*\*Reviewed commit:\*\* `([0-9a-f]{10,40})`", body
                    )
                    if match:
                        yield f"Receipt for {match[1]} (verify full SHA) {url}"
                        continue
                data = metadata(body)
                sha = data.get("commit_sha")
                status = data.get("status")
                if status not in ("queued", "running", "completed", "failed"):
                    status = "unknown"
                findings = data.get("has_any_findings")
                if not isinstance(findings, bool) or status != "completed":
                    findings = "unknown"
                detail = f"comment {status} findings={findings}"
            if not isinstance(sha, str) or not re.fullmatch("[0-9a-f]{40}", sha):
                yield f"Unverified commit {detail} {url}"
            else:
                scope = "Current" if sha == head else "Other"
                yield f"{scope} commit {sha} {detail} {url}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository")
    parser.add_argument("number", type=int)
    args = parser.parse_args()
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repository) or args.number < 1:
        parser.error("Expected OWNER/REPO and a positive PR number")
    owner, name = args.repository.split("/")
    command = [
        "gh",
        "api",
        "--hostname",
        "github.com",
        "graphql",
        "-f",
        "query=" + QUERY,
        "-f",
        "owner=" + owner,
        "-f",
        "name=" + name,
        "-F",
        f"number={args.number}",
    ]
    try:
        result = subprocess.run(command, check=True, capture_output=True, timeout=30)
        payload = json.loads(result.stdout)
        if payload.get("errors"):
            raise ValueError
        pr = payload["data"]["repository"]["pullRequest"]
        lines = list(evidence(pr))
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        sys.exit(
            "Could not verify review history. Check gh authentication, repository and PR."
        )
    print("\n".join(lines))
    if len(lines) == 1:
        print("No recognized evidence in this window. Check the timeline.")


if __name__ == "__main__":
    main()
