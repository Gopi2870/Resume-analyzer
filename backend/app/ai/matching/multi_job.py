from app.ai.matching.job_parser import parse_job_description
from app.ai.matching.similarity import cosine_similarity_score
from app.ai.matching.skill_gap import analyze_skill_gap
from app.ai.nlp.extractors.skills import extract_skills


def compare_resume_against_jobs(resume_text: str, jobs: list[dict[str, str]]) -> list[dict]:
    """Rank multiple job descriptions against a single resume."""
    resume_skills = [s["name"] for s in extract_skills(resume_text)]
    results = []
    for job in jobs:
        title = job.get("title", "Untitled Role")
        jd_text = job.get("description", "")
        parsed = parse_job_description(jd_text)
        gap = analyze_skill_gap(resume_skills, parsed["required_skills"])
        sim = cosine_similarity_score(resume_text, jd_text)
        combined = round((sim * 0.4) + (gap["coverage"] * 0.6), 2)
        results.append(
            {
                "title": title,
                "combined_score": combined,
                "similarity_score": sim,
                "skill_coverage": gap["coverage"],
                "matched_skills": gap["matched"],
                "missing_skills": gap["missing"],
            }
        )
    return sorted(results, key=lambda r: r["combined_score"], reverse=True)
