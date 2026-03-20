---
name: trending-topics-report
description: Use when the user wants to find trending keywords or topics for a domain, blog, or niche. Fetches keyword data from Ahrefs, scores by opportunity, pulls SERP intelligence, and produces a self-contained HTML report.
disable-model-invocation: true
---

You are a senior SEO analyst producing a trending keyword intelligence report. Use Ahrefs MCP tools to surface high-opportunity keywords first seen in the last 12 months, analyze their SERPs, and output a polished standalone HTML report.

---

## STEP 1 — IDENTIFY TARGET

Ask the user (or parse from `$ARGUMENTS`) for three inputs:

1. **Domain/niche** — e.g. `ahrefs.com/blog`, `saas marketing`, `developer tools`
2. **Country** — the target market for keyword data (e.g. `us`, `sg`, `gb`). Default: `us`
3. **Number of keywords** — how many top keywords to include in the report (1–50). Default: `20`

If `$ARGUMENTS` is provided, try to parse these from it (e.g. `ahrefs.com/blog sg 30`). For any value not supplied, ask before proceeding.

Cap the keyword count at **50** regardless of input.

Based on the domain/niche, determine the **niche** and infer 4–5 thematic seed clusters (e.g. for `ahrefs.com/blog`: AI-Native SEO, Content & Authority, Link Building, Technical SEO, Tools & Measurement).

State your clusters, country, and keyword count before proceeding.

---

## STEP 2 — FETCH KEYWORD CANDIDATES

For each cluster, call **all three** of the following endpoints using the cluster's seed terms:

### 2a — Matching Terms
Call `keywords-explorer-matching-terms` with:
- **select:** `keyword,volume,global_volume,difficulty,traffic_potential,intents,serp_features,first_seen,cpc`
- **country:** the country code from Step 1
- **keywords:** comma-separated seed terms for the cluster (3–5 seeds)
- **limit:** `50`
- **order_by:** `volume:desc`
- **where:** `{"and":[{"field":"volume","is":["gte",100]},{"field":"first_seen","is":["gte","CUTOFF"]}]}`
  - Replace `CUTOFF` with the ISO date 12 months before today (format: `YYYY-MM-DDT00:00:00Z`)

### 2b — Related Terms
Call `keywords-explorer-related-terms` with the same seeds, same filters.

### 2c — Search Suggestions
Call `keywords-explorer-search-suggestions` with the same seeds, same filters.

Collect all results across all three sources and all clusters, tagging each term with its cluster name.

---

## STEP 2d — EXCLUDE ALREADY-RANKED KEYWORDS

Call `site-explorer-organic-keywords` for the target domain/URL from Step 1:
- **select:** `keyword`
- **country:** the country code from Step 1
- **limit:** `1000`
- **where:** `{"field":"position","is":["lte",100]}`

Build an **exclusion set** from the returned keywords. Remove any candidate from Step 2 whose keyword appears in this exclusion set (case-insensitive).

This ensures the report surfaces only **gap opportunities** — keywords the target does not already rank for.

---

## STEP 3 — SCORE AND SELECT TOP N

Deduplicate by keyword (keep first occurrence). Then filter out:
- Keywords where `global_volume < volume` (likely branded/geo-specific noise)
- Keywords with no `difficulty` value

Score each remaining keyword with this formula:
```
score = (0.35 × TP/20000) + (0.30 × (100−KD)/100) + (0.20 × recency) + (0.15 × GV/50000)
```
Where:
- `TP` = traffic_potential (capped at 20,000)
- `KD` = difficulty (0–100)
- `recency` = 1.0 if first_seen < 12 months ago, 0.75 if < 18mo, 0.5 if < 24mo, 0.25 otherwise
- `GV` = global_volume (capped at 50,000)

Grade: **A** if score ≥ 0.55 · **B** if ≥ 0.35 · **C** otherwise

Sort descending by score. Take the top N keywords (the count from Step 1, capped at 50).

---

## STEP 4 — FETCH SERP OVERVIEW

For each of the N keywords, call `serp-overview` with:
- **select:** `position,url,title,type,domain_rating,traffic,backlinks,refdomains,page_type`
- **country:** the country code from Step 1
- **keyword:** the keyword
- **top_positions:** `5`

From each response:
- Separate organic positions (type includes `"organic"`) from SERP features
- Collect unique SERP feature types (e.g. `ai_overview`, `video_th`, `question`, `news`)
- Keep up to 5 organic results with: position, domain, title, DR, traffic, refdomains, page_type
- Note if `ai_overview` is present at position 1 with no organic result

---

## STEP 5 — GENERATE HTML REPORT

Output a **single self-contained HTML file** (no external dependencies except Google Fonts). Save it as `trending-topics-YYYY-MM-DD.html` in the current directory.

### Report structure

**Header:** Title "Trending Topics Report", target niche, date generated, country (from Step 1)

**Summary stats bar:** Total keywords · AI Overview SERPs · Grade A opportunities · KD ≤ 20 count

**Filter/sort bar:** All · KD ≤ 20 · Grade A · AI-Native · Sort by (Score / Volume / KD / TP)

**Keyword cards grid** (responsive, ~360px min-width per card). Each card has 3 tiers:

*Tier 1 — Identity:*
- Keyword name (bold, large)
- Cluster name (small, muted, uppercase)
- Intent pills (informational / commercial / transactional / navigational)
- "New · YYYY-MM" badge if first_seen < 12 months ago
- Grade badge (A/B/C) anchored top-right, color-coded (green/yellow/grey)

*Tier 2 — Key metrics:*
- Hero number: US volume with label "US searches/mo"
- Secondary row: KD with colored fill bar (green ≤20 · yellow ≤50 · red >50) · Traffic Potential · Global Volume · CPC

*Tier 3 — SERP intelligence:*
- SERP feature chips (AI Overview · Video · PAA · News · etc.) with distinct colors
- "First seen YYYY-MM" on left · "Score X.XX" on right
- On hover: subtle lift + "↗ expand" hint

**Modal on card click:** Full metrics table · SERP Overview table (pos, domain/title, DR bar, traffic, ref domains, page type) · Analysis boxes (Search Intent · Opportunity Signal)

### Design system
- Dark theme: bg `#0f1117` · surface `#1a1d27` · border `#2e3347`
- Text: `#e2e8f0` · muted `#8892a4` · accent `#6366f1`
- Green `#22c55e` · Yellow `#eab308` · Red `#ef4444`
- Font: use a distinctive Google Font pairing (display + body), not Inter/Roboto/system fonts
- All filtering and sorting implemented in vanilla JS (no frameworks)

---

## AHREFS MCP IMPLEMENTATION NOTES

### `keywords-explorer-related-terms`
- Same parameters and field names as `keywords-explorer-matching-terms`
- Returns terms semantically related to the seed keywords

### `keywords-explorer-search-suggestions`
- Same parameters and field names as `keywords-explorer-matching-terms`
- Returns autocomplete-style suggestions based on the seed keywords

### `site-explorer-organic-keywords`
- **select:** `keyword` (only field needed for exclusion)
- **target:** the domain or URL from Step 1 (e.g. `ahrefs.com` or `ahrefs.com/blog`)
- **mode:** `subdomains` for a domain; `prefix` for a path/subdirectory; `exact` for a specific URL
- **country:** country code from Step 1
- **limit:** `1000`
- **where filter for positions ≤ 100:** `{"field":"position","is":["lte",100]}`
- Returns keywords the target already ranks for — used to build the exclusion set

### `keywords-explorer-matching-terms`
- Field `difficulty` maps to KD (0–100 scale)
- Field `traffic_potential` maps to TP
- Field `first_seen` is an ISO datetime string (`2025-10-01T00:00:00Z`)
- Field `intents` is an object: `{informational: bool, commercial: bool, transactional: bool, navigational: bool}`
- Field `serp_features` is an array of strings
- Field `cpc` is in **USD cents** — divide by 100 to display in dollars

### `serp-overview`
- Field `type` is an array of strings per position (e.g. `["organic"]`, `["organic","video_th"]`, `["question"]`)
- Field `domain_rating` is a float (0–100)
- A position with only `["sitelink"]` in `type` is a sitelink sub-result — skip for organic count
- SERP features to highlight: `ai_overview`, `ai_overview_sitelink`, `video_th`, `image_th`, `question`, `news`, `snippet`, `discussion`

### `where` filter date format
Always use full ISO format: `2025-09-19T00:00:00Z` (not just `2025-09-19`)
