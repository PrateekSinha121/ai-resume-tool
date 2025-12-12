from src.ats import compute_ats_score

def test_empty():
    res = compute_ats_score('')
    assert res['score'] == 0

def test_keywords():
    text = 'Python Selenium Pandas SQL'
    res = compute_ats_score(text)
    assert 'python' in res['keyword_matches']
