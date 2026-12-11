#!/usr/bin/env python3
"""Fetch live official Hong Kong Hospital Authority (HA) Open Data feeds
(A&E Waiting Time v2 + SOPC 8-Specialty Waiting Times + AHOP Attendances)
into data/live-data.json."""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

AED_URL = "https://www.ha.org.hk/opendata/aed/aedwtdata2-en.json"
SOPC_URL = "https://www.ha.org.hk/opendata/sop/sop-waiting-time-en.json"
AHOP_ATTND_URL = "https://www.ha.org.hk/opendata/ahop-attnd-en.json"
ELECTIVE_URLS = {
    "cataract": "https://www.ha.org.hk/opendata/electivesurgery/elective-cataract-surgery-en.json",
    "tjr": "https://www.ha.org.hk/opendata/electivesurgery/elective-total-joint-replacement-surgery-en.json",
}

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

AHOP_CLINIC_MAP = {
    "Pamela Youde Nethersole Eastern Hospital": "PYNEH",
    "Ruttonjee & Tang Shiu Kin Hospitals": "RTSKH",
    "Tang Shiu Kin Hospital Community Ambulatory Care Centre": "RTSKH",
    "St. John Hospital": "SJH",
    "Queen Mary Hospital": "QMH",
    "Tung Wah Hospital": "TWH",
    "Queen Elizabeth Hospital": "QEH",
    "Kwong Wah Hospital": "KWH",
    "Hong Kong Children's Hospital": "HKCH",
    "United Christian Hospital": "UCH",
    "Tseung Kwan O Hospital": "TKOH",
    "Princess Margaret Hospital": "PMH",
    "Caritas Medical Centre": "CMC",
    "Yan Chai Hospital": "YCH",
    "North Lantau Hospital": "NLTH",
    "Prince of Wales Hospital": "PWH",
    "Alice Ho Miu Ling Nethersole Hospital": "AHNH",
    "North District Hospital": "NDH",
    "Tuen Mun Hospital": "TMH",
    "Pok Oi Hospital": "POH",
    "Tin Shui Wai Hospital": "TSWH",
}

CLUSTER_CODE_MAP = {
    "Hong Kong East Cluster": "HKEC",
    "Hong Kong West Cluster": "HKWC",
    "Kowloon Central Cluster": "KCC",
    "Kowloon East Cluster": "KEC",
    "Kowloon West Cluster": "KWC",
    "New Territories East Cluster": "NTEC",
    "New Territories West Cluster": "NTWC",
}

DEPT_KEY_MAP = {
    "Physiotherapy": "PT",
    "Occupational Therapy": "OT",
    "Dietetics": "Diet",
    "Speech Therapy": "ST",
    "Podiatry": "Pod",
    "Clinical Psychology": "CP",
    "Prosthetics & Orthotics": "PO",
    "Audiology": "Aud",
    "Overall": "total",
}

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "MediAtlasPro/8.5"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

def build_ahop_summary(ahop_raw):
    if not isinstance(ahop_raw, list) or not ahop_raw:
        return None
    years = sorted({str(x.get("Financial Year", "")).strip() for x in ahop_raw if x.get("Financial Year")})
    if not years:
        return None
    latest_fy = years[-1]
    latest_rows = [x for x in ahop_raw if str(x.get("Financial Year", "")).strip() == latest_fy]

    all_depts = list(DEPT_KEY_MAP.values())
    overall = {k: 0 for k in all_depts}
    clusters = {code: {"PT": 0, "OT": 0, "Diet": 0, "total": 0} for code in CLUSTER_CODE_MAP.values()}
    hospitals = {code: {k: 0 for k in all_depts} for code in sorted(set(AHOP_CLINIC_MAP.values()))}

    for row in latest_rows:
        dept = DEPT_KEY_MAP.get(str(row.get("AH Department", "")).strip())
        if not dept:
            continue
        val = row.get("AH Outpatient Attendances")
        if not isinstance(val, (int, float)):
            continue
        cnt = int(val)
        cluster_name = str(row.get("Cluster", "")).strip()
        clinic_name = str(row.get("Clinic", "")).strip()

        if cluster_name == "Overall" and clinic_name == "Overall":
            overall[dept] = cnt
        elif cluster_name in CLUSTER_CODE_MAP and (clinic_name == "Overall" or clinic_name.startswith("Overall (")):
            cl_code = CLUSTER_CODE_MAP[cluster_name]
            if dept in clusters[cl_code]:
                clusters[cl_code][dept] = cnt
        elif clinic_name in AHOP_CLINIC_MAP:
            h_code = AHOP_CLINIC_MAP[clinic_name]
            hospitals[h_code][dept] += cnt

    return {
        "financialYear": latest_fy,
        "overall": overall,
        "clusters": clusters,
        "hospitals": hospitals,
    }

def main():
    aed_raw = fetch_json(AED_URL)
    sopc_raw = fetch_json(SOPC_URL)

    ahop_summary = None
    try:
        ahop_raw = fetch_json(AHOP_ATTND_URL)
        ahop_summary = build_ahop_summary(ahop_raw)
    except Exception as exc:
        print(f"Warning: failed to fetch AHOP data from {AHOP_ATTND_URL}: {exc}", file=sys.stderr)

    elective = {}
    for key, url in ELECTIVE_URLS.items():
        try:
            elective[key] = fetch_json(url)
        except Exception as exc:
            print(f"Warning: failed to fetch elective surgery {key}: {exc}", file=sys.stderr)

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
            "haAhopAttendances": AHOP_ATTND_URL,
        },
    }
    if elective:
        out["electiveSurgery"] = elective
    if ahop_summary is not None:
        out["ahop"] = ahop_summary
    elif os.path.exists("data/live-data.json"):
        try:
            with open("data/live-data.json", "r", encoding="utf-8") as prev_f:
                prev_data = json.load(prev_f)
                if "ahop" in prev_data:
                    out["ahop"] = prev_data["ahop"]
        except Exception:
            pass

    os.makedirs("data", exist_ok=True)
    with open("data/live-data.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    ahop_msg = (
        f", AHOP: FY {out['ahop']['financialYear']} ({len(out['ahop']['hospitals'])} hospitals)"
        if "ahop" in out else ""
    )
    print(f"Saved data/live-data.json (AED: {len(aed_by_code)} hospitals @ {out['aedUpdateTime']}, SOPC: {len(sopc_raw)} rows{ahop_msg})")

if __name__ == "__main__":
    main()

