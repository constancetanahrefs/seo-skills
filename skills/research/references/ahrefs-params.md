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
