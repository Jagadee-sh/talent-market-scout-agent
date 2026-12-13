# Talent Market Scout - Write-up (1 page)

## Architecture
StateGraph with typed ScoutState (role, location, clarifying Q/A, search_plan, postings, retry_count, analysis, brief, run_notes). Nodes: intake, check_clarity, clarify, plan_search, fetch_postings, broaden, analyse, write_brief. Conditional edges: request_clear? and enough_postings? (<10 and retries<2 -> broaden). Checkpointer: MemorySaver. Tool: Adzuna API as LangChain tool bound to model in fetch node; model decides title variants and tool args, code dedupes by id+title+company+location. Structured output: Pydantic MarketBrief with Insight confidence tags.

## Human-in-the-loop
Pause via interrupt() in clarify node, not input(). Resume via Command(resume={answers}) with same thread_id. Pause only if truly ambiguous (generic role like Engineer, or whole state like Texas). Ask max 3 targeted questions. If answer still vague, use defaults, log assumption in run_notes, continue - never loop forever. Good-to-have second pause (approve search plan) is designed in plan_search but not forced, to keep core reliable.

## Failure modes and what agent gets wrong
1. Thin data (n<8): brief says Low confidence, Hard to fill, and reports n. Does not invent pay.
2. Missing/inconsistent salary: normalisation in code (hourly*2080, monthly*12), only disclosed salaries in median, share_disclosing always shown.
3. API rate limit/timeout: tool catches exception, returns empty, graph broadens once then continues with run_notes explaining failure, never crashes.
4. Vague answer to clarifying question: heuristics extract city/type if present, else defaults.
5. LLM JSON failure: fallback to deterministic brief from Python analysis. Traceability is preserved because salary/skills are computed in code, not LLM.
6. >200 postings: batches of 30, merged. Parallel Send API is the next step for speed.

## What is next
- Second pause: approve/edit search plan before fetch.
- Parallel batch analysis with Send API.
- Long-term memory Store: remember CSM preferences (currency, default location) across runs.
- More sources: second jobs API with dedupe across sources, and time-series trend (pay over last 6 months).
