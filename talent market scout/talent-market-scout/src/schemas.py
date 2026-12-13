from typing import List, Literal
from pydantic import BaseModel, Field

class Insight(BaseModel):
    finding: str = Field(description="One specific, evidence-backed finding")
    confidence: Literal["High", "Medium", "Low"] = Field(description="High=25+ postings and consistent, Medium=8-19 or mixed, Low=<8")
    postings_count: int = Field(description="How many postings support this finding")

class MarketBrief(BaseModel):
    summary: str = Field(description="2-3 sentences, CSM-ready")
    insights: List[Insight]
    recommendations: List[str] = Field(description="Suggested title, salary band, top skills to lead JD with")
    hiring_outlook: Literal["Favourable", "Competitive", "Hard to fill"]
    outlook_reason: str
    run_notes: List[str] = Field(description="Questions asked, answers, postings analysed, assumptions")

class SearchPlan(BaseModel):
    title_variants: List[str]
    location: str
    max_days_old: int = 30
    target_postings: int = 40
    reasoning: str
