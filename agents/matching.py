
import re


def match_job(resume: str, required_skills: list[str]) -> dict:
    skills = list(dict.fromkeys(
        s.strip().casefold()
        for s in required_skills if s.strip()
    ))

    if not skills:
        raise ValueError("At least one required skill is needed.")

    matched = [
        skill for skill in skills
        if re.search(
            r"(?<!\w)" + re.escape(skill) + r"(?!\w)",
            resume.casefold()
        )
    ]

    missing = [skill for skill in skills if skill not in matched]

    return {
        "score": round(100 * len(matched) / len(skills), 1),
        "matched": matched,
        "missing": missing
    }


if __name__ == "__main__":
    resume = "Experienced with Python, SAP and project management."

    required_skills = [
        "Python",
        "SAP",
        "Project Management",
        "Polish"
    ]

    print(match_job(resume, required_skills))
