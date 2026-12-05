# MediAtlas Pro 6.0 · 3D Human Anatomy, Primary Care & Oncology Atlas

Interactive, zero-dependency, bilingual (**繁體中文 / English**) clinical reference web application combining a **Multi-Plane 3D Anatomical Studio**, **Regional Cross-Section Cutaways**, **Primary Care & Targeted Pharmacotherapy with Renal & DDI Checking**, **HK/WHO Oncology & Mortality Analytics**, **Hospital SOPC Wait-Time Benchmarks**, and **Interactive Bedside Calculators**.

## Key Upgrades in v6.0

1. **Multi-Plane 3D Anatomical Stage & Regional Cutaways**
   - **4 Z-Separated 3D SVG Planes** (`Skeleton`, `Arterial/Venous Vessels`, `Viscera`, `Striated Musculature`) with interactive drag-to-orbit (`-38°` to `+38°`), zoom (`80%–220%`), muscle cutaway slider (`0%–100%`), and **3D Exploded Plane View**.
   - **9 High-Definition Regional Cross-Sections** (`Skeleton & Spine`, `Muscles`, `Brain & CNS`, `Heart & Coronary Vessels`, `GI & Viscera`, `Pelvis & GU`, `Ear & ENT`, `Hand & Carpal Tunnel`, `Foot & Plantar Fascia`) with numbered anatomical substructures.
   - Complete 19-region coverage (including Deltoid/Biceps and Gastrocnemius/Achilles profiles and dynamic organ-system badges).

2. **Expanded Pharmacotherapy & Drug-Drug Interaction (DDI) Engine**
   - **35 Medications** across `OTC`, `Rx`, and `Targeted / Immunotherapy` with live **CrCl Renal Dose Adjustment** badges linked to the Cockcroft-Gault calculator.
   - **14+ Pairwise & Dynamic Class Interaction Rules** (including COX-1 Aspirin–Ibuprofen antagonism, duplicate NSAIDs, duplicate cold-remedy Paracetamol, sympathomimetic BP antagonism, orthostatic hypotension, and dynamic Diosmectite oral adsorption spacing alerts) plus 1-click clipboard export.
   - **Global Instant Search (`/`)** across anatomical structures, symptoms, drugs, and malignancies.

3. **Epidemiology, Oncology & Hospital Benchmarks**
   - **Sortable Classified Cancer Mortality Table** (sort by Deaths, Share %, ASMR, or 5-Year Relative Survival) with visual survival bars.
   - **HK CHP vs. WHO Global Top Killers** single-region breakdown (with combined sex & age weighting) + new **Side-by-Side Rank Comparison** view.
   - **Bilingual HK Hospital Authority (7 Clusters) & Global Systems** bed occupancy and SOPC wait-time tracker.

4. **Interactive Bedside Clinical Calculators**
   - **Mosteller BSA & WHO Asian BMI** with live classification tags.
   - **Cockcroft-Gault CrCl** with live KDIGO staging and automatic renal-caution drug flagging.
   - **Interactive qSOFA Sepsis Score** & **CURB-65 Community-Acquired Pneumonia Severity Score**.

5. **Zero External Runtime CDNs**
   - Built with bespoke Vanilla CSS and crisp inline SVG iconography (no `cdn.tailwindcss.com` JIT compiler overhead or external icon font dependencies), ensuring instant load times, offline reliability, and clean Studio Light & Dark themes.

## Deploying to GitHub Pages

This repository includes [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) and [`.nojekyll`](.nojekyll) for automatic GitHub Pages deployment:

1. Push the `main` branch to a GitHub repository:
   ```bash
   git remote add origin https://github.com/<YOUR_USERNAME>/mediatlas-pro.git
   git push -u origin main
   ```
2. In your GitHub repository, go to **Settings → Pages → Build and deployment**, and set **Source** to **GitHub Actions** (or **Deploy from a branch → `main` / `(root)`**).
3. Your live site will publish automatically at `https://<YOUR_USERNAME>.github.io/mediatlas-pro/`.

---

> **Clinical Disclaimer:** For medical education and clinical reference only. Always consult a licensed physician or registered pharmacist before initiating, modifying, or discontinuing any medication.


## v6.1 · Clinical Edition
- Per-organ ICD-10 codes, recommended work-up and referral / red-flag triggers
- Drug monographs extended with pregnancy, hepatic impairment and monitoring notes
- Validated scores: CHA₂DS₂-VASc, HAS-BLED, Wells (PE), Child-Pugh; CKD-EPI 2021 eGFR with KDIGO staging
- Anatomical orientation tags (S/I, patient R/L) and plane/schematic annotation
- Structure labels on the 3D stage and numbered sub-structure labels on regional close-ups
- References, clinical-use notice, version date and print stylesheet


## v7.0 · Clinical & Actuarial Edition
- **Real Anatomical Plates (Multi-Plane 3D Studio)**: Transparent medical-textbook WebP plates (`assets/*.webp`) for anterior/posterior muscles, internal organs, and skeleton with interactive hotspot pins, leader labels, cutaway opacity, and 3D exploded planes (plus vector schematic toggle).
- **HK Hospital Authority (HA) Region → Cluster → Hospital Drill-Down**: Official HA Open Data (01 Oct 2025 – 30 Sep 2026) across all 8 specialties, expanding all 7 clusters into 18 public hospitals with district, bed counts, medical occupancy, and A&E status.
- **HKFI 2026 Standardized Critical Illness Classification**: Dedicated Tab 6 covering 16 Major + 5 Minor/Early-stage critical illnesses with claim triggers, ICD-10 mapping, actuarial claims trend, and bidirectional deep-links to Anatomy organs, Oncology, and Clinical Calculators.
- **Multi-Year Trend Charts**: Interactive SVG trend charts across Oncology (2015–2024), HK Leading Causes of Death (2015–2024), HA SOPC Wait & Inpatient Occupancy (2019–2026, C&SD Table 930-92087), and Critical Illness Claims (2018–2025).


## v7.1 · Geospatial & Real Tile Plates Edition
- **9-System Realistic Atlas Tiles & Regional Close-ups**: Replaced all 9 cartoonish SVG module icons (`assets/tile_*.webp`) and regional cutaway illustrations with realistic medical-textbook plates + numbered sub-structure callouts.
- **Hong Kong Public Hospitals Map Dashboard**: Interactive Hong Kong geographic SVG map plotting 20 HA hospitals across 7 clusters with color-coded occupancy/winter-surge/SOPC-wait metrics and live Hospital Intelligence Card.
- **Hong Kong & Global Epidemiological Map Dashboards**: Dual-mode World (9 WHO/GLOBOCAN regions) & Hong Kong (7 catchment zones) interactive maps integrated into both Oncology and Top Killers modules.


## v7.2 · Calibrated Regional Pins & Real Leaflet Maps
- **Pixel-Calibrated Regional Callouts**: Recalibrated all 45 numbered anatomical callout pins (9 realistic regional plates × 5 landmarks) directly against the realistic plates, with zoom containment so zoomed diagrams never cover sub-structure chips.
- **Real Interactive Leaflet Maps**: Upgraded all three Map Dashboards (HK 20 Public Hospitals, Global WHO/GLOBOCAN Regions, and HK 7 Catchment Zones) to real interactive Leaflet maps powered by Esri World Street Map tiles (with dark-mode tile adaptation and real GPS coordinates).
