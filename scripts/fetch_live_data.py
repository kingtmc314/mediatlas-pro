#!/usr/bin/env python3
"""Fetch live official Hong Kong Hospital Authority (HA) Open Data feeds
(A&E Waiting Time v2 + SOPC 8-Specialty Waiting Times) into data/live-data.json."""
import json
import os
import urllib.request
from datetime import datetime, timezone

AED_URL = "https://www.ha.org.hk/opendata/aed/aedwtdata2-en.json"
SOPC_URL = "https://www.ha.org.hk/opendata/sop/sop-waiting-time-en.json"

HOSP_CODE_MAP = {
    "Alice Ho Miu Ling Nethersole Hospital": "AHNH",
    "Caritas Medical Centre": "CMC",
    "Kwong Wah Hospital": "KWH",
    "North District Hospital": "NDH",
    "North Lantau Hospital": "NLTH",
    "Pamela Youde Nethersole Eastern Hospital": "PYNEH",
    "Pok Oi Hospital": "POH",
    "Prince of Wales Hospital": "PWH",
    "Princess Margaret Hospital": "PMH",
    "Queen Elizabeth Hospital": "QEH",
    "Queen Mary Hospital": "QMH",
    "Ruttonjee Hospital": "RTSKH",
    "St John Hospital": "SJH",
    "Tin Shui Wai Hospital": "TSWH",
    "Tseung Kwan O Hospital": "TKOH",
    "Tuen Mun Hospital": "TMH",
    "United Christian Hospital": "UCH",
    "Yan Chai Hospital": "YCH",
}

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "MediAtlasPro/8.1"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

def main():
    aed_raw = fetch_json(AED_URL)
    sopc_raw = fetch_json(SOPC_URL)

    aed_by_code = {}
    for row in aed_raw.get("waitTime", []):
        code = HOSP_CODE_MAP.get(row.get("hospName", "").strip())
        if code:
            aed_by_code[code] = {
                "hospName": row.get("hospName"),
                "t1wt": row.get("t1wt"),
                "t2wt": row.get("t2wt"),
                "t3p50": row.get("t3p50"),
                "t3p95": row.get("t3p95"),
                "t45p50": row.get("t45p50"),
                "t45p95": row.get("t45p95"),
            }

    out = {
        "fetchedAtUtc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "aedUpdateTime": aed_raw.get("updateTime", ""),
        "aed": aed_by_code,
        "sopcPeriod": {
            "from": sopc_raw[0].get("date_id_from") if sopc_raw else None,
            "to": sopc_raw[0].get("date_id_to") if sopc_raw else None,
        },
        "sopcRawCount": len(sopc_raw),
        "sopcRows": sopc_raw,
        "sources": {
            "haAed": AED_URL,
            "haSopc": SOPC_URL,
        },
    }

    os.makedirs("data", exist_ok=True)
    with open("data/live-data.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Saved data/live-data.json (AED: {len(aed_by_code)} hospitals @ {out['aedUpdateTime']}, SOPC: {len(sopc_raw)} rows)")

if __name__ == "__main__":
    main()
