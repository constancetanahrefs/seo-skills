---
name: research
description: Use when researching a keyword for content creation — finds related keywords, analyzes top-ranking pages, and produces a full content brief with gaps and recommended outline
argument-hint: [keyword]
allowed-tools: Read, Write, Edit, Bash, WebFetch, mcp__claude_ai_Ahrefs__keywords-explorer-overview, mcp__claude_ai_Ahrefs__keywords-explorer-matching-terms, mcp__claude_ai_Ahrefs__serp-overview
---

# Research Skill

Gather keyword intelligence and analyze top-ranking content for a target keyword using Ahrefs MCP.

> **Reference:** See `references/ahrefs-params.md` for date formats, country codes, filter syntax, and troubleshooting.
> **Output template:** See `assets/research-report-template.md` for the full report structure.

---

## Input

**Option A: User provides keyword directly**
If `$ARGUMENTS` contains a keyword, use that keyword and skip to Step 1.

**Option B: Select from keyword-ideas.csv**
If `$ARGUMENTS` is empty:

1. Read `keyword-ideas.csv` and filter to rows where `selected` ≠ "yes"
2. Sort by `business_potential` (desc), then `priority` (high > medium > low), then `traffic_potential` (desc)
3. Present top 10 as a numbered table:

   ```
   ## Available Keywords

   | # | Keyword | Volume | TP | KD | Priority | BP | Product |
   |---|---------|--------|-----|-----|----------|-----|---------|
   | 1 | ...     | ...    | ... | ... | ...      | ... | ...     |

   Select a number, or type a custom keyword.
   ```

4. Wait for user selection.
5. When a keyword is selected from the list, run:

   ```bash
   python3 scripts/mark_keyword_selected.py "keyword"
   ```

---

## Workflow

### Step 1: Get Primary Keyword Metrics & Parent Topic

Call `mcp__claude_ai_Ahrefs__keywords-explorer-overview`:
```json
{
  "keywords": ["<target keyword>"],
  "country": "us",
  "select": "keyword,volume,difficulty,traffic_potential,cpc,parent_topic"
}
```

**Extract:** primary keyword volume, difficulty, traffic potential, and `parent_topic`.

---

### Step 2: Find Long-Tail Variations (Same Parent Topic)

Call `mcp__claude_ai_Ahrefs__keywords-explorer-matching-terms`:
```json
{
  "keywords": ["<target keyword>"],
  "country": "us",
  "select": "keyword,volume,difficulty,traffic_potential,parent_topic",
  "order_by": "volume:desc",
  "limit": 50,
  "where": {
    "and": [
      {"field": "volume", "is": ["gte", 50]},
      {"field": "word_count", "is": ["gte", 3]}
    ]
  }
}
```

**Filter results:** Keep only where `parent_topic` matches the target keyword's parent topic (or equals the target keyword itself).

**Organize into:**
- **Primary keyword** — main target
- **Secondary keywords** — long-tail with same parent topic (can rank together)
- **Separate article candidates** — different parent topic (need own articles)

---

### Step 3: Pull Questions Report

Call `mcp__claude_ai_Ahrefs__keywords-explorer-matching-terms`:
```json
{
  "keywords": ["<target keyword>"],
  "country": "us",
  "select": "keyword,volume,difficulty,parent_topic",
  "order_by": "volume:desc",
  "limit": 30,
  "terms": "questions"
}
```

**Organize into:**
1. High-priority questions (volume 100+) — address as H2 headers or dedicated sections
2. Supporting questions (volume 50–99) — good for FAQ or brief coverage
3. Question themes — "What is...", "How to...", "Why...", "Best..."

---

### Step 4: Get SERP Overview

Call `mcp__claude_ai_Ahrefs__serp-overview`:
```json
{
  "keyword": "<target keyword>",
  "country": "us",
  "select": "position,url,title,domain_rating,traffic,refdomains,type",
  "top_positions": 10
}
```

**Extract for each result:** URL, title, domain rating, estimated traffic, result type.

---

### Step 5: Analyze Search Intent & Content Format

Based on the top 10 SERP results, determine:

1. **Primary Intent** — Informational / Commercial Investigation / Transactional / Navigational
2. **Dominant Content Format** — Comprehensive Guide / Listicle / How-To / Tool / Comparison / Definition
3. **Content Depth Signals** — average word count of top 3, presence of tools, Reddit/forum results, video results

Summarize as: primary intent (1–2 words), recommended content format.

---

### Step 6: Analyze Top 3 Ranking Pages

For the top 3 organic results from Step 4, use WebFetch with this exact prompt:

```
Extract the exact H2 and H3 headers from this article in order. Format as:
## [H2 text]
### [H3 text]
...
Also note: approximate word count, and any lists/tables/special elements used.
```

**If WebFetch fails for a URL:** note it as "Could not fetch — site blocked scraping" and proceed with whatever data is available from other URLs. Do not halt the workflow.

After all 3, identify patterns:
- Headers covered by all 3 (must include)
- Headers covered by 2/3 (should include)
- Unique headers (potential differentiators)

---

### Step 7: Identify Content Gaps and Opportunities

1. **Header/Topic Gap Matrix** — table with ✓/✗ for each competitor
2. **Questions Gap Analysis** — cross-reference Step 3 questions against competitor content
3. **Opportunities** — missing topics, underserved questions, depth gaps, freshness gaps, format gaps
4. **Angle** — how to differentiate based on gaps

---

## Output

Save to `./content-pipeline/1-research/[keyword-slug].md` using the template in `assets/research-report-template.md`.

---

## Example Usage

```
/research "content marketing strategy"
/research
```
