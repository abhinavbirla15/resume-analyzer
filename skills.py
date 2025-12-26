from collections import defaultdict
SKILLS_DB = {
    "programming_languages": {
        "python", "java", "c", "c++", "c#", "javascript", "go"
    },
    "web": {
        "html", "css", "react", "node", "express", "django", "flask"
    },
    "databases": {
        "mysql", "postgresql", "mongodb", "sqlite"
    },
    "tools": {
        "git", "github", "docker", "linux"
    },
    "concepts": {
        "data structures", "algorithms", "oop", "dbms", "os", "machine learning", "deep learning", "nlp", "computer networks", "artificial intelligence"
    }
}

def extract_skills(tokens):
    found_skills = defaultdict(set)

    # 1️⃣ Single-word skills
    for category, skills in SKILLS_DB.items():
        for token in tokens:
            if token in skills:
                found_skills[category].add(token)

    # 2️⃣ Two-word skills (bigrams)
    for i in range(len(tokens) - 1):
        bigram = tokens[i] + " " + tokens[i + 1]
        for category, skills in SKILLS_DB.items():
            if bigram in skills:
                found_skills[category].add(bigram)

    return dict(found_skills)