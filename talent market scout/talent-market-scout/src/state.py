from typing import TypedDict, List, Dict, Optional, Any

class ScoutState(TypedDict, total=False):
    """Single source of truth for one scout run. Typed so the graph is explainable."""
    role: str
    location: str
    seniority: Optional[str]
    work_mode: Optional[str]  # onsite | remote | hybrid | None
    currency: str
    request_clear: bool
    clarifying_questions: List[str]
    clarifying_answers: Dict[str, str]
    search_plan: Dict[str, Any]
    postings: List[Dict[str, Any]]
    retry_count: int
    analysis: Dict[str, Any]
    brief: Dict[str, Any]
    run_notes: List[str]
    thread_id: str
