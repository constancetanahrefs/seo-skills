# Skill Audit Checklist

Run every item below against the skill under review. Record **Pass / Fail / Partial** and a note for each.

---

## 1. File Size

| Check | Pass condition | Notes |
|-------|---------------|-------|
| SKILL.md is under 500 lines | `wc -l SKILL.md` returns < 500 | If over, extract content to `references/` or `assets/` |

**What to extract when over 500 lines:**
- Inline JSON tool call schemas → `references/tool-schemas.md`
- Output templates → `assets/template-name.md`
- Troubleshooting content → `references/troubleshooting.md`
- Reference tables (parameters, field names, codes) → `references/`

---

## 2. Directory Structure

The skill directory must contain only these subdirectories:

```
skill-name/
├── SKILL.md
├── scripts/       ← executable Python/Bash only
├── references/    ← schemas, cheatsheets, context docs
└── assets/        ← templates and static output files
```

| Check | Pass condition |
|-------|---------------|
| No non-standard directories exist | Only `scripts/`, `references/`, `assets/` present (plus `SKILL.md`) |
| `scripts/` contains only executable files | `.py` or `.sh` files callable via Bash |
| `references/` contains only lookup/context docs | `.md` files; no executables |
| `assets/` contains only templates or static output files | `.md` or other static formats; no code |

**Common non-standard directories to flag and remap:**

| Non-standard name | Map contents to |
|---|---|
| `guides/` | `references/` |
| `helpers/` | `scripts/` or `references/` depending on content |
| `templates/` | `assets/` |
| `troubleshooting/` | `references/` |
| `docs/` | `references/` |
| `utils/` | `scripts/` |

---

## 3. Step Numbering

Every action the agent takes must be in a numbered step. Unnumbered prose blocks that describe agent actions are a failure.

| Check | Pass condition |
|-------|---------------|
| All workflow steps are explicitly numbered | `### Step 1:`, `### Step 2:`, etc. |
| No action instructions appear outside numbered steps | Preamble and output sections are the only non-step prose |
| Steps are sequential with no gaps | No jumps (e.g. Step 1, Step 3) or duplicates |

**Failure patterns to look for:**
- Bullet lists that describe what to do (should be steps)
- H2 sections that mix instructions and context without numbering
- Conditional branches buried in paragraphs instead of explicit labeled steps

---

## 4. Tool Call Precision

Every MCP tool call must have an explicit JSON parameter block in `SKILL.md` or a reference to one in `references/`.

| Check | Pass condition |
|-------|---------------|
| Tool calls use the exact MCP tool name (e.g. `mcp__claude_ai_Ahrefs__site-explorer-metrics`) | No plain-English descriptions like "use Ahrefs to get site metrics" |
| Each tool call has an explicit JSON parameter block OR a pointer to `references/` | No ambiguity about what parameters to pass |
| No tool names are invented or approximated | All names match actual available MCP tools |

**Levels of precision:**

| Level | Example | Status |
|-------|---------|--------|
| Plain English | "Use Ahrefs to find broken backlinks" | FAIL — extract schema to references/ |
| Named but no params | `mcp__claude_ai_Ahrefs__site-explorer-broken-backlinks` with no JSON | PARTIAL — add params or reference |
| Named with inline JSON | Full JSON block in SKILL.md | PASS if total file <500 lines; else extract |
| Named with reference | `> Parameters: see references/tool-schemas.md → tool-name` | PASS |

---

## 5. Extraction Opportunities

Identify content that is repeated or better suited to a supporting file.

| Pattern | Where it belongs | Extraction trigger |
|---------|-----------------|-------------------|
| Tool call JSON schema | `references/tool-schemas.md` | Used in 2+ steps, OR file exceeds 500 lines |
| API parameter tables | `references/` | More than ~10 rows |
| Output report structure | `assets/template-name.md` | Used as fill-in-the-blank by agent |
| CSV/file read-write logic | `scripts/operation.py` | Any file mutation beyond a simple single read |
| Multi-step data transformation | `scripts/transform.py` | More than ~5 inline operations on a dataset |
| Troubleshooting FAQ | `references/troubleshooting.md` | More than 3 troubleshooting items |

---

## 6. Frontmatter Quality

| Check | Pass criteria | Fail criteria |
|-------|--------------|---------------|
| `name` matches directory | `name: skill-name` matches the directory name exactly | Name doesn't match or is missing |
| `description` has observable trigger | Starts with "Use when..." and includes at least one concrete condition | Vague, missing, or summarizes workflow instead of triggers |
| No extra frontmatter fields | Only standard Claude Code plugin fields present (`name`, `description`, `allowed-tools`, `disable-model-invocation`, `argument-hint`) | Non-standard fields present (e.g., `version`, `author`, `created-by`) |

---

## Audit Summary Template

Use this table in your Step 1 output:

| # | Criterion | Status | Evidence | Action required |
|---|-----------|--------|----------|-----------------|
| 1 | File size under 500 lines | | Line count: | |
| 2a | Standard directories only | | Dirs found: | |
| 2b | Correct file types per dir | | | |
| 3a | Steps are numbered | | | |
| 3b | No action prose outside steps | | |
| 4a | Tool names are exact | | | |
| 4b | Tool params are explicit | | | |
| 5 | Extraction opportunities identified | | Count: | |
| 6 | Frontmatter quality | | | |
