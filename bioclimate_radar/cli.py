"""BioClimate Radar: reproducible Python client & synthesis utilities."""
from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from typing import Any, Dict, List

DEFAULT_API_BASE = "https://an-priya-bioclimate-api.moonlightlabs.workers.dev"

TOPICS = (
    "carbon_fixation",
    "plastic_biodegradation",
    "nitrogen_fixation",
    "methanotrophs",
    "biomineralization",
)


def fetch_radar(
    topic: str,
    limit: int = 5,
    fmt: str = "json",
    api_base: str = DEFAULT_API_BASE,
    timeout: int = 20,
) -> Any:
    if topic not in TOPICS:
        raise ValueError(f"Unknown topic '{topic}'. Choose from: {', '.join(TOPICS)}")
    params = urllib.parse.urlencode({"topic": topic, "limit": limit, "format": fmt})
    url = f"{api_base.rstrip('/')}/api/radar?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "bioclimate-radar-cli/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    return json.loads(raw) if fmt == "json" else raw


def summarize_records(records: List[Dict[str, Any]]) -> str:
    lines: List[str] = []
    for idx, rec in enumerate(records, 1):
        title = rec.get("title", "Untitled").strip()
        year = rec.get("year") or "n.d."
        source = rec.get("source", "unknown")
        cites = rec.get("citations")
        cite_str = f" | citations: {cites}" if cites is not None else ""
        url = rec.get("url") or rec.get("doi") or ""
        lines.append(f"{idx}. [{source}] ({year}{cite_str}) {title}")
        if url:
            lines.append(f"   {url}")
    return "\n".join(lines)


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="BioClimate Radar CLI")
    parser.add_argument("--topic", choices=TOPICS, default="carbon_fixation")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--format", choices=("json", "bibtex", "text"), default="text")
    parser.add_argument("--api-base", default=DEFAULT_API_BASE)
    args = parser.parse_args(argv)

    api_fmt = "bibtex" if args.format == "bibtex" else "json"
    data = fetch_radar(args.topic, limit=args.limit, fmt=api_fmt, api_base=args.api_base)
    if args.format == "bibtex":
        print(data)
    elif args.format == "json":
        print(json.dumps(data, indent=2))
    else:
        records = data.get("results", []) if isinstance(data, dict) else []
        print(f"BioClimate Radar — {args.topic} ({len(records)} records)\n")
        print(summarize_records(records))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
