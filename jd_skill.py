from preprocess import preprocess_text
from skills import extract_skills

def jd_skill_extraction(jd_text):
    tokens = preprocess_text(jd_text)
    skills = extract_skills(tokens)
    return skills

def skill_comparison(resume_skills, jd_text):
    jd_skills = jd_skill_extraction(jd_text)
    comparison_result = {}
    total_obtained_skills=0
    total_required_skills=0
    for category in jd_skills:
        jd_skill_set = jd_skills.get(category, set())
        resume_skill_set = resume_skills.get(category, set())
        matched_skills = jd_skill_set.intersection(resume_skill_set)
        total_obtained_skills+=len(matched_skills)
        total_required_skills+=len(jd_skill_set)
        comparison_result[category] = {
            "required_skills": sorted(jd_skill_set),
            "resume_skills": sorted(resume_skill_set),
            "matched_skills": sorted(matched_skills),
            "skill_percentage": (len(matched_skills) / len(jd_skill_set) * 100) if jd_skill_set else 0
        }
    overall_skill_percentage= (total_obtained_skills/total_required_skills)*100 if total_required_skills else 0
    comparison_result['overall_skill_percentage']=overall_skill_percentage
    return comparison_result