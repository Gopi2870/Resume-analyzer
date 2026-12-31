def generate_interview_questions(target_role: str, skills: list[str]) -> list[dict[str, str]]:
    """Generate role- and skill-specific interview preparation questions."""
    questions: list[dict[str, str]] = [
        {
            "category": "Behavioral",
            "question": f"Describe a challenging project you delivered as a {target_role} and how you measured success.",
        },
        {
            "category": "System Design",
            "question": f"How would you design a scalable, fault-tolerant service for a {target_role} team?",
        },
    ]
    for skill in skills[:4]:
        questions.append(
            {
                "category": "Technical",
                "question": f"Explain a real-world problem you solved using {skill} and the trade-offs involved.",
            }
        )
    return questions
