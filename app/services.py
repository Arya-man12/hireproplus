from llm_service import LLMService
from prompts import jd_prompt, scoring_prompt, interview_prompt, evaluation_prompt, email_prompt
from utils import safe_json_parse

llm = LLMService()

class HireService:

    def __init__(self):
        self.jd = ""
        self.jd_structured = {}
        self.candidates = []

    def process_jd(self, jd_text):
        self.jd = jd_text

        result = llm.generate_with_retry(jd_prompt(jd_text))
        parsed = safe_json_parse(result)

        self.jd_structured = parsed
        return parsed

    def screen_resumes(self, resumes):
        self.candidates = []

        for i, res in enumerate(resumes):
            result = llm.generate_with_retry(
                scoring_prompt(self.jd, res)
            )

            parsed = safe_json_parse(result)

            candidate = {
                "name": f"Candidate_{i+1}",
                "resume": res,
                "score": max(0, min(parsed.get("score", 0), 100)),
                "strengths": parsed.get("strengths", []),
                "gaps": parsed.get("gaps", [])
            }

            self.candidates.append(candidate)

        return self.candidates

    def shortlist(self, threshold=85):
        if not self.candidates:
            return []
        return [c for c in self.candidates if c["score"] >= threshold]

    def generate_interviews(self):
        if not self.jd:
            raise ValueError("Please process JD first using process_jd()")
        result = llm.generate_with_retry(
            interview_prompt(self.jd)
        )
        return safe_json_parse(result)

    def evaluate(self, answers):
        result = llm.generate_with_retry(
            evaluation_prompt(self.jd, answers)
        )
        return safe_json_parse(result)

    def send_email(self, name, status, feedback):
        return llm.generate_with_retry(
            email_prompt(name, status, feedback)
        )

    def report(self):
        return {
            "jd": self.jd,
            "jd_structured": self.jd_structured,
            "total_candidates": len(self.candidates),
            "selected": self.shortlist(),
            "all_candidates": self.candidates
        }

service = HireService()