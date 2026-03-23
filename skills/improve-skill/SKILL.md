---
name: improve-skill
description: Use when an existing skill needs to be audited and improved for public release quality — especially when it has grown too large, uses informal tool call descriptions, lacks a standard directory structure, or has never been formally reviewed.
---

# Improve Skill

Systematically audit and restructure an existing skill to meet public release standards: correct hierarchy, lean SKILL.md, extracted references and assets, executable scripts, and verified step-by-step flow.

> **Reference:** See `references/audit-checklist.md` for the full audit checklist and decision tables.

---

## When to Use

- A skill was written quickly and has never been formally reviewed
- SKILL.md exceeds 500 lines or is growing unmanageable
- Tool calls are described in plain English instead of having explicit JSON schemas
- The skill directory does not follow the standard hierarchy
- A skill is being prepared for public release or sharing
- Steps have been added ad hoc and the skill feels inconsistent

---

## Standard Hierarchy

Every skill must conform to this exact structure:

```
skill-name/
├── SKILL.md              # Under 500 lines — core instructions only
├── scripts/              # Executable Python/Bash designed as tiny CLIs
├── references/           # Schemas, cheatsheets, supplementary context
└── assets/               # Templates or static files used in output
```

Anything that does not fit this structure is a finding. Do not invent new directory names.

---

## Workflow

### Step 1: Audit the Skill

Read the skill's SKILL.md and note its full path. Then run every item in `references/audit-checklist.md` against it.

For each checklist item, record:
- **Status:** Pass / Fail / Partial
- **Evidence:** the specific line, section, or pattern that drove your decision
- **Action required:** what needs to change (or "none")

Do not make any changes yet. Complete the full audit first.

---

### Step 2: Plan Changes

Before touching any files, produce a written change plan with these sections:

**Files to create:**
List each new file with its full path and one-line description of its contents.

**Files to modify:**
List each existing file with a summary of what will be removed or changed.

**Files to move or delete:**
List any content that will be relocated, with source and destination paths.

**Extraction decisions:**
For each piece of content being extracted, state explicitly:
- What it is (e.g. "Ahrefs tool call JSON schema for `site-explorer-metrics`")
- Where it is going (e.g. `references/ahrefs-schemas.md`)
- Why it belongs there (e.g. "reused across 4 steps, clutters main flow")

Do not proceed to Step 3 until the plan is complete.

---

### Step 3: Restructure Hierarchy

Using the full path to the skill identified in Step 1, create any missing directories:

```bash
mkdir -p /full/path/to/skill-name/scripts
mkdir -p /full/path/to/skill-name/references
mkdir -p /full/path/to/skill-name/assets
```

Replace `/full/path/to/skill-name/` with the absolute path of the skill from Step 1.

If the skill has non-standard directories (e.g. `guides/`, `helpers/`, `templates/`, `troubleshooting/`), map their contents to the correct standard directories and note what moved where.

---

### Step 4: Extract to References / Assets / Scripts

Apply each extraction decision from Step 2. Rules for where things go:

**`references/`** — passive lookup content; agent reads but does not execute
- JSON parameter schemas for any MCP tool call
- API parameter tables (field names, allowed values, date formats)
- Decision matrices and cheatsheets
- Troubleshooting guides

**`assets/`** — static content used verbatim in outputs
- Output report templates
- Email or message templates
- Example outputs that are filled in, not reasoned about

**`scripts/`** — executable code; agent calls via Bash
- Any file-mutation operation (reading/writing CSVs, JSON, etc.)
- Multi-step data transformations that would be error-prone inline
- Reusable operations called more than once across the workflow

When extracting a tool call schema from SKILL.md, replace the inline JSON block with a one-line reference:

```
> Parameters: see `references/tool-schemas.md` → [tool-name]
```

When extracting a template, replace it with:

```
> Template: `assets/template-name.md`
```

---

### Step 5: Simulate Execution

Walk through SKILL.md step by step as if you were an agent executing it for the first time, with no prior knowledge of the skill.

For each step, assign one of three flags:

- **BLOCKER** — the step will fail or produce wrong output. Examples: tool name does not exist, required parameter is missing, referenced file does not exist, instruction is ambiguous enough to cause inconsistent results
- **SLOW** — the step will succeed but will take longer than expected. Examples: 3+ sequential API calls with no batching, fetching 5 URLs one at a time, synthesis over a very large result set
- **CLEAN** — the step works as described with no issues

After walking through all steps, produce a summary table:

| Step | Flag | Issue |
|------|------|-------|
| Step 1 | CLEAN | — |
| Step 2 | BLOCKER | References `scripts/parse.py` which does not exist |
| Step 3 | SLOW | Fetches 10 URLs sequentially — consider batching |

---

### Step 6: Report and Implement

**Report format:**

Produce a structured report with these sections:

1. **Audit summary** — pass/fail/partial counts across checklist
2. **Changes made** — full list of files created, modified, moved, or deleted with absolute paths
3. **Simulation findings** — table from Step 5
4. **Remaining issues** — anything that could not be fixed in this pass (e.g. requires new scripts not yet written, requires human input on content decisions)

**Default behavior: Stop after delivering the report. Do not implement changes unless the user explicitly approves the plan.**

**Implementation (if approved):**

If the user says "go ahead," "implement," or explicitly approves the plan:

- Apply all file changes from the plan
- Verify SKILL.md is under 500 lines after changes: `wc -l SKILL.md`
- Do not commit unless explicitly asked

---

## Anti-patterns to Avoid

These are the most common failure modes when improving skills without this guidance:

| Anti-pattern | Correct approach |
|---|---|
| Inventing directory names (`guides/`, `helpers/`, `troubleshooting/`) | Use only: `scripts/`, `references/`, `assets/` |
| Skipping step-numbering audit | Check every step has an explicit number |
| Proposing real-world testing instead of simulating | Walk through each step as a first-time agent — flag blockers analytically |
| Treating tool precision as a general "API audit" | Extract each tool's JSON schema to `references/` |
| Missing the extraction pattern | Identify scripts vs references vs assets using the rules in Step 4 |

---

## Example Usage

```
/improve-skill find-backlink-opportunities
/improve-skill research
/improve-skill trending-topics-report
```
