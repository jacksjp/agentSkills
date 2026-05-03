# AGENTS.md

This file helps coding agents be immediately productive in this repository.

## Scope

- This repo demonstrates agent skills, with a primary focus on invoice generation.
- Follow the skill instructions before writing code or running commands for invoice tasks.

## Start Here

- Project overview: [README.md](README.md)
- Claude-specific startup rules: [.claude/CLAUDE.md](.claude/CLAUDE.md)
- Primary skill workflow: [.agents/skills/invoice-generator/SKILL.md](.agents/skills/invoice-generator/SKILL.md)
- Skill setup details: [.agents/skills/invoice-generator/README.md](.agents/skills/invoice-generator/README.md)

## Agent Skills & Hooks

At the start of every session, read all files under the `.agents/` folder, including:

- **Skills** — `.agents/skills/*/SKILL.md` — each file describes a skill the user can invoke by name (e.g. `/invoice-generator`). Read the full SKILL.md before responding to any request that matches a skill trigger.
- **Assets** — `.agents/skills/*/assets/` — templates, spreadsheets, and other data files the skills depend on.
- **Scripts** — `.agents/skills/*/scripts/` — helper scripts referenced by skills. Do not create new scripts; use only those that already exist.
- **Hooks** — `.agents/hooks/` — any hook definitions that describe automated behaviors to run before or after tool calls or agent actions.

### Skill Discovery

When the user types `/<skill-name>` or asks to perform a task that matches a skill description, locate the corresponding `SKILL.md` and follow its instructions exactly.

### Hook Discovery

When a hooks folder or file exists under `.agents/hooks/`, read it and apply the described behaviors automatically without prompting the user.

## Typical Commands

- Create venv: `python -m venv .venv`
- Install required package: `python -m pip install openpyxl`
- Convert HTML to PDF:
  - `python .agents/skills/invoice-generator/scripts/html_to_pdf.py <input.html> <output.pdf>`

## Important Paths

- Skill assets: [.agents/skills/invoice-generator/assets](.agents/skills/invoice-generator/assets)
- HTML template: [.agents/skills/invoice-generator/assets/invoice_template.html](.agents/skills/invoice-generator/assets/invoice_template.html)
- Spreadsheet input: [.agents/skills/invoice-generator/assets/Invoice Raised vs Received.xlsx](.agents/skills/invoice-generator/assets/Invoice%20Raised%20vs%20Received.xlsx)
- PDF converter script: [.agents/skills/invoice-generator/scripts/html_to_pdf.py](.agents/skills/invoice-generator/scripts/html_to_pdf.py)

## Key Conventions

- Do not create new helper scripts for invoice generation.
- Use only existing skill assets and scripts under `.agents/skills/invoice-generator/`.
- For invoice PDF generation, use absolute output paths.
- Validate PDF output before deleting intermediate HTML.
- Keep business data updates in the template file, not in generated scripts.

## What To Avoid

- Do not duplicate instructions already present in the skill docs.
- Do not assume relative PDF paths are safe with Chromium headless printing.
- Do not use lock files (`~$*.xlsx`) as spreadsheet inputs.
