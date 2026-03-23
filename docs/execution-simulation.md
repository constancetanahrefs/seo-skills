# Execution Simulation Findings

Simulated execution of each skill to surface blockers and slow steps before public release.

**Legend:** ❌ Blocker (will fail) | ⚠️ Slow (>5 sec) | ✅ Clean

---

## `/research`

| Step | Status | Notes |
|------|--------|-------|
| Input: Option B (CSV selection) | ⚠️ Slow | Reading and filtering a CSV with 500+ rows takes ~5–10 sec. Script handles marking, but LLM still presents and waits. |
| Step 1: keywords-explorer-overview | ✅ Clean | Single API call, ~1–2 sec. |
| Step 2: keywords-explorer-matching-terms | ⚠️ Slow | 50 results + parent-topic filter logic. ~3–5 sec. Noisy for broad keywords. |
| Step 3: Questions report | ✅ Clean | 30 results, single call. |
| Step 4: SERP overview | ✅ Clean | Single call, fast. |
| Step 5: Intent analysis | ✅ Clean | LLM reasoning, no external calls. |
| Step 6: WebFetch × 3 | ⚠️ Slow | 15–30 sec. Some sites block headless fetching (Forbes, HubSpot, Moz). **Fallback instruction added to SKILL.md:** if a URL is blocked, note it and proceed with available data. |
| Step 7: Gap analysis | ⚠️ Slow | 30–60 sec for complex topics. Synthesises 3 header structures + 30 questions into a gap matrix. |

**Recommended mitigations:**
- WebFetch fallback: ✅ Added to SKILL.md Step 6
- Broad keyword noise: Consider adding a note to Step 2 suggesting users narrow keywords if results are too broad

---

## `/find-backlink-opportunities`

| Step | Status | Notes |
|------|--------|-------|
| Step 1: Get target URL | ✅ Clean | Scope determination is straightforward. |
| Step 2: Organic competitors | ✅ Clean | Single call, ~1–2 sec. Required `country` + `date` params now specified. |
| Step 3: Broken backlinks | ✅ Clean | Single call with DR filter. |
| Step 4: Link bait (3 × API calls) | ⚠️ Slow | 3 sequential calls to `site-explorer-pages-by-backlinks`. ~6 sec total. |
| Step 5: Competitor link gaps (3 × calls) | ⚠️ Slow | 3 sequential calls to `site-explorer-all-backlinks`. ~6 sec. Deduplication across 150+ results is LLM-heavy. |
| Step 6: Strategic summary | ✅ Clean | LLM reasoning. |

**Estimated total execution time:** 2–4 minutes for a full run.

---

## `/ask-andrei`

| Trigger | Status | Notes |
|---------|--------|-------|
| User asks for review/feedback | ✅ Clean | Pure reasoning, fast. |
| User asks about a competitor | ⚠️ Previously risky | Without tool guidance, persona answered from training data (outdated). **Fixed:** `references/ahrefs-tools.md` now specifies to pull `site-explorer-metrics` for any mentioned competitor. |
| User validates keyword strategy | ✅ Clean | Skill now instructs to cross-reference claims with `keywords-explorer-overview`. |
| GTM planning for search | ✅ Clean | `references/ahrefs-tools.md` instructs proactive SERP validation before planning. |

---

## Recommended Mitigations Summary

| Skill | Issue | Status |
|-------|-------|--------|
| `research` | WebFetch fails silently on blocked sites | ✅ Fixed — fallback instruction added |
| `research` | Wrong `allowed-tools` prefix (`mcp__ahrefs__*`) | ✅ Fixed — corrected to `mcp__claude_ai_Ahrefs__*` |
| `find-backlink-opportunities` | Missing `country`/`date` in Step 2 | ✅ Fixed |
| `find-backlink-opportunities` | `mode=domain` excluded subdomains | ✅ Fixed to `subdomains` |
| `find-backlink-opportunities` | Step 5 used wrong endpoint (domains not pages) | ✅ Fixed to `site-explorer-all-backlinks` |
| `ask-andrei` | Ahrefs tools unlisted but no usage guidance | ✅ Fixed — `references/ahrefs-tools.md` added |

---

## Execution Time Estimates

| Skill | Slow Step | Expected Time | Cause |
|-------|-----------|---------------|-------|
| `research` | Step 6 (WebFetch × 3) | 15–30 sec | Sequential HTTP fetches, some may fail |
| `research` | Step 7 (gap analysis) | 30–60 sec | LLM synthesis of large dataset |
| `find-backlink-opportunities` | Step 4 (link bait × 3) | ~6 sec | 3 sequential API calls |
| `find-backlink-opportunities` | Step 5 (link gaps × 3) | ~6 sec | 3 sequential API calls + deduplication |
| `research` | Step 2 (50 results) | 3–5 sec | Large result set with filter logic |
