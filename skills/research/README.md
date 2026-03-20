# /research

Researches a keyword using Ahrefs and analyzes top-ranking content to produce a complete content brief.

## Usage

```
/research "content marketing strategy"
```

Or run without an argument to pick from your `keyword-ideas.csv` pipeline:

```
/research
```

## What It Does

1. **Get keyword** — uses the keyword from your argument, or reads `keyword-ideas.csv`, presents the top 10 unselected keywords sorted by business potential, and waits for your selection. Marks the chosen keyword as selected so it won't appear again.

2. **Primary keyword metrics** — pulls volume, difficulty, traffic potential, and parent topic from Ahrefs.

3. **Long-tail variations** — finds matching terms (3+ words, volume ≥ 50) and keeps only those sharing the same parent topic, meaning they can all be targeted in one article. Flags others as separate article candidates.

4. **Questions report** — pulls up to 30 questions people search about the topic, organized by volume (100+ = high priority, 50–99 = supporting) and grouped by theme (what is / how to / why / best).

5. **SERP overview** — pulls the top 10 organic results with domain rating, traffic, and result type.

6. **Intent & format analysis** — classifies the primary search intent (informational, commercial, transactional, navigational) and dominant content format (guide, listicle, how-to, etc.) based on what currently ranks.

7. **Analyze top 3 pages** — fetches each URL and extracts the full H2/H3 header structure, approximate word count, and notable elements (tables, lists, downloads).

8. **Content gap analysis** — cross-references competitor headers and the questions report to identify: topics all 3 cover (must include), topics 2/3 cover (should include), topics no competitor covers (opportunities), and high-volume questions left unanswered.

9. **Save output** — writes a full research brief to `./content-pipeline/1-research/[keyword-slug].md` including the keyword table, questions report, SERP analysis, competitor outlines, gap matrix, and a recommended H2 structure.

## Requirements

- **Ahrefs MCP server** configured in Claude Code
- Optional: a `keyword-ideas.csv` file in your project root for pipeline mode

## Output

A markdown file saved to `./content-pipeline/1-research/[keyword-slug].md` containing:

- Primary and secondary keyword targets
- Questions to address (with volume)
- Top 10 SERP results and intent classification
- Full header structure from the top 3 ranking pages
- Content gap matrix
- Recommended content type, word count, and H2 outline
