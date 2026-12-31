"""Shared helpers for the renewable-opposition seed builders."""
from __future__ import annotations

import csv
import gzip
import hashlib
import math
import re
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
SEED_DIR = ROOT / "data" / "seed"
REVIEW_DIR = ROOT / "data" / "review"
PROCESSED_DIR = ROOT / "data" / "processed"

STATE_ABBREV = {
    "alabama": "AL", "alaska": "AK", "arizona": "AZ", "arkansas": "AR",
    "california": "CA", "colorado": "CO", "connecticut": "CT", "delaware": "DE",
    "district of columbia": "DC", "florida": "FL", "georgia": "GA", "hawaii": "HI",
    "idaho": "ID", "illinois": "IL", "indiana": "IN", "iowa": "IA", "kansas": "KS",
    "kentucky": "KY", "louisiana": "LA", "maine": "ME", "maryland": "MD",
    "massachusetts": "MA", "michigan": "MI", "minnesota": "MN", "mississippi": "MS",
    "missouri": "MO", "montana": "MT", "nebraska": "NE", "nevada": "NV",
    "new hampshire": "NH", "new jersey": "NJ", "new mexico": "NM", "new york": "NY",
    "north carolina": "NC", "north dakota": "ND", "ohio": "OH", "oklahoma": "OK",
    "oregon": "OR", "pennsylvania": "PA", "rhode island": "RI",
    "south carolina": "SC", "south dakota": "SD", "tennessee": "TN", "texas": "TX",
    "utah": "UT", "vermont": "VT", "virginia": "VA", "washington": "WA",
    "west virginia": "WV", "wisconsin": "WI", "wyoming": "WY", "puerto rico": "PR",
}
STATE_CODES = set(STATE_ABBREV.values())
STATE_NAMES = {code: name.title() for name, code in STATE_ABBREV.items()}

# Technology vocabulary shared by every entity. Source-specific spellings are
# mapped onto it with TECH_ALIASES.
TECH_ORDER = ["solar", "wind", "battery_storage", "transmission", "hydro", "geothermal"]
TECH_ALIASES = {"storage": "battery_storage", "battery": "battery_storage", "offshore_wind": "wind"}


def state_code(value: str) -> str:
    """Return the two-letter code for a state name or code; raise on unknown input."""
    v = (value or "").strip()
    if v.upper() in STATE_CODES:
        return v.upper()
    code = STATE_ABBREV.get(v.lower())
    if not code:
        raise ValueError(f"Unknown state: {value!r}")
    return code


def technology_tokens(raw: str) -> list[str]:
    """Split a comma/semicolon list of technologies into ordered vocabulary tokens."""
    tokens = {
        TECH_ALIASES.get(t.strip().lower(), t.strip().lower())
        for t in re.split(r"[,;]", raw or "")
        if t.strip()
    }
    unknown = tokens - set(TECH_ORDER)
    if unknown:
        raise ValueError(f"Unmapped technology token(s): {sorted(unknown)}")
    return [t for t in TECH_ORDER if t in tokens]


def normalize_url(url: str) -> str:
    """Canonical form used for source identity: lowercase scheme/host, no fragment,
    no trailing slash on the path. Query strings are kept (they often identify
    the document)."""
    parts = urlsplit((url or "").strip())
    path = parts.path.rstrip("/") or "/"
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), path, parts.query, ""))


def source_id_for(url: str) -> str:
    """Stable 12-hex-char id derived from the normalized URL."""
    return "src_" + hashlib.sha256(normalize_url(url).encode("utf-8")).hexdigest()[:12]


# Query parameters that track a click, not the document. normalize_url keeps
# the query (it often identifies the document, and source ids hash it), so
# harvested links are cleaned with strip_tracking before they are queued or
# compared, and the published source ids never change.
TRACKING_PARAMS = re.compile(r"^(utm_\w+|fbclid|gclid|dclid|msclkid|mc_cid|mc_eid|cmpid|ocid|"
                             r"taid|smid|outputtype|__twitter_impression)$", re.I)


def strip_tracking(url: str) -> str:
    """The URL without click-tracking query parameters and its fragment."""
    parts = urlsplit((url or "").strip())
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not TRACKING_PARAMS.match(k)]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), ""))


def source_refused(exc: Exception) -> bool:
    """Whether a download failed because the source did not serve it now: no
    connection, a refusal (401, 403, 429) or a server error. A missing page or
    a changed file is not that: it needs a fix here."""
    import requests
    if isinstance(exc, requests.HTTPError) and exc.response is not None:
        return exc.response.status_code in (401, 403, 429) or exc.response.status_code >= 500
    return isinstance(exc, (requests.ConnectionError, requests.Timeout,
                            requests.exceptions.ChunkedEncodingError))


def download_failed(script: str, exc: Exception, outputs: list[Path]) -> int:
    """The exit code after a failed download, which never writes anything. When
    the source refused and the last good copy is here, the run goes on with
    that copy and says so; anything else stops it."""
    if source_refused(exc) and all(p.exists() for p in outputs):
        print(f"::warning::{script}: kept the last good copy, because the source refused the download: {exc}")
        return 0
    print(f"Download failed, nothing written: {exc}", file=sys.stderr)
    return 1


def closed_source(script: str, site: str, output: Path) -> int:
    """The exit code for a source whose robots.txt closes the file to automated
    readers: nothing is fetched, and the committed copy stays."""
    print(f"{script}: not fetched. {site} closes this file to automated readers in its robots.txt; "
          f"to update {output.name}, download the file in a browser and pass it with --file")
    return 0 if output.exists() else 1


def read_raw(path: Path) -> bytes:
    """The bytes of a stored raw file. fetch.py may store a large text response
    gzipped (<sha256><ext>.gz, the hash taken before compression); this reads
    either form."""
    data = Path(path).read_bytes()
    return gzip.decompress(data) if str(path).endswith(".gz") else data


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict], preferred_fields: list[str] | None = None) -> list[str]:
    """Write rows with preferred_fields first, then any extra keys in first-seen
    order, so rows from different builders can share one file. Returns the header."""
    fields = list(dict.fromkeys(preferred_fields or []))  # a repeated name once
    for row in rows:
        for k in row:
            if k not in fields:
                fields.append(k)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: ("" if row.get(k) is None else row.get(k)) for k in fields})
    return fields


Z95 = 1.959964


def wilson(k: int, n: int, z: float = Z95) -> tuple[float | None, float | None]:
    """Wilson score interval for k of n, rounded to 4 places; (None, None) when n is 0."""
    if n == 0:
        return None, None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)


_JURISDICTION_NOISE = re.compile(
    r"\b(county|parish|borough|township|twp|town|city|village|charter|municipality|"
    r"of|the|board|commissioners|supervisors)\b",
    re.I,
)


def jurisdiction_kind(jurisdiction_type: str) -> str:
    """Collapse source jurisdiction types to state | county | municipal."""
    t = (jurisdiction_type or "").strip().lower()
    if t == "state":
        return "state"
    if t in ("county", "parish", "borough", "multi-county"):
        return "county"
    return "municipal"


def jurisdiction_key(state: str, kind: str, name: str) -> str:
    """Loose match key for a jurisdiction: 'Town of Morris' == 'Morris' within
    the same state and kind, so Morris County never matches the Town of Morris."""
    cleaned = _JURISDICTION_NOISE.sub(" ", (name or "").lower())
    cleaned = re.sub(r"\(.*?\)", " ", cleaned)
    cleaned = re.sub(r"[^a-z0-9]+", " ", cleaned).strip()
    return f"{state_code(state)}::{kind}::{cleaned}"
