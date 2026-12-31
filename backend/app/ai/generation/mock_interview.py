def evaluate_interview_answer(question: str, answer: str, target_skills: list[str]) -> dict:
    """Evaluate a candidate's mock interview answer for depth, clarity, and skill alignment."""
    words = answer.strip().split()
    word_count = len(words)
    lowered = answer.lower()
    mentioned = [s for s in target_skills if s.lower() in lowered]

    clarity_score = min(100.0, 40.0 + (word_count / 80.0) * 60.0) if word_count > 0 else 0.0
    relevance_score = (
        round((len(mentioned) / len(target_skills)) * 100.0, 2) if target_skills else 75.0
    )
    overall = round((clarity_score * 0.5) + (relevance_score * 0.5), 2)

    feedback = []
    if word_count < 30:
        feedback.append("Expand your answer with concrete examples and measurable outcomes (STAR method).")
    if target_skills and not mentioned:
        feedback.append(f"Try referencing relevant technical skills such as {', '.join(target_skills[:3])}.")
    if not feedback:
        feedback.append("Strong, structured response with relevant technical context.")

    return {
        "question": question,
        "word_count": word_count,
        "mentioned_skills": mentioned,
        "score": overall,
        "feedback": feedback,
    }
