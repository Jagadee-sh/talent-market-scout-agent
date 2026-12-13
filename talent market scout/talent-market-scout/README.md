# Talent Market Scout Agent - Joveo Assessment

Evidence-backed market brief agent for CSMs. Turns a hiring request like `Data Analyst, Bangalore` into a brief a CSM can hand to a client: demand, pay, skills, hiring outlook - every number traces to real Adzuna postings.

## What it does
- Intake -> Clarity check -> [HITL pause if ambiguous] -> Search plan -> Fetch via Adzuna tool -> Check enough? -> [Broaden x2 max] -> Batch analyse -> Structured brief
- Human-in-the-loop uses LangGraph `interrupt()` + `Command(resume=...)` with `MemorySaver` checkpoint, same thread_id for pause/resume
- Tool calling: model bound to `search_jobs` LangChain tool, decides tool args
- Structured output: Pydantic `MarketBrief`
- Salary normalisation in code: hourly*2080, monthly*12, weekly*52. Only disclosed salaries used for median.
- Skills counted once per posting, variants merged (Postgres=PostgreSQL, k8s=Kubernetes)
- Batching: postings split into batches of 30, merged. Supports >200 postings.

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env
# Fill ADZUNA_APP_ID, ADZUNA_APP_KEY from developer.adzuna.com (free)
# Fill GOOGLE_API_KEY (Gemini free tier) OR OPENAI_API_KEY
```

## Run CLI
```bash
python -m src.main --role "Data Analyst" --location "Bangalore" --thread-id run-1
# Ambiguous - will pause and ask:
python -m src.main --role "Engineer" --location "Texas" --thread-id run-2
```

## Run UI (good to have)
```bash
streamlit run app.py
```

## Sample runs
- `samples/clear_data_analyst_bangalore/` - clear request, skips pause
- `samples/ambiguous_engineer_texas/` - ambiguous request, triggers pause, clarifies to Software Engineer, Austin

## Architecture
See `writeup.md` for 1-page write-up: state, graph, HITL, failure modes, next steps.

## Known limitations
- Adzuna coverage varies by country. India data is thinner than US/UK. Brief says so when n<8.
- Salary median only from postings that disclose pay. Share disclosing is always reported.
- Mock mode: if no Adzuna keys, tool returns 3 labelled mock postings so graph can be tested end-to-end. Real run requires keys.
- LLM structured output can fail - code falls back to deterministic brief, never crashes.
- No long-term memory Store yet - stretch goal, see writeup.
