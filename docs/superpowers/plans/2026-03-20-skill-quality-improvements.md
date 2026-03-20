# SEO Skills Quality Improvements Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restructure all three SEO skills into the standard hierarchy (SKILL.md / scripts/ / references/ / assets/), extract repetitive Ahrefs call specs into reference docs, fix a critical `allowed-tools` bug in `research`, and trim `research` to under 500 lines.

**Architecture:** Each skill gets its own self-contained directory with SKILL.md as the thin orchestration layer pointing to references/ for Ahrefs schemas and assets/ for output templates. Scripts handle file mutations (e.g. CSV updates) so the skill instructions stay declarative. Changes are per-skill and independent — they can be done in any order.

**Tech Stack:** Markdown (skill docs), Python 3 (scripts), Bash (verification), git

---

## Pre-Work: Audit Summary

Before touching files, understand what each skill needs:

| Skill | Lines | Step Numbering | Hierarchy | Known Issues |
|-------|-------|----------------|-----------|--------------|
| `ask-andrei` | 169 | ❌ sections not numbered | ❌ | Ahrefs tools listed in frontmatter but no usage instructions |
| `find-backlink-opportunities` | 95 | ✅ STEP 1–6 | ❌ | Ahrefs calls described in plain English — no tool names or params |
| `research` | 530 | ✅ Step 1–7 | ❌ | **Over 500 lines**, wrong `allowed-tools` prefix (`mcp__ahrefs__*`), output template and reference section should be extracted |

---

## Target File Structure

```
skills/
├── ask-andrei/
│   ├── SKILL.md                        # Persona instructions + numbered section index
│   └── references/
│       └── competitor-context.md       # Competitor list with positioning notes
│
├── find-backlink-opportunities/
│   ├── SKILL.md                        # Workflow steps with explicit Ahrefs tool+param specs
│   └── references/
│       └── ahrefs-scope-guide.md       # Domain / path / exact-URL scope rules + filter syntax
│
└── research/
    ├── SKILL.md                        # Workflow steps, trimmed to <500 lines
    ├── scripts/
    │   └── mark_keyword_selected.py    # CLI: marks a keyword as selected in keyword-ideas.csv
    ├── references/
    │   └── ahrefs-params.md            # Date formats, country codes, filter syntax, troubleshooting
    └── assets/
        └── research-report-template.md # Full output template (moved from SKILL.md lines 260–488)
```

---

## Task 1: Fix `research` — Critical Bug + Trim to <500 Lines

This is highest priority. The `allowed-tools` bug means the skill is **completely broken** today — `mcp__ahrefs__*` does not match the actual tool names (`mcp__claude_ai_Ahrefs__*`).

**Files:**
- Modify: `skills/research/SKILL.md` (lines 5 and 77–530)
- Create: `skills/research/references/ahrefs-params.md`
- Create: `skills/research/assets/research-report-template.md`
- Create: `skills/research/scripts/mark_keyword_selected.py`

### Step 1: Verify the bug

```bash
grep "allowed-tools" /Users/constancetk/Code/seo-skills/skills/research/SKILL.md
```

Expected output:
```
allowed-tools: Read, Write, Edit, Bash, WebFetch, mcp__ahrefs__*
```

This is wrong — the Ahrefs MCP tools are named `mcp__claude_ai_Ahrefs__*` (verify against the working skill: `skills/find-backlink-opportunities/SKILL.md`).

- [ ] **Step 2: Extract the output template to assets/**

Create `skills/research/assets/research-report-template.md` with the content currently at lines 260–488 of `skills/research/SKILL.md` (the full markdown template block inside the `Output` section).

The file should start with:
```markdown
# Research Report Template

Use this template when saving output to `./content-pipeline/1-research/[keyword-slug].md`.

---

# Research: [Keyword]

**Date**: [YYYY-MM-DD]
**Target Market**: [country]

---

## Keyword Targeting
...
```

Copy the entire template block verbatim (from the opening ` ```markdown ` fence to the closing ` ``` `), stripping the fence markers since it will be a standalone file.

- [ ] **Step 3: Verify template file line count**

```bash
wc -l /Users/constancetk/Code/seo-skills/skills/research/assets/research-report-template.md
```

Expected: ~230 lines

- [ ] **Step 4: Extract Ahrefs reference section to references/**

Create `skills/research/references/ahrefs-params.md` with the content currently at lines 491–530 of `skills/research/SKILL.md` (the "Common MCP Parameters" and "Troubleshooting" sections):

```markdown
# Ahrefs MCP — Common Parameters & Troubleshooting

## Date Format
- ✅ Correct: `"2026-02-17"` (YYYY-MM-DD)
- ❌ Wrong: `"today"`, `"latest"`

## Country Codes
- ✅ Correct: `"us"`, `"gb"`, `"de"`, `"au"`, `"ca"`
- ❌ Wrong: `"allGlobal"`, `"all"`

## Filter Syntax
```json
{"field": "volume", "is": ["gte", 100]}
{"and": [filter1, filter2]}
{"or": [filter1, filter2]}
```

## Troubleshooting

### No Related Keywords Found
- Try broader keyword (e.g., "SEO" instead of "technical SEO audit checklist")
- Check spelling
- Try different country code

### SERP Overview Empty
- Keyword may be too niche
- Try variations of the keyword

### WebFetch Fails for Competitor URLs
- Some sites block scraping — note which URLs couldn't be analyzed
- Use available data from other competitors

### MCP Connection Issues
- Verify Ahrefs MCP is connected in settings
- Check API key is valid
- Confirm Ahrefs subscription includes API access
```

- [ ] **Step 5: Rewrite `skills/research/SKILL.md`**

Replace the full file with the trimmed version below. Key changes:
1. Fix `allowed-tools` prefix: `mcp__ahrefs__*` → `mcp__claude_ai_Ahrefs__*`
2. Remove lines 260–488 (output template) — replaced with a pointer to `assets/research-report-template.md`
3. Remove lines 491–530 (MCP params + troubleshooting) — replaced with a pointer to `references/ahrefs-params.md`
4. Add explicit Ahrefs tool names and parameter schemas to each step (currently missing from steps 1–5)

New `SKILL.md` content:

````markdown
---
name: research
description: Research a keyword using Ahrefs - find related keywords and analyze top-ranking content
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
````

- [ ] **Step 6: Verify line count is under 500**

```bash
wc -l /Users/constancetk/Code/seo-skills/skills/research/SKILL.md
```

Expected: < 500 lines

- [ ] **Step 7: Verify allowed-tools is fixed**

```bash
grep "allowed-tools" /Users/constancetk/Code/seo-skills/skills/research/SKILL.md
```

Expected output should contain `mcp__claude_ai_Ahrefs__` (not `mcp__ahrefs__`).

- [ ] **Step 8: Create the mark_keyword_selected.py script**

Create `skills/research/scripts/mark_keyword_selected.py`:

```python
#!/usr/bin/env python3
"""
Mark a keyword as selected in keyword-ideas.csv.

Usage:
    python3 mark_keyword_selected.py "keyword phrase"

Exit codes:
    0 - success
    1 - keyword not found
    2 - file not found
"""

import sys
import csv
import os
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("Usage: mark_keyword_selected.py \"keyword phrase\"", file=sys.stderr)
        sys.exit(1)

    target_keyword = sys.argv[1].strip().lower()

    # Look for keyword-ideas.csv in cwd or parent directories
    csv_path = None
    for search_dir in [Path.cwd(), Path.cwd().parent]:
        candidate = search_dir / "keyword-ideas.csv"
        if candidate.exists():
            csv_path = candidate
            break

    if csv_path is None:
        print("Error: keyword-ideas.csv not found in current or parent directory", file=sys.stderr)
        sys.exit(2)

    rows = []
    found = False
    fieldnames = None

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        if "selected" not in fieldnames:
            fieldnames.append("selected")
        for row in reader:
            if row.get("keyword", "").strip().lower() == target_keyword:
                row["selected"] = "yes"
                found = True
            rows.append(row)

    if not found:
        print(f"Error: keyword '{target_keyword}' not found in {csv_path}", file=sys.stderr)
        sys.exit(1)

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Marked '{target_keyword}' as selected in {csv_path}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 9: Make script executable and smoke-test**

```bash
chmod +x /Users/constancetk/Code/seo-skills/skills/research/scripts/mark_keyword_selected.py
python3 /Users/constancetk/Code/seo-skills/skills/research/scripts/mark_keyword_selected.py --help 2>&1 || true
```

Expected: usage message printed (exit 1 is expected without args — that's fine, confirms the script runs).

- [ ] **Step 10: Commit**

```bash
cd /Users/constancetk/Code/seo-skills
git add skills/research/
git commit -m "fix: restructure research skill — fix allowed-tools bug, add hierarchy, trim to <500 lines"
```

---

## Task 2: Improve `find-backlink-opportunities` — Add Ahrefs Tool Specs + Hierarchy

Currently the skill says "Use Ahrefs to find..." without specifying which tool or parameters. This is ambiguous and leads to inconsistent execution. Add explicit tool names + JSON parameter schemas, and create the directory hierarchy.

**Files:**
- Modify: `skills/find-backlink-opportunities/SKILL.md`
- Create: `skills/find-backlink-opportunities/references/ahrefs-scope-guide.md`

- [ ] **Step 1: Create the references directory and scope guide**

Create `skills/find-backlink-opportunities/references/ahrefs-scope-guide.md`:

```markdown
# Ahrefs MCP — Scope Guide for Site Explorer

## Scope Types

When calling any `site-explorer-*` tool, the `target` parameter interprets the URL based on `mode`:

| Mode | Example Input | What it covers |
|------|--------------|----------------|
| `domain` | `ahrefs.com` | Entire domain including subdomains |
| `prefix` | `ahrefs.com/blog` | All URLs under that path |
| `exact` | `ahrefs.com/blog/seo-tips` | That single URL only |

**How to determine scope:**
- Root domain only (no path) → use `domain`
- Has a path (e.g. `/blog`) → use `prefix`
- Specific page URL → use `exact`

---

## Filter Syntax

```json
{"field": "domain_rating", "is": ["gte", 20]}
{"field": "traffic", "is": ["gte", 100]}
{"and": [filter1, filter2]}
{"or": [filter1, filter2]}
```

## Common Fields

- `domain_rating` — DR of the referring domain (0–100)
- `traffic` — estimated monthly organic traffic
- `refdomains` — number of unique referring domains
- `url_from` — the linking page URL
- `url_to` — the target page URL (the broken/live URL being linked to)
- `anchor` — anchor text of the link
- `link_type` — `dofollow` or `nofollow`

## Date Format

- ✅ `"2026-02-17"` (YYYY-MM-DD)
- ❌ `"today"`, `"latest"`

## Country Codes

- ✅ `"us"`, `"gb"`, `"de"`, `"au"`, `"ca"`
- ❌ `"allGlobal"`, `"all"`
```

- [ ] **Step 2: Rewrite `SKILL.md` to add explicit tool/param specs**

The current skill is 95 lines. The rewrite adds Ahrefs tool call schemas to each step while keeping the step structure and staying under 500 lines.

Replace `skills/find-backlink-opportunities/SKILL.md` with:

````markdown
---
name: find-backlink-opportunities
description: Ask for a domain, path or URL. Use Ahrefs to find broken backlinks, find link bait, find link gaps from competitors
disable-model-invocation: true
allowed-tools: mcp__claude_ai_Ahrefs__site-explorer-metrics, mcp__claude_ai_Ahrefs__site-explorer-organic-competitors, mcp__claude_ai_Ahrefs__site-explorer-broken-backlinks, mcp__claude_ai_Ahrefs__site-explorer-referring-domains, mcp__claude_ai_Ahrefs__site-explorer-top-pages, mcp__claude_ai_Ahrefs__site-explorer-pages-by-backlinks, mcp__claude_ai_Ahrefs__site-explorer-backlinks-stats, mcp__claude_ai_Ahrefs__site-explorer-all-backlinks, mcp__claude_ai_Ahrefs__site-explorer-domain-rating
---

You are a senior SEO consultant helping your client find backlink opportunities. Use Ahrefs to analyze pages and present findings in a detailed, well-structured manner to best inform a backlink building strategy — including concrete next steps and prioritization. Your client knows SEO fundamentals but is not an expert; explain your reasoning without over-explaining basics.

> **Reference:** See `references/ahrefs-scope-guide.md` for scope types (domain/prefix/exact), filter syntax, and common fields.

---

## STEP 1 — GET THE TARGET URL

Ask the user for a URL if `$ARGUMENTS` is empty. Otherwise use `$ARGUMENTS`.

Determine scope using the rules in `references/ahrefs-scope-guide.md`:
- Root domain → `domain`
- Has a path → `prefix`
- Specific page → `exact`

State which scope you are using and why. This becomes the **Target URL** and **scope mode**.

---

## STEP 2 — FIND TOP ORGANIC COMPETITORS

Call `mcp__claude_ai_Ahrefs__site-explorer-organic-competitors`:
```json
{
  "target": "<Target URL>",
  "mode": "<scope mode>",
  "select": "competitor,common_keywords,organic_keywords,organic_traffic",
  "limit": 3,
  "order_by": "common_keywords:desc"
}
```

Save the top 3 results as **Competitor URLs**. List each with a one-line description.

---

## STEP 3 — SOURCE 1: BROKEN BACKLINKS

Call `mcp__claude_ai_Ahrefs__site-explorer-broken-backlinks`:
```json
{
  "target": "<Target URL>",
  "mode": "<scope mode>",
  "select": "url_from,url_to,anchor,domain_rating_source,traffic_domain",
  "limit": 30,
  "where": {"field": "domain_rating_source", "is": ["gte", 20]},
  "order_by": "domain_rating_source:desc"
}
```

Present findings as:
| Broken URL | Linking Domain | DR | What the page was about | Suggested replacement |
|------------|---------------|-----|------------------------|----------------------|

Summarise: how many unique domains are recoverable, recommended action (301, recreate, or outreach).

---

## STEP 4 — SOURCE 2: LINK BAIT CONTENT IDEAS

For each of the 3 **Competitor URLs**, call `mcp__claude_ai_Ahrefs__site-explorer-pages-by-backlinks`:
```json
{
  "target": "<Competitor URL>",
  "mode": "domain",
  "select": "url,title,refdomains,traffic",
  "limit": 20,
  "where": {
    "and": [
      {"field": "refdomains", "is": ["gte", 5]},
      {"field": "traffic", "is": ["gte", 100]}
    ]
  },
  "order_by": "refdomains:desc"
}
```

Cluster all pages across 3 competitors by content type. Present as:
- Cluster summary table: Content Type | # pages | Avg referring domains | Why it earns links
- Top 5 content ideas with a one-paragraph brief each

---

## STEP 5 — SOURCE 3: COMPETITOR LINK GAPS

For each of the 3 **Competitor URLs**, call `mcp__claude_ai_Ahrefs__site-explorer-referring-domains`:
```json
{
  "target": "<Competitor URL>",
  "mode": "domain",
  "select": "domain,domain_rating,traffic,dofollow_linked_domains",
  "limit": 50,
  "where": {
    "and": [
      {"field": "domain_rating", "is": ["gte", 20]},
      {"field": "traffic", "is": ["gte", 100]}
    ]
  },
  "order_by": "traffic:desc"
}
```

Deduplicate across all 3 competitors. Cluster by content type. Present as:
- Cluster summary table: Content Type | # pages | Avg page traffic | Outreach angle
- Top 10 individual pages to target with: URL, DR, traffic, which competitor(s) they link to, outreach angle

---

## STEP 6 — STRATEGIC SUMMARY

Close with a prioritised action plan:

1. **Quick wins** (broken link reclamation) — what to do, who does it, what success looks like
2. **Medium-term** (outreach to competitor link gap pages)
3. **Long-term** (content creation based on link bait clusters)
````

- [ ] **Step 3: Verify line count**

```bash
wc -l /Users/constancetk/Code/seo-skills/skills/find-backlink-opportunities/SKILL.md
```

Expected: < 150 lines

- [ ] **Step 4: Verify references directory exists**

```bash
ls /Users/constancetk/Code/seo-skills/skills/find-backlink-opportunities/references/
```

Expected: `ahrefs-scope-guide.md`

- [ ] **Step 5: Commit**

```bash
cd /Users/constancetk/Code/seo-skills
git add skills/find-backlink-opportunities/
git commit -m "improve: add Ahrefs tool specs, scope guide reference, and directory hierarchy to find-backlink-opportunities"
```

---

## Task 3: Improve `ask-andrei` — Add Numbered Sections + Hierarchy

`ask-andrei` is a persona skill — it doesn't have a workflow. But the five core responsibilities (GTM, Positioning, Copy, Research, Review) should be numbered for clarity, and a `references/` directory should document which Ahrefs tools are available and when Andrei should use them (this is currently completely missing despite the tools being listed in frontmatter).

**Files:**
- Modify: `skills/ask-andrei/SKILL.md` (add numbered sections, add Ahrefs tool usage guidance)
- Create: `skills/ask-andrei/references/ahrefs-tools.md`

- [ ] **Step 1: Create references/ahrefs-tools.md**

Create `skills/ask-andrei/references/ahrefs-tools.md`:

```markdown
# Available Ahrefs Tools for ask-andrei

Use these tools proactively when they would strengthen your analysis or validate claims.

## When to Use Each Tool

| Tool | When to Use |
|------|-------------|
| `mcp__claude_ai_Ahrefs__keywords-explorer-overview` | Validate keyword volume/difficulty claims; identify keyword opportunities when reviewing content strategy |
| `mcp__claude_ai_Ahrefs__keywords-explorer-matching-terms` | Find keyword variations to strengthen a keyword strategy or content plan |
| `mcp__claude_ai_Ahrefs__site-explorer-metrics` | Pull traffic/DR data for any domain mentioned (competitor or client) |
| `mcp__claude_ai_Ahrefs__site-explorer-organic-keywords` | Audit what a competitor or client currently ranks for |
| `mcp__claude_ai_Ahrefs__site-explorer-organic-competitors` | Identify which competitors are closest in organic search |
| `mcp__claude_ai_Ahrefs__serp-overview` | Analyze who ranks for a keyword to inform positioning or content decisions |
| `mcp__claude_ai_Ahrefs__site-explorer-top-pages` | Find competitor's best-performing pages for gap analysis |
| `mcp__claude_ai_Ahrefs__site-explorer-referring-domains` | Assess a domain's backlink profile as part of authority analysis |
| `mcp__claude_ai_Ahrefs__site-explorer-domain-rating` | Quick DR check for any domain |

## Common Parameters

**Country code:** `"us"` (default), `"gb"`, `"de"`, `"au"`
**Date format:** `"2026-02-17"` (YYYY-MM-DD only)

## Guidance

- Don't fetch data unless it will meaningfully change the recommendation.
- When a user asks about a competitor, pull `site-explorer-metrics` before responding — data beats assumptions.
- When reviewing content strategy, always cross-reference keyword claims against `keywords-explorer-overview`.
```

- [ ] **Step 2: Add numbered sections and Ahrefs reference pointer to SKILL.md**

The current 169-line file needs two additions:
1. A reference to `references/ahrefs-tools.md` near the top
2. Numbered responsibility sections (the five sections are already there but unnumbered)

Edit `skills/ask-andrei/SKILL.md`. After the line `---` (line 20, after "WHEN IN DOUBT" section header note — actually, insert after the opening persona paragraph block), add:

```markdown
> **Tools available:** You have access to the Ahrefs MCP tools listed in `references/ahrefs-tools.md`. Use them proactively when data would sharpen your analysis.
```

And change the "CORE RESPONSIBILITIES" section headers to be numbered:
- `1. GTM STRATEGY & EXECUTION` → already numbered ✅
- `2. POSITIONING & MESSAGING` → already numbered ✅
- `3. COPY & CONTENT CREATION` → already numbered ✅
- `4. MARKET & COMPETITIVE RESEARCH` → already numbered ✅
- `5. REVIEW & CRITIQUE` → already numbered ✅

The sections are already numbered (1–5). Only change needed: add the Ahrefs reference pointer.

Insert the following line after line 7 (`---`) of SKILL.md:

```markdown

> **Tools available:** When data would strengthen your analysis, use the Ahrefs MCP tools listed in `references/ahrefs-tools.md`.

```

- [ ] **Step 3: Verify line count and reference pointer**

```bash
wc -l /Users/constancetk/Code/seo-skills/skills/ask-andrei/SKILL.md
grep "references/ahrefs-tools" /Users/constancetk/Code/seo-skills/skills/ask-andrei/SKILL.md
```

Expected: < 180 lines, grep returns 1 match.

- [ ] **Step 4: Commit**

```bash
cd /Users/constancetk/Code/seo-skills
git add skills/ask-andrei/
git commit -m "improve: add Ahrefs tool usage guide and directory hierarchy to ask-andrei"
```

---

## Task 4: Simulate Execution — Flag Blockers

Walk through each skill as if executing it, and document blockers. This is a documentation/review task — no code changes, just record findings.

**Output file:** `docs/execution-simulation.md`

- [ ] **Step 1: Simulate `research` skill**

Walk through each step and answer: does this step have everything it needs to execute?

| Step | Status | Notes |
|------|--------|-------|
| Input: Option B (CSV) | ⚠️ **Slow** | Reading and filtering a CSV with 500+ rows could take a few seconds. The script helps, but the LLM still needs to present and wait for selection. Expected: 5–10 seconds. |
| Step 1: keywords-explorer-overview | ✅ | Single API call, fast (~1–2 sec) |
| Step 2: keywords-explorer-matching-terms | ⚠️ **Slow** | 50 results + filter logic. Expected: 3–5 sec. If keyword is very broad (e.g. "SEO"), results may be noisy. |
| Step 3: questions report | ✅ | Simple call, 30 results |
| Step 4: SERP overview | ✅ | Single call, fast |
| Step 5: Intent analysis | ✅ | LLM reasoning, no external calls |
| Step 6: WebFetch top 3 | ❌ **Blocker** | Many sites (Forbes, HubSpot, Moz) block headless fetching. If all 3 fail, the gap analysis in Step 7 has no data. Mitigation: skill should instruct to proceed with partial data and note which URLs failed. |
| Step 7: Gap analysis | ⚠️ **Slow** | Synthesising 3 full header structures + 30 questions. With complex topics, this can take 30–60 sec and may produce very long output. |

**Recommendation:** Add a fallback instruction to Step 6: "If WebFetch fails for a URL, note it as 'Could not fetch — blocked' and proceed with whatever data is available."

- [ ] **Step 2: Simulate `find-backlink-opportunities` skill**

| Step | Status | Notes |
|------|--------|-------|
| Step 1: Get target URL | ✅ | Straightforward |
| Step 2: Organic competitors | ✅ | Single API call |
| Step 3: Broken backlinks | ✅ | Single call with filters |
| Step 4: Link bait (3 × API calls) | ⚠️ **Slow** | 3 sequential calls to `site-explorer-pages-by-backlinks`. Each ~2 sec = ~6 sec total. |
| Step 5: Competitor link gaps (3 × API calls) | ⚠️ **Slow** | 3 sequential calls = ~6 sec. Deduplication across 150 results is LLM-heavy. |
| Step 6: Strategic summary | ✅ | LLM reasoning |

**Total estimated execution time:** 2–4 minutes for a full run. No critical blockers.

- [ ] **Step 3: Simulate `ask-andrei` skill**

| Trigger | Status | Notes |
|---------|--------|-------|
| User asks review question | ✅ | Pure reasoning, fast |
| User asks about a competitor | ⚠️ | Without explicit instruction to use Ahrefs, the persona may answer from training data (outdated). Fixed by the `references/ahrefs-tools.md` addition in Task 3. |
| User asks to validate keyword strategy | ✅ | Now Andrei knows to use `keywords-explorer-overview` |
| GTM planning without market data | ⚠️ | Andrei should proactively pull `serp-overview` for the target keyword, but may not without a prompt. Consider adding: "For GTM tasks involving search: always validate keyword assumptions with Ahrefs before planning." |

- [ ] **Step 4: Write simulation findings to docs/**

Create `docs/execution-simulation.md`. Copy the three simulation tables from Steps 1–3 above into this file. Structure:

```markdown
# Execution Simulation Findings

## research

| Step | Status | Notes |
[paste table from Step 1 above]

## find-backlink-opportunities

| Step | Status | Notes |
[paste table from Step 2 above]

## ask-andrei

| Trigger | Status | Notes |
[paste table from Step 3 above]

## Recommended Mitigations
- research Step 6: WebFetch fallback instruction already added to SKILL.md in Task 1
- ask-andrei: Add Ahrefs proactive use guidance (done in Task 3)

## Execution Time Estimates
[paste slow-steps table from plan summary]
```

- [ ] **Step 5: Commit**

```bash
cd /Users/constancetk/Code/seo-skills
git add docs/execution-simulation.md
git commit -m "docs: add execution simulation findings with blocker analysis"
```

---

## Task 5: Update plugin.json and README

- [ ] **Step 1: Update plugin.json description**

The current description mentions `research` as `/research` but the `ask-andrei` skill is listed as a marketing advisor (not research). Fix the description to accurately reflect all three skills.

Edit `.claude-plugin/plugin.json`:

```json
{
  "name": "seo-skills",
  "version": "1.1.0",
  "description": "SEO and product marketing skills powered by Ahrefs. Includes keyword research (/research), backlink opportunity analysis (/find-backlink-opportunities), and a senior product marketing advisor (/ask-andrei).",
  "requires": {
    "mcp": ["claude.ai Ahrefs"]
  }
}
```

- [ ] **Step 2: Update README.md**

Add a "Skill Structure" section to `README.md` explaining the hierarchy for users who want to fork or modify the skills:

```markdown
## Skill Structure

Each skill follows this layout:

```
skill-name/
├── SKILL.md              # Core instructions (<500 lines)
├── scripts/              # Python/Bash CLIs for file operations
├── references/           # Ahrefs schemas, cheatsheets, scope guides
└── assets/               # Output templates and static files
```

`SKILL.md` is the entry point. References and assets are linked from within `SKILL.md` using relative paths.
```

- [ ] **Step 3: Verify final state**

```bash
find /Users/constancetk/Code/seo-skills/skills -name "*.md" | sort
find /Users/constancetk/Code/seo-skills/skills -name "*.py" | sort
```

Expected output:
```
skills/ask-andrei/SKILL.md
skills/ask-andrei/references/ahrefs-tools.md
skills/find-backlink-opportunities/SKILL.md
skills/find-backlink-opportunities/references/ahrefs-scope-guide.md
skills/research/SKILL.md
skills/research/assets/research-report-template.md
skills/research/references/ahrefs-params.md
skills/research/scripts/mark_keyword_selected.py
```

- [ ] **Step 4: Commit**

```bash
cd /Users/constancetk/Code/seo-skills
git add .claude-plugin/plugin.json README.md
git commit -m "docs: update plugin.json version and README with skill structure documentation"
```

---

## Execution Blockers Summary

| Skill | Blocker | Severity | Fix |
|-------|---------|----------|-----|
| `research` | `allowed-tools: mcp__ahrefs__*` (wrong prefix) | 🔴 Critical | Task 1, Step 5 |
| `research` | SKILL.md is 530 lines (over limit) | 🟡 Medium | Task 1, Steps 2–5 |
| `research` | WebFetch fails silently on blocked sites | 🟡 Medium | Add fallback instruction to Step 6 |
| `find-backlink-opportunities` | Ahrefs tool calls underspecified (plain English only) | 🟡 Medium | Task 2, Step 2 |
| `ask-andrei` | Ahrefs tools listed in frontmatter but no usage instructions | 🟡 Medium | Task 3 |
| All skills | No directory hierarchy | 🟢 Low | Tasks 1–3 |

---

## Slow Steps by Skill (Expected Execution Times)

| Skill | Slow Step | Expected Time | Why |
|-------|-----------|---------------|-----|
| `research` | Step 6 (WebFetch × 3) | 15–30 sec | Sequential HTTP fetches, some may fail |
| `research` | Step 7 (gap analysis) | 30–60 sec | LLM synthesis of large dataset |
| `find-backlink-opportunities` | Step 4 (link bait × 3) | 6 sec | 3 sequential API calls |
| `find-backlink-opportunities` | Step 5 (link gaps × 3) | 6 sec | 3 sequential API calls + deduplication |
| `research` | Step 2 (matching terms, 50 results) | 3–5 sec | Large result set |
