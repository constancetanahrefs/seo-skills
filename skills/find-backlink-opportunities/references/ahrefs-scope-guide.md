# Ahrefs MCP — Scope Guide for Site Explorer

## Scope Types

When calling any `site-explorer-*` tool, the `target` parameter interprets the URL based on `mode`:

| Mode | Example Input | What it covers |
|------|--------------|----------------|
| `subdomains` | `ahrefs.com` | Entire domain including subdomains |
| `prefix` | `ahrefs.com/blog` | All URLs under that path |
| `exact` | `ahrefs.com/blog/seo-tips` | That single URL only |

**How to determine scope:**
- Root domain only (no path) → use `subdomains`
- Has a path (e.g. `/blog`) → use `prefix`
- Specific page URL → use `exact`

---

## Filter Syntax

```json
{"field": "domain_rating", "is": ["gte", 20]}
{"field": "traffic", "is": ["gte", 100]}
{"and": [{"field": "domain_rating", "is": ["gte", 20]}, {"field": "traffic", "is": ["gte", 100]}]}
{"or": [{"field": "domain_rating", "is": ["gte", 50]}, {"field": "traffic", "is": ["gte", 500]}]}
```

## Common Fields

- `domain_rating` — DR of the referring domain (0–100)
- `traffic` — estimated monthly organic traffic
- `refdomains` — number of unique referring domains
- `url_from` — the linking page URL
- `url_to` — the target page URL (the broken/live URL being linked to)
- `anchor` — anchor text of the link
- `link_type` — `dofollow` or `nofollow`
- `domain_rating_source` — DR of the referring domain (used in backlink-level endpoints like `site-explorer-broken-backlinks` and `site-explorer-all-backlinks`)
- `traffic_domain` — estimated monthly organic traffic of the referring domain (used in backlink-level endpoints)

## Date Format

- ✅ `"2026-02-17"` (YYYY-MM-DD)
- ❌ `"today"`, `"latest"`

## Country Codes

- ✅ `"us"`, `"gb"`, `"de"`, `"au"`, `"ca"`
- ❌ `"allGlobal"`, `"all"`
