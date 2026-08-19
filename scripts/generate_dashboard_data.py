#!/usr/bin/env python3
"""Bake jobs_analyzed.json into dashboard/data.js. Does not collect new jobs."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path("/Users/wanyi/Dashboard")

PRODUCT = [
    "Product Strategy / Roadmap",
    "Customer Discovery",
    "Requirements Elicitation",
    "Product Analytics",
    "Product Lifecycle Management",
    "Agile Product Delivery",
    "Experimentation",
    "UX / Design Collaboration",
    "B2B SaaS Product Management",
    "Product Vision",
    "Platform Enablement",
]
TECH = [
    "Technical Fluency",
    "APIs / System Integration",
    "Cross-functional Engineering Collaboration",
    "Cross-functional Engineering / Analytics Collaboration",
    "Cross-functional Data Science / Engineering Collaboration",
    "QA / Release Quality Management",
    "Data Products / APIs",
    "Digital Analytics",
    "Implementation / Deployment Management",
    "Workflow Analysis",
    "Systems Thinking",
]
AI = [
    "AI/ML Product Management",
    "Technical AI Fluency",
    "AI Quality Evaluation",
    "AI Tool Usage",
    "AI-enabled Product Experience",
    "AI Workflow Design",
    "AI/ML Product Experience",
]
TECH_PATTERNS = {
    "LLM": r"\b(llm|llms|large language)\b",
    "GenAI": r"\b(generative ai|genai|gen-ai|gen ai)\b",
    "RAG": r"\b(\brag\b|retrieval-augmented|retrieval systems?)\b",
    "Agent": r"\b(agentic|ai agents?|multi-agent|agent-to-agent|agentic workflows?)\b|(?:llms?,\s*)(?:retrieval systems?,\s*)?agents\b",
    "ML": r"\b(machine learning|\bml\b|ml-powered|ml models?|ml teams?)\b",
}
CITY = {
    "Toronto, Ontario, Canada": "Toronto",
    "Vancouver, British Columbia, Canada": "Vancouver",
    "North Vancouver, British Columbia, Canada": "North Vancouver",
    "Montreal, Quebec, Canada": "Montreal",
    "Vaughan, Ontario, Canada": "Vaughan",
    "Scarborough, Ontario, Canada": "Scarborough",
    "Ontario, Canada": "Ontario",
    "Canada": "Canada (unspecified)",
}


def city(loc: str) -> str:
    return CITY.get(loc, loc.replace(", Canada", ""))


def main() -> None:
    jobs = json.loads((ROOT / "jobs_analyzed.json").read_text())
    rows = []
    for job in jobs:
        analysis = job["analysis"]
        body = (ROOT / f"data/jd_bodies/{job['job_id']}.txt").read_text(encoding="utf-8").lower()
        techs = {key: bool(re.search(pat, body)) for key, pat in TECH_PATTERNS.items()}
        rows.append(
            {
                "id": job["job_id"],
                "sourceUrl": job["source_url"],
                "posted": job["linkedin_posted"],
                "company": analysis["company"],
                "title": analysis["job_title"],
                "location": city(job["location"]),
                "locationFull": job["location"],
                "industry": analysis["company_industry"],
                "level": analysis["pm_level"],
                "archetype": analysis["pm_archetype"],
                "aiRelevance": analysis["ai_relevance"],
                "aiProductRole": analysis["ai_product_role"],
                "aiRequired": analysis["ai_required"],
                "aiMlExpRequired": analysis["ai_ml_experience_required"],
                "aiReason": analysis["ai_relevance_reason"],
                "skills": analysis["must_have_skill_categories"],
                "workFocus": analysis["pm_work_focus"],
                "techs": techs,
            }
        )

    def bucket_counts(keys: list[str]) -> list[dict]:
        counts: Counter[str] = Counter()
        for row in rows:
            for skill in row["skills"]:
                if skill in keys:
                    counts[skill] += 1
        return [{"name": name, "jobs": n} for name, n in counts.most_common()]

    ai_related = sum(1 for row in rows if row["aiRelevance"] in ("Medium", "High", "Core"))
    loc_c = Counter(row["location"] for row in rows)
    co_c = Counter(row["company"] for row in rows)
    rel_c = Counter(row["aiRelevance"] for row in rows)
    tech_c = {key: sum(1 for row in rows if row["techs"][key]) for key in TECH_PATTERNS}
    focus: Counter[str] = Counter()
    for row in rows:
        if row["aiRelevance"] in ("Core", "High"):
            focus.update(row["workFocus"])

    payload = {
        "meta": {
            "asOf": "2026-08-19",
            "window": "Past 30 days on LinkedIn (Canada)",
            "source": "LinkedIn job postings; JD text read from LinkedIn",
            "n": len(rows),
            "aiRelated": ai_related,
            "aiRelatedPct": round(100 * ai_related / len(rows)),
            "coreAi": sum(1 for row in rows if row["aiRelevance"] == "Core"),
            "locations": [{"name": name, "jobs": n} for name, n in loc_c.most_common()],
            "companies": [{"name": name, "jobs": n} for name, n in co_c.most_common()],
            "aiRelevance": [{"name": name, "jobs": rel_c.get(name, 0)} for name in ["None", "Low", "Medium", "High", "Core"]],
            "productSkills": bucket_counts(PRODUCT),
            "technicalSkills": bucket_counts(TECH),
            "aiSkills": bucket_counts(AI),
            "aiTech": [{"name": name, "jobs": tech_c[name]} for name in ["LLM", "GenAI", "RAG", "Agent", "ML"]],
            "aiResponsibilities": [{"name": name, "jobs": n} for name, n in focus.most_common(8)],
        },
        "jobs": rows,
    }
    out = ROOT / "dashboard" / "data.js"
    out.write_text("window.DATASET = " + json.dumps(payload, indent=2, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
