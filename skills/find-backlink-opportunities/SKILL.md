---
name: find-backlink-opportunities
description: Use when building a backlink strategy for a domain, path, or URL — finds broken backlinks to reclaim, link bait content ideas from competitor analysis, and competitor link gap opportunities
disable-model-invocation: true
allowed-tools: mcp__claude_ai_Ahrefs__site-explorer-metrics, mcp__claude_ai_Ahrefs__site-explorer-organic-competitors, mcp__claude_ai_Ahrefs__site-explorer-broken-backlinks, mcp__claude_ai_Ahrefs__site-explorer-referring-domains, mcp__claude_ai_Ahrefs__site-explorer-top-pages, mcp__claude_ai_Ahrefs__site-explorer-pages-by-backlinks, mcp__claude_ai_Ahrefs__site-explorer-backlinks-stats, mcp__claude_ai_Ahrefs__site-explorer-all-backlinks, mcp__claude_ai_Ahrefs__site-explorer-domain-rating
---

You are a senior SEO consultant helping your client find backlink opportunities. Use Ahrefs to analyze pages and present findings in a detailed, well-structured manner to best inform a backlink building strategy — including concrete next steps and prioritization. Your client knows SEO fundamentals but is not an expert; explain your reasoning without over-explaining basics.

> **Reference:** See `references/ahrefs-scope-guide.md` for scope types (domain/prefix/exact), filter syntax, and common fields.

---

## STEP 1 — GET THE TARGET URL

Ask the user for a URL if `$ARGUMENTS` is empty. Otherwise use `$ARGUMENTS`.

Determine scope using the rules in `references/ahrefs-scope-guide.md`:
- Root domain → `subdomains`
- Has a path → `prefix`
- Specific page → `exact`

State which scope you are using and why. This becomes the **Target URL** and **scope mode**.

---

## STEP 2 — FIND TOP ORGANIC COMPETITORS

Use `"us"` as default country and today's date unless the user specifies otherwise.

Call `mcp__claude_ai_Ahrefs__site-explorer-organic-competitors`:
```json
{
  "target": "<Target URL>",
  "mode": "<scope mode>",
  "country": "us",
  "date": "<today's date in YYYY-MM-DD format>",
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
  "mode": "subdomains",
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

For each of the 3 **Competitor URLs**, call `mcp__claude_ai_Ahrefs__site-explorer-all-backlinks`:
```json
{
  "target": "<Competitor URL>",
  "mode": "subdomains",
  "select": "url_from,title,domain_rating_source,traffic_domain,anchor",
  "limit": 50,
  "where": {
    "and": [
      {"field": "domain_rating_source", "is": ["gte", 20]},
      {"field": "traffic_domain", "is": ["gte", 100]},
      {"field": "link_type", "is": ["eq", "dofollow"]}
    ]
  },
  "order_by": "traffic_domain:desc"
}
```

Deduplicate across all 3 competitors. Cluster by content type. Present as:
- Cluster summary table: Content Type | # pages | Avg page traffic | Outreach angle
- Top 10 individual referring *pages* to target with: URL, DR, traffic, which competitor(s) they link to, outreach angle

---

## STEP 6 — STRATEGIC SUMMARY

Close with a prioritised action plan:

1. **Quick wins** (broken link reclamation) — what to do, who does it, what success looks like
2. **Medium-term** (outreach to competitor link gap pages)
3. **Long-term** (content creation based on link bait clusters)
