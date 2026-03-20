# seo-skills

Claude Code skills for SEO and product marketing, powered by the [Ahrefs MCP server](https://ahrefs.com).

## Skills

### `/ask-andrei`

A senior product marketing advisor persona. Helps with GTM strategy, positioning, messaging, copy, competitive research, and campaign review. Opinionated, direct, no fluff.

### `/research [keyword]`

Researches a keyword using Ahrefs and analyzes top-ranking content to inform a content brief:
- Primary keyword metrics and parent topic identification
- Long-tail keyword variations that can be targeted on the same page
- Questions report (for FAQ sections and H2 ideas)
- SERP overview and intent analysis
- Full header structure from top 3 ranking pages
- Content gap analysis and recommended article outline

Can also pick from a `keyword-ideas.csv` pipeline file if no keyword is specified.

### `/find-backlink-opportunities [url]`

Analyzes a domain, path, or URL and produces a full backlink opportunity report using Ahrefs:
- Broken backlink reclamation (up to 30 opportunities)
- Link bait content ideas (from top competitor pages by referring domains)
- Competitor link gap analysis (pages linking to competitors but not you)
- Prioritized action plan

## Requirements

All skills require the **Ahrefs MCP server** to be configured in Claude Code. See [Ahrefs MCP setup](https://ahrefs.com/mcp) for instructions.

## Installation

```
/plugin install YOUR_GITHUB_USERNAME/seo-skills
```

## Usage

```
/ask-andrei review this landing page copy: [paste copy]
/research "content marketing strategy"
/find-backlink-opportunities ahrefs.com/blog
```
