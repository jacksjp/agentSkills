# Agent Skills

This repository demonstrates how to build and use **agent skills** — reusable, portable task definitions that AI coding assistants can discover and execute on demand.

Each skill lives in its own folder under `.agents/skills/` and can be invoked by name as a slash command. New skills can be added without changing anything else in the project.

> Companion to the Medium blog post: **"How Agent Skills Are Changing the Way We Work with AI — A Beginner's Guide"**

---

## What Is an Agent Skill?

An agent skill is a plain-text instruction file (`SKILL.md`) stored in a predictable folder structure. When an AI assistant opens your project, it reads those files and makes the skills available as slash commands — no plugins, no configuration, no server.

```
.agents/
  skills/
    <skill-name>/
      SKILL.md               ← instructions the AI follows
      assets/                ← templates and data files
      scripts/               ← helper scripts the skill may call
```

---

## Skills in This Repo

| Skill | Command | Description |
|---|---|---|
| Invoice Generator | `/invoice-generator` | Generate a monthly PDF invoice from an Excel timesheet |

---

## Using Skills with Different Tools

### Claude Code (CLI / VS Code Extension)

> Reference: [Claude Code skills documentation](https://code.claude.com/docs/en/skills)

Claude Code natively supports `.agents/skills/` and discovers skills automatically when you open a project. This repo also includes a `CLAUDE.md` that explicitly instructs Claude Code to load all `SKILL.md` files on startup.

1. Install Claude Code:
   ```bash
   npm install -g @anthropic-ai/claude-code
   ```
2. Open this folder:
   ```bash
   cd path/to/this/repo
   claude
   ```
3. Type the skill name:
   ```
   /<skill-name>
   ```

The same workflow works in the **VS Code extension** — open a Claude Code chat and type `/<skill-name>`.

---

### Claude.ai (Web & Desktop App)

> Reference: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Claude.ai has a native **Skills** feature that lets you upload a skill ZIP and toggle it on or off across all your conversations. Code execution must be enabled on your account first.

**Prerequisites**

- **Free / Pro / Max**: Go to **Settings → Capabilities** and enable **Code execution**, then navigate to **Customize → Skills**.
- **Team / Enterprise**: An owner must first enable code execution and skills in Organization settings.

**Step 1 — Zip the skill folder**

The ZIP must contain the skill folder (with `SKILL.md` inside) at its root.

**On Windows (PowerShell):**
```powershell
Compress-Archive -Path ".agents\skills\<skill-name>" -DestinationPath "<skill-name>.zip"
```

**On macOS / Linux:**
```bash
zip -r <skill-name>.zip .agents/skills/<skill-name>/
```

Example for the invoice-generator skill:

```powershell
# Windows
Compress-Archive -Path ".agents\skills\invoice-generator" -DestinationPath "invoice-generator.zip"
```
```bash
# macOS / Linux
zip -r invoice-generator.zip .agents/skills/invoice-generator/
```

**Step 2 — Upload and enable the skill**

1. Open [claude.ai](https://claude.ai) and go to **Customize → Skills**.
2. Click **Create skill** and upload the ZIP (e.g. `invoice-generator.zip`).
3. Toggle the skill **on**.
4. Start a conversation — Claude will invoke the skill automatically when relevant, or you can ask directly.

> **Note:** Claude.ai cannot run shell commands or write files to your disk. Skills that depend on script execution will produce intermediate artefacts as text or code for you to run locally. Skills that only read and transform data work fully in the browser.

---

### GitHub Copilot

> Reference: [Add skills to GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

GitHub Copilot natively supports `.agents/skills/` as one of its skill discovery paths, so **no additional setup is needed** — Copilot will find the skills in this repo automatically.

Skills work with:
- VS Code in **agent mode** (Copilot Chat)
- GitHub Copilot CLI
- The Copilot cloud agent on GitHub.com

**Installing skills via the GitHub CLI**

GitHub CLI 2.90.0+ includes a `gh skill` command for searching, previewing, and installing skills:

```bash
gh skill list                          # list available skills
gh skill view <skill-name>             # preview a skill's instructions
gh skill install <skill-name>          # install a skill
```

**Invoking a skill**

Open Copilot Chat in VS Code (agent mode), then type the skill name or describe the task:

```
/invoice-generator
```

Copilot reads the `SKILL.md` from `.agents/skills/<skill-name>/` and follows its instructions.

---

## Skill Documentation

Each skill has its own README with setup and customisation details:

- [Invoice Generator](.agents/skills/invoice-generator/README.md)

---

## License

MIT — see [LICENSE](LICENSE).
