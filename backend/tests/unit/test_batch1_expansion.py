from app.ai.matching.multi_job import compare_resume_against_jobs
from app.ai.nlp.skill_normalizer import normalize_skill_list
from app.ai.nlp.version_diff import compute_content_hash, diff_resume_versions
from app.ai.scoring.comparator import compare_ats_before_after


def test_version_diff_and_duplicate() -> None:
    v1 = "Jane Doe\nPython, FastAPI"
    v2 = "Jane Doe\nPython, FastAPI, Docker"
    diff = diff_resume_versions(v1, v2)
    assert diff["is_duplicate"] is False
    assert "Python, FastAPI, Docker" in diff["added_lines"]
    assert compute_content_hash(v1) == compute_content_hash("  jane doe \n python, fastapi ")


def test_skill_normalizer() -> None:
    skills = normalize_skill_list(["py", "Python3", "reactjs", "k8s", "postgres"])
    assert skills == ["Python", "React", "Kubernetes", "PostgreSQL"]


def test_ats_before_after_comparator() -> None:
    before = "Developer\nPython"
    after = "Summary\nExperienced\nSkills\nPython, FastAPI, PostgreSQL, Docker\nExperience\nBackend Engineer 2022-2025\nEducation\nB.S. CS"
    comp = compare_ats_before_after(before, after)
    assert comp["after_score"] > comp["before_score"]
    assert comp["overall_delta"] > 0


def test_multi_job_comparison() -> None:
    resume = "Python FastAPI PostgreSQL Docker engineer"
    jobs = [
        {"title": "Backend Engineer", "description": "Python FastAPI PostgreSQL Docker"},
        {"title": "iOS Developer", "description": "SwiftUI Xcode Objective-C"},
    ]
    ranked = compare_resume_against_jobs(resume, jobs)
    assert ranked[0]["title"] == "Backend Engineer"
    assert ranked[0]["combined_score"] >= ranked[1]["combined_score"]
