import re

DEFAULT_KEYWORDS = [
    "python","selenium","beautifulsoup","pandas","numpy","sql","mysql","sqlite",
    "api","rest","json","automation","scraping","cron","llm","nlp","scikit-learn",
    "yfinance","git","github","linux","regex","reportlab","pdfplumber","webdriver"
]

def compute_ats_score(text, jd_text=None, keywords=None):
    if not text:
        return {"score":0,"keyword_matches":[], "details":{}}
    txt = text.lower()
    kws = keywords or DEFAULT_KEYWORDS
    found = [k for k in kws if k in txt]
    keyword_score = min(50, (len(found)/len(kws))*50)  # up to 50 pts

    # sections presence
    sections = ["summary","skills","projects","education","experience","certifications"]
    section_count = sum(1 for s in sections if re.search(rf"^{s}\b", text, re.I | re.M))
    section_score = (section_count/len(sections))*20

    # formatting checks
    fmt_score = 10
    if len(text) < 400: fmt_score -= 5
    if re.search(r"seeking a\.", text, re.I): fmt_score -= 5

    # contact info
    contact_score = 0
    if re.search(r"\d{10}", text): contact_score += 7.5
    if re.search(r"@", text): contact_score += 7.5

    total = keyword_score + section_score + fmt_score + contact_score
    total = round(min(100, total))

    details = {
        "keyword_matches": found,
        "section_count": section_count,
        "formatting_penalties": 10-fmt_score,
        "contact_score": contact_score
    }

    # JD matching
    if jd_text:
        jd_low = jd_text.lower()
        jd_keywords = set([w for w in re.findall(r"[a-zA-Z0-9\-]+", jd_low) if len(w)>2])
        resume_words = set(re.findall(r"[a-zA-Z0-9\-]+", txt))
        common = jd_keywords & resume_words
        jd_overlap_score = round(len(common)/max(1,len(jd_keywords))*100)
        jd_list = sorted(jd_keywords, key=lambda k: jd_low.count(k), reverse=True)
        missing = [k for k in jd_list if k not in resume_words][:12]
        details.update({"jd_overlap_score": jd_overlap_score, "jd_missing": missing})

    return {"score": total, "keyword_matches": found, "details": details}
