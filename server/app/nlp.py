import re, math
from collections import Counter
from typing import Dict, List

STOPWORDS = set("""a an the and or if of in to for on by with from at as is are was were be been being this that those these it its their your you we our us they them his her him he she i my me""".split())

def tokenize(text: str) -> List[str]:
    text = text.lower()
    tokens = re.findall(r"[a-zA-Z][a-zA-Z0-9+.-]+", text)
    return [t for t in tokens if t not in STOPWORDS and len(t) > 2]

KEYWORD_CANON = {
    "devsecops": "devsecops","devops": "devops","cicd": "ci/cd","ci/cd": "ci/cd",
    "kpi": "kpis","kpis": "kpis","okr": "okrs","okrs": "okrs","microservices": "microservices",
    "react": "react","reactnative": "react native","react-native": "react native",
    "aws": "aws","azure": "azure","gcp": "gcp","hipaa": "hipaa","gdpr": "gdpr",
    "android": "android","ios": "ios","kubernetes": "kubernetes","docker": "docker",
    "graphql": "graphql","rest": "rest apis","restful": "rest apis","machinelearning": "ml",
    "ml": "ml","ai": "ai","nlp": "nlp","payments": "payments","fintech": "fintech",
    "telehealth": "telehealth","observability": "observability","sre": "sre",
    "incident": "incident management","governance": "governance","compliance": "compliance",
    "cost": "cost optimization",
}

PRIORITY_BUCKETS = {
    "Leadership & Strategy": ["leadership","organizational","governance","budget","vendor","kpis","okrs","roadmap","transformation"],
    "Execution & Process": ["agile","scrum","devops","devsecops","ci/cd","incident","risk","observability"],
    "Technology": ["microservices","aws","azure","kubernetes","docker","graphql","rest","react","android","ios","ml","ai"],
    "Domain": ["fintech","payments","healthcare","hipaa","telehealth","gdpr"],
}

SUGGESTION_TEMPLATES = [
    "Drove {topic} to achieve {metric}% improvement by {action}.",
    "Reduced {topic} by {metric}% through {action} and {action2}.",
    "Scaled {topic} from {start} to {end}, enabling {impact}.",
    "Implemented {action} resulting in {metric}% faster {topic}.",
]

def canonicalize(tokens: List[str]) -> List[str]:
    out = []
    for t in tokens:
        t2 = t.replace("-", "").replace(" ", "")
        out.append(KEYWORD_CANON.get(t2, t))
    return out

def tf(tokens: List[str]) -> Counter: return Counter(tokens)

def cosine_sim(a: Counter, b: Counter) -> float:
    keys = set(a.keys()) | set(b.keys())
    dot = sum(a[k]*b[k] for k in keys)
    na = (sum(v*v for v in a.values())**0.5) or 1.0
    nb = (sum(v*v for v in b.values())**0.5) or 1.0
    return dot/(na*nb)

def bucketize(tokens: List[str]) -> Dict[str, List[str]]:
    buckets = {k: [] for k in PRIORITY_BUCKETS}
    for t in tokens:
        for b,kws in PRIORITY_BUCKETS.items():
            if any(t.startswith(kw) for kw in kws):
                buckets[b].append(t)
    return buckets

def keyword_gap(r: List[str], j: List[str]):
    rset, jset = set(r), set(j)
    return {"missing_keywords": sorted(jset-rset), "extra_keywords": sorted(rset-jset)}

def suggest_bullets(missing: List[str]) -> List[str]:
    res = []
    for kw in missing[:8]:
        if kw.isdigit() or len(kw)<3: continue
        tmpl = SUGGESTION_TEMPLATES[len(res)%len(SUGGESTION_TEMPLATES)]
        res.append(tmpl.format(topic=kw.replace('_',' '), metric=25, action="automation", action2="governance", start=10, end=120, impact="faster releases"))
    return res

def analyze_resume_vs_jd(resume_text: str, jd_text: str) -> Dict:
    r_tok = canonicalize(tokenize(resume_text))
    j_tok = canonicalize(tokenize(jd_text))
    sim = cosine_sim(tf(r_tok), tf(j_tok))
    gaps = keyword_gap(r_tok, j_tok)
    buckets = bucketize(j_tok)
    coverage = {b: round(len(set(gaps["missing_keywords"]) & set(v)) / (len(set(v)) or 1), 2) for b,v in buckets.items()}
    return {
        "score": round(sim*100),
        "similarity": round(sim,3),
        "missing_keywords": gaps["missing_keywords"],
        "extra_keywords": gaps["extra_keywords"],
        "bucket_coverage": coverage,
        "suggested_bullets": suggest_bullets(gaps["missing_keywords"])
    }
