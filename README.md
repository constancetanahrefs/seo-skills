# seo-skills

Claude Code skills for SEO research and analysis, powered by the [Ahrefs MCP server](https://ahrefs.com).

## Skills

### `/research [keyword]`

Researches a keyword using Ahrefs and analyzes top-ranking content to produce a complete content brief:
- Primary keyword metrics and parent topic identification
- Long-tail keyword variations that can be targeted on the same page
- Questions report (for FAQ sections and H2 ideas)
- SERP overview and intent analysis
- Full header structure from top 3 ranking pages
- Content gap analysis and recommended article outline

Can also pick from a `keyword-ideas.csv` pipeline file if no keyword is specified.

### `/trending-topics-report [domain] [country] [count]`

Surfaces high-opportunity trending keywords for a domain or niche and outputs a standalone HTML report:
- Fetches keyword candidates across matching terms, related terms, and search suggestions
- Excludes keywords the target domain already ranks for
- Scores each keyword by traffic potential, difficulty, recency, and global volume
- Pulls SERP intelligence (AI overviews, video, PAA, news features) for each keyword
- Outputs a self-contained interactive HTML file with filtering, sorting, and keyword detail modals

### `/find-backlink-opportunities [url]`

Analyzes a domain, path, or URL and produces a full backlink opportunity report:
- Broken backlink reclamation (up to 30 opportunities)
- Link bait content ideas (from top competitor pages by referring domains)
- Competitor link gap analysis (pages linking to competitors but not you)
- Prioritized action plan

## Requirements

All skills require the **Ahrefs MCP server** to be configured in Claude Code. See [Ahrefs MCP setup](https://ahrefs.com/mcp) for instructions.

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

## Installation

```
/plugin install YOUR_GITHUB_USERNAME/seo-skills
```

## Usage

```
/research "content marketing strategy"
/trending-topics-report ahrefs.com/blog us 20
/find-backlink-opportunities ahrefs.com/blog
```
