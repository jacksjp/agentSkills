# Invoice Generator — Claude Code Agent Skill

This repository contains a working example of a **Claude Code agent skill** for generating monthly invoice PDFs from a spreadsheet. It accompanies the Medium blog post:

> **"How Agent Skills Are Changing the Way We Work with AI — A Beginner's Guide"**
> *[Add your Medium link here after publishing]*

---

## What This Does

Type `/invoice-generator` inside Claude Code and it will:

1. Read your timesheet spreadsheet to find the current billing month's invoice number and hours worked
2. Fill your HTML invoice template with those values (rate, HST, totals calculated automatically)
3. Convert the filled template to a PDF
4. Prompt for the exact corporation name, place it in the invoice header, and save the PDF with a consistent archive name: `Inv-[number]-[CorporationSlug]-[Month]-[Year].pdf`

---

## Setup

### 1. Install Python dependencies

```bash
python -m pip install openpyxl weasyprint
```

> WeasyPrint converts HTML to PDF. If it fails to install, the skill falls back to Chrome/Edge headless mode automatically.

### 2. Fill in your business details

Edit `.agents/skills/invoice-generator/assets/invoice_template.html` and replace every placeholder with your real information:

| Placeholder | Replace with |
|---|---|
| `[YOUR_HST_NUMBER]` | Your GST/HST registration number |
| `[YOUR_INCORP_NUMBER]` | Your incorporation number |
| `[Your Name]` | Your name |
| `[Your Phone]` | Your phone number |
| `[Your Street Address, ...]` | Your business address |
| `[Client Company Name]` | Your client's company name |
| `[Client Street Address]` | Your client's billing address |
| `[End Client Company Name]` | The end-client company (if different) |

### 3. Set up your timesheet spreadsheet

Create (or adapt) an Excel file at:

```
.agents/skills/invoice-generator/assets/Invoice Raised vs Received.xlsx
```

Your spreadsheet needs at minimum these columns in the first row:

| Column | Required? | Notes |
|---|---|---|
| `Date` | Yes | Date of the invoice (any common date format) |
| `Inv No` | Yes | Invoice number for that month |
| `Total Hours` | Recommended | Hours worked — if missing, skill calculates from Amount ÷ rate |
| `Amount` | Optional | Used as fallback if Total Hours is absent |

### 4. Open Claude Code in this folder

```bash
cd path/to/this/repo
claude
```

Then type:

```
/invoice-generator
```

Claude Code will discover the skill automatically from the `.agents/` folder.

---

## Generating for a Specific Month

If you want to generate for a specific month/year instead of the auto-detected one:

```bash
python .agents/skills/invoice-generator/scripts/generate_invoice.py \
  --year 2026 --month 4 \
  --rate [YOUR_HOURLY_RATE] \
  --incorp-number [YOUR_INCORP_NUMBER]
```

Pass `--incorp-number` only if no invoices exist in the project root yet (the skill infers it from existing PDFs after the first one).

---

## How Skills Are Discovered

Claude Code reads the `.agents/skills/` folder automatically when you open a project — no configuration needed. The same folder works in:

- The **Claude Code CLI** (`claude` in your terminal)
- The **VS Code extension** (Claude Code for VS Code)

Push this folder to GitHub and any teammate who clones the repo gets the same skill instantly.

---

## Billing Period Logic

The skill auto-detects which month to bill for based on today's date:

| Today's date | Bills for |
|---|---|
| Last 7 days of month | Current month |
| First 7 days of month | Previous month |
| Everything else | Current month |

---

## Cleanup

After the PDF is generated, delete the intermediate HTML file:

```powershell
Remove-Item -Path "invoice_<InvoiceNumber>.html" -ErrorAction SilentlyContinue
```

---

## License

MIT — free to use, adapt, and share.
