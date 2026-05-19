def jd_prompt(jd):
    return f"""
You are an HR expert.

STRICT RULES:
- Return ONLY valid JSON

FORMAT:
{{
 "summary": "...",
 "required_skills": ["..."],
 "optional_skills": ["..."]
}}

JD:
{jd}
"""


def scoring_prompt(jd, resume):
    return f"""
You are an AI recruiter.

STRICT RULES:
- Return ONLY valid JSON
- Score must be between 0 and 100

FORMAT:
{{
 "score": number,
 "strengths": ["..."],
 "gaps": ["..."]
}}

JD:
{jd}

Resume:
{resume}
"""


def interview_prompt(jd):
    return f"""
Generate 5 interview questions.

Return as JSON list.

JD:
{jd}
"""


def evaluation_prompt(jd, answers):
    return f"""
Evaluate answers.

Return JSON:
{{
 "score": number,
 "strengths": ["..."],
 "weaknesses": ["..."]
}}

JD:
{jd}

Answers:
{answers}
"""


def email_prompt(name, status, feedback):
    return f"""
Write a professional email.

Candidate: {name}
Status: {status}
Feedback: {feedback}
"""