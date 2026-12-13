"""CLI - python -m src.main --role "Data Analyst" --location "Bangalore"
Handles interrupt resume loop. Thread ID keeps checkpoint across pause."""
import argparse, json, pathlib
from langgraph.types import Command
from src.graph import graph

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--role", required=True)
    ap.add_argument("--location", required=True)
    ap.add_argument("--seniority", default=None)
    ap.add_argument("--work-mode", default=None)
    ap.add_argument("--thread-id", default="run-1")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    config = {"configurable": {"thread_id": args.thread_id}}
    init = {"role": args.role, "location": args.location, "seniority": args.seniority, "work_mode": args.work_mode, "run_notes": []}
    result = graph.invoke(init, config=config)
    # Handle interrupt - graph.invoke returns __interrupt__ in newer LangGraph, or raises. We handle both via stream loop below if needed.
    # Simpler robust loop: use stream and check for interrupt
    # If result has no brief, it means it paused - ask user
    while not result.get("brief"):
        # Check if we are paused - clarifying questions are in state
        state = graph.get_state(config)
        qs = state.values.get("clarifying_questions", [])
        if not qs:
            print("Paused but no questions found. Breaking.")
            break
        print("\n--- Clarification needed ---")
        answers = {}
        for q in qs:
            ans = input(f"{q} > ").strip()
            answers[q] = ans
        result = graph.invoke(Command(resume={"answers": answers}), config=config)
    brief = result.get("brief", {})
    print("\n=== MARKET BRIEF ===")
    print(json.dumps(brief, indent=2))
    out = args.out or f"samples/{args.thread_id}/brief.json"
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out).write_text(json.dumps(brief, indent=2))
    # Markdown version
    md = f"# Market Brief: {args.role} in {args.location}\n\n{brief.get('summary','')}\n\n## Insights\n"
    for ins in brief.get("insights", []):
        md += f"- **{ins.get('confidence')}** ({ins.get('postings_count')} postings): {ins.get('finding')}\n"
    md += "\n## Recommendations\n"
    for r in brief.get("recommendations", []):
        md += f"- {r}\n"
    md += f"\n## Hiring Outlook: {brief.get('hiring_outlook')}\n{brief.get('outlook_reason','')}\n\n## Run Notes\n"
    for n in brief.get("run_notes", []):
        md += f"- {n}\n"
    pathlib.Path(out.replace(".json", ".md")).write_text(md)
    print(f"\nSaved to {out} and {out.replace('.json','.md')}")

if __name__ == "__main__":
    main()
