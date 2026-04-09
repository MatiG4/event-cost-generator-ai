# Event Cost Generator AI

AI-powered cost estimation tool for event agencies. Analyzes client briefs (PDF) and generates preliminary event budgets based on a reference price database using GPT-4.

## Why I built this

After 2 years as an Event Manager at a Polish agency (80+ events managed, budgets up to 1M PLN), I noticed that preparing preliminary cost estimates for client briefs was repetitive, time-consuming, and highly dependent on institutional knowledge — prices from past projects, supplier rates, internal team costs.

This tool automates the first draft. It reads a client brief, references a price database built from past projects, and generates a structured cost estimate with justification for each line item. What used to take 2-3 hours now takes 2 minutes.

**Note:** This is a demo version with fictional pricing data. The production version runs locally with real pricing databases and is not publicly available due to confidentiality.

## How it works

1. **PDF parsing** — Extracts text from client brief PDF using PyPDF2
2. **Price database lookup** — Loads reference prices from JSON (fixed internal rates + external reference prices with ranges)
3. **Prompt engineering** — Builds a structured system prompt injecting the price database as context, with explicit decision rules for selecting prices from ranges
4. **GPT-4 analysis** — Sends the brief + prompt to OpenAI API, receives structured cost breakdown
5. **Output** — Returns a preliminary cost estimate with justification for each line item

## Tech stack

- **Python 3.10+**
- **OpenAI API** (GPT-4) — brief analysis and cost reasoning
- **PyPDF2** — PDF text extraction
- **JSON** — structured price database

## Project structure
## How to run

### 1. Clone the repository
```bash
git clone https://github.com/MatiG4/event-cost-generator-ai.git
cd event-cost-generator-ai
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your OpenAI API key
```bash
export OPENAI_API_KEY="your-key-here"
```

### 4. Run the parser
```bash
python parser.py
```

## Important notes

- **Sample data only** — The price database (`baza_cen_sample.json`) and sample brief contain fictional values. Do not use for real cost estimation without replacing with your own data.
- **API costs** — Running this script makes calls to OpenAI API. Check OpenAI pricing for current rates.
- **Language** — The system prompt is in Polish (matching the original use case for Polish event agencies), but the code and documentation are in English.

## What I learned building this

- Working with OpenAI API and prompt engineering for structured output
- Parsing real-world PDF documents with varying layouts
- Designing data structures (JSON schemas) that work well as LLM context
- Balancing LLM creativity with hard business rules (fixed internal rates that must not be modified)

## Author

**Mateusz Górka**
Event/Project Manager transitioning into AI automation.

- LinkedIn: [linkedin.com/in/mg9904](https://www.linkedin.com/in/mg9904)
- Email: mateusz.gorka74@gmail.com

---

*Built as part of my journey from event management to AI-powered business automation.*
