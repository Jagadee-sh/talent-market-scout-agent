CLARITY_PROMPT = """You are a Talent Market Scout for a CSM.
Decide if this hiring request is clear enough to search.
Request: Role='{role}' Location='{location}'
Return JSON: {{"clear": true/false, "questions": ["max 3 targeted questions if unclear"]}}
Rules: 'Engineer' alone is unclear. A whole state like 'Texas' is unclear. 'Data Analyst, Bangalore' is clear.
Ask about role type, seniority, or city - not generic questions."""

SEARCH_PLAN_PROMPT = """You are planning a job market search.
Role: {role} Location: {location} Seniority: {seniority} Clarifying answers: {answers}
Create 3-5 title variants that real employers use. E.g. Data Analyst -> Data Analyst, Business Data Analyst, Analytics Analyst.
Return JSON with title_variants, location, max_days_old, target_postings, reasoning."""

ANALYSIS_PROMPT = """You are analysing job postings for a CSM brief.
Postings batch: {batch_summary}
Count skills once per posting. Merge variants: Postgres=PostgreSQL, k8s=Kubernetes, JS=JavaScript.
Return JSON: {{"skills": [{{"skill": "...", "count": 1}}], "demand_notes": "...", "pay_notes": "..."}}"""

BRIEF_PROMPT = """You are writing a CSM-ready market brief. Every number must come from the analysis below, never invent.
Analysis: {analysis}
Salary stats: {salary_stats}
Postings analysed: {n}
Write a brief with summary (2-3 sentences), 3-5 insights with confidence, recommendations (title, band, top skills), hiring_outlook (Favourable/Competitive/Hard to fill) + reason, run_notes.
Confidence: High if 25+ postings and consistent, Medium if 8-19 or mixed, Low if <8.
"""
