# MediAtlas Pro 8.5 · Clinical, Geospatial & Allied Health Edition

An interactive bilingual (**繁體中文 / English**) clinical anatomy, pharmacology, epidemiology, public hospital analytics, and critical-illness reference web application.

> **Clinical-Use Notice**: Educational and clinical reference only. Not a medical device and not a substitute for professional medical judgement, official product labelling, or individual insurance policy terms.

---

## Key Modules

1. **3D Multi-Plane Real Anatomy & Primary Care Pharmacology (`1. 3D解剖與全科配藥`)**
   - **Real Medical-Textbook Plates (`assets/*.webp`)**: Multi-plane 3D studio using transparent high-resolution anatomical plates for Anterior/Posterior Muscles, Internal Visceral Organs, and Skeleton, with drag-to-orbit, 0–100% muscle cutaway opacity slider, 3D exploded planes, orientation markers (`S/I`, patient `R/L`), and optional **Anatomical Disease Burden Overlay**.
   - **9-System Regional Close-Ups**: Realistic plates for Spine, Muscles, Brain, Heart, Thorax/Abdomen, Urinary/Pelvis, ENT/Ear, Hand/Wrist, and Foot/Ankle with pixel-calibrated `01–05` numbered anatomical callouts.
   - **Per-Organ Clinical Panel**: ICD-10 (WHO) codes, recommended work-up, referral & red-flag triggers, linked **HKFI 2026 Critical Illnesses**, 30 symptoms, and 35 OTC / Rx / Oncology drug monographs (MOA, dosing, renal CrCl cutoffs, pregnancy, hepatic impairment, monitoring) plus a live **Drug-Drug Interaction (DDI) Checker**.

2. **Oncology & Cancer Mortality (`2. 腫瘤與癌症死亡率`)**
   - **Anatomical Cancer Burden Heatmap**: Visualizes organ-by-organ cancer mortality/incidence proportions directly on the real human organs plate (HK & Global toggle, clickable to open cancer monographs).
   - **Interactive Real Map Dashboard**: Leaflet + Esri World Street Map covering 9 WHO/GLOBOCAN global regions and 7 Hong Kong catchment zones.
   - **Sortable Cancer Table & 2015–2024 Multi-Year Trends**: Filterable by region, organ system, sex, and age group.

3. **Global & Hong Kong Leading Causes of Death (`3. 全球及香港死因`)**
   - **Anatomical All-Cause Disease Burden Map**: Maps respiratory, cardiovascular, cerebrovascular, digestive/hepatobiliary, and renal disease mortality shares directly onto the real human anatomy plate (HK vs Global).
   - **Real Geospatial Map Dashboard**, HK vs Global side-by-side comparison, and **2015–2024 Multi-Year Mortality Trends**.

4. **Hong Kong Hospital Authority (HA) Analytics (`4. 醫院床位與輪候`)**
   - **Real Hong Kong 20-Hospital Leaflet Map Dashboard**: Plots 20 public hospitals across 7 HA clusters at real GPS coordinates, color-coded by Medical Inpatient Occupancy, Winter Surge Peak, or SOPC Stable Wait.
   - **Region → Cluster → Hospital Drill-Down**: Official HA Open Data (`01 Oct 2025 – 30 Sep 2026`) across all **8 specialties** (Medicine, Surgery, ENT, Eye, Orthopaedics, Gynaecology, Paediatrics, Psychiatry), expanding into 20 hospitals with bed counts, occupancy, and A&E status.
   - **2019–2026 Multi-Year Trends**: Medicine SOPC median wait (weeks) and inpatient occupancy (C&SD Table 930-92087) plus international healthcare benchmarks.

5. **Triage & Validated Clinical Calculators (`5. 急症與臨床計算器`)**
   - Red-flag triage protocols + interactive calculators: **BMI (WHO Asian) & Mosteller BSA**, **Cockcroft-Gault CrCl** (with automated renal drug-adjustment flags), **CKD-EPI 2021 eGFR** (KDIGO G1–G5), **qSOFA**, **CURB-65**, **CHA₂DS₂-VASc**, **HAS-BLED**, **Wells (PE)**, and **Child-Pugh**.

6. **Insurance Critical Illness Classification (`6. 保險危疾分類`)**
   - Aligned with **HKFI Standardized Critical Illness Definitions (effective 1 Sep 2026 — 16 Major + 5 Minor/Early-Stage conditions)**.
   - Visual **Claims Composition Donut Chart**, **Major vs Early-Stage Payout Comparison**, **Interactive Anatomical CI Body Map**, **2018–2025 Claims Share Trend**, and bidirectional deep-links to organs, oncology stats, and clinical calculators.

---

## Project Structure

```text
mediatlas-pro/
├── index.html                  # Complete application (HTML/CSS/JS)
├── assets/                     # 14 transparent WebP real anatomical plates (~370 KB total)
│   ├── muscles_front.webp
│   ├── muscles_back.webp
│   ├── organs_front.webp
│   ├── organs_back.webp
│   ├── skeleton_front.webp
│   └── tile_*.webp             # 9 regional system plates
├── .nojekyll                   # Disables Jekyll processing on GitHub Pages
├── .github/workflows/deploy.yml# Automated GitHub Pages deployment workflow
└── README.md
```

## Deploy to GitHub Pages

1. Push this directory (including `assets/` and `.github/workflows/deploy.yml`) to a GitHub repository on branch `main`:
   ```bash
   git init -b main
   git add .
   git commit -m "Deploy MediAtlas Pro 8.0"
   git remote add origin https://github.com/<username>/mediatlas-pro.git
   git push -u origin main
   ```
2. In GitHub **Settings → Pages**, set **Source** to **GitHub Actions** (or `Deploy from a branch` → `main` / `(root)`).
3. Access your live site at `https://<username>.github.io/mediatlas-pro/`.

## Primary Data Sources
- **Hospital Authority Hong Kong (HA Open Data)**: SOPC New Case Waiting Times (`01 Oct 2025 – 30 Sep 2026`, `data.gov.hk`) & LegCo / HA surge bulletins.
- **Census and Statistics Department (C&SD), HKSAR**: Table `930-92087` Inpatient Services.
- **Hong Kong Cancer Registry & Department of Health / CHP**: Annual cancer & mortality statistics.
- **WHO Global Health Estimates & IARC GLOBOCAN**.
- **Hong Kong Federation of Insurers (HKFI)**: Best Practice on Standardization of Critical Illness Definitions (2026).
- **Leaflet + Esri World Street Map**: Interactive geographic basemaps.


## Real-Time Auto-Update Architecture (v8.1)
- **Direct Client-Side Live Fetch (Every 15 Minutes + Manual `↻` Sync)**:
  - **HA Live A&E Waiting Time v2** (`https://www.ha.org.hk/opendata/aed/aedwtdata2-en.json`): Real-time Cat 1 / Cat 2 / Cat 3 (50th & 95th pct) / Cat 4–5 waiting times across all 18 public A&E hospitals, powering the live Hong Kong Leaflet map, KPI card, and 20-hospital table.
  - **HA Official SOPC New Case Waiting Times** (`https://www.ha.org.hk/opendata/sop/sop-waiting-time-en.json`): Auto-syncs all 8 specialties × 7 clusters whenever HA publishes a new reporting period.
- **Automated GitHub Actions Data Pipeline (`.github/workflows/update-data.yml`)**:
  - Scheduled cron job (`every 6 hours` + `workflow_dispatch`) runs `scripts/fetch_live_data.py` to refresh `data/live-data.json` as an always-fresh zero-latency fallback snapshot.
- **Registry Cadence Note**: Cancer mortality (HK Cancer Registry), all-cause mortality (Dept of Health / WHO), inpatient occupancy (C&SD Table 930-92087), and HKFI Critical Illness definitions are officially published quarterly/annually by their respective authorities rather than per-minute streams.


## Vascular, Lymphatic & Sex-Specific Mode (v8.2)
- **Vascular System (`動靜脈血管`)**: Real full-body arterial & venous anatomical plate (`assets/vessels_front.webp`, `assets/tile_vascular.webp`) with ICD-10 (`I70`, `I71`, `I80/I82`, `I26`, `I83`), ABI / D-dimer / CTPA work-up, aortic dissection & 6P limb-ischaemia red flags, and HKFI CI links.
- **Lymphatic & Immune System (`淋巴與免疫系統`)**: Dedicated 5th toggleable 3D layer (`assets/lymph_front.webp`, `assets/tile_lymphatic.webp`) covering cervical/axillary/inguinal nodes, thymus, thoracic duct, and spleen with lymphoma/leukaemia ICD-10 (`C81–C85`, `C91–C95`), excisional biopsy work-up, and B-symptom red flags.
- **Male (`♂`) / Female (`♀`) Clinical Mode**: Switches pelvis anatomy (`assets/tile_gyn.webp` uterus/ovaries/cervix vs prostate/urinary), toggles the female breast/mammary hotspot (`C50`), updates sex-specific ICD-10 / work-up / red flags (ectopic pregnancy, post-menopausal bleeding, PSA vs Mammogram/Pap), and auto-syncs sex across Cockcroft-Gault CrCl & CKD-EPI eGFR calculators.
- **Attribution**: Lymphatic & gynaecological plates adapted from Blausen Medical Gallery (CC-BY 3.0) and Public Domain Circulatory System via Wikimedia Commons.


## Live A&E Waiting Time Charts by Triage CAT & Region (v8.3)
- Interactive horizontal median + 95th-percentile range bar charts across all **18 HA public A&E hospitals** directly fed by HA's live 15-minute Open Data API (`aedwtdata2-en.json`).
- Switchable by **Triage Category** (`Cat 4/5` Semi/Non-Urgent hours, `Cat 3` Urgent minutes with **HA 30-min target line**, `Cat 1 & 2` Critical status cards) and **Region** (`All HK`, `HK Island`, `Kowloon`, `New Territories`), with live **Regional Median Comparison** cards and shortest/longest A&E alerts.


## Multi-Device Responsive Design (v8.4)
- **Mobile (`≤ 640px`)**: Zero horizontal overflow, compact single-row header with touch-friendly controls, scrollable 6-tab pill navigation, 3-column 11-system anatomy grid, 270px Leaflet maps, compact A&E horizontal bar grid, and full-width drawers/modals.
- **Tablet (`641–1279px`)**: 4–6 column anatomy tile grid, 2-column Visual CI dashboard, 330px Leaflet maps, and scrollable tablet tab bar.
- **Desktop (`≥ 1280px`)**: Single-line 6-tab clinical navigation bar, 3-column Visual CI dashboard, 370px Leaflet maps, and automatic map resize/orientation re-invalidation.


## Allied Health Services Waiting Times (v8.5)
- **Official HA KPI Waiting Times (`AOM-P2175`, Report No. 71, Jul 2025 – Jun 2026)**: Tracks P1 (≤2 weeks), P2 (≤8 weeks), and Routine 90th-percentile (P90) waiting times across all **7 HA clusters** for **Physiotherapy** (HA P90: 33 wks), **Occupational Therapy** (HA P90: 18 wks), and **Dietetics** (HA P90: 16 wks).
- **Per-Hospital Outpatient Availability & Attendance Volumes (`ahop-attnd-en.json`, FY 2025-26)**: Aggregates HA Open Data via `scripts/fetch_live_data.py` into `data/live-data.json` for all **20 public hospitals**, showing verified clinic availability and FY 2025-26 outpatient attendances across Physiotherapy, Occupational Therapy, Dietetics, Speech Therapy, Podiatry, Clinical Psychology, Prosthetics & Orthotics, and Audiology.
- **Hydrotherapy Pool Directory & Interactive Map Integration**: Flags HA-designated hospitals with physiotherapy hydrotherapy pools (`Content_ID=10071`), adds an **Allied Health (AHOP)** metric toggle and hospital card summary to the 20-hospital Leaflet map dashboard, and supports **HA Go BookHA** referral guidance.


## v8.6 – Surgery Fees & Waiting Times
Tab 7 compares HA public fees (2026 reform) and waiting times with historical bill medians across 13 private hospitals for ~28 procedures; `scripts/fetch_live_data.py` now also stores HA elective cataract / joint-replacement waiting data.
