# Skill template

Copy this into `skills/<skill-name>/SKILL.md`. Put long reference material in `references/` and mention each file in the text.

```markdown
---
name: skill-name
description: What it produces, from what input. Use when the user asks "…" or "…". Not for … (use other-skill).
license: MIT
metadata:
  category: plan
  risk: read-only
  tags: "tag-one, tag-two"
---

# Skill Name

One sentence: the result a tester gets.

## Workflow
1. **Read the input.** Which facts to collect, and what to ask when they are missing.
2. **Do the work.**
3. **Check** with the list below, then return.

## Output format
A short, filled-in example.

## Self-check before returning
- [ ] Is every claim backed by the input, and every assumption marked?

## Hand-off
Which Cropy skill can use this result next.
```

| Field | Values |
|---|---|
| `category` | `plan`, `verify`, `automate` |
| `risk` | `read-only`: replies with text. `writes-files`: may save files. `runs-code`: may edit code and run tests |
