from src.salary import annualize, salary_stats
def test_annualize():
    assert annualize(50, "hour") == 50*2080
    assert annualize(50000, "month") == 600000
    assert annualize(800000, "annual") == 800000
def test_stats():
    posts = [{"salary_min": 600000, "salary_max": 900000}, {"salary_min": 700000, "salary_max": 1000000}, {"salary_min": None, "salary_max": None}]
    s = salary_stats(posts)
    assert s["n_with_salary"] == 2
    assert s["share_disclosing"] == 0.67 or round(s["share_disclosing"],2)==0.67
