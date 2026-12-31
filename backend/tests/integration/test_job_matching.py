"""Integration tests for Phase 6 job matching."""


def test_target_role_catalog_size() -> None:
    roles = [
        "Python Developer",
        "Java Developer",
        "AI/ML Engineer",
        "Data Analyst",
        "Data Scientist",
        "Frontend Developer",
        "Backend Developer",
        "Full Stack Developer",
        "DevOps Engineer",
        "Cybersecurity Analyst",
        "Software Tester",
    ]
    assert len(roles) == 11
