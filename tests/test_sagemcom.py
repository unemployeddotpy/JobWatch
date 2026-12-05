from pathlib import Path
from scrapers.sagemcom import parse_jobs

def test_parse_sagemcom_jobs():
    fixture_path = Path("tests/fixtures/sagemcom_sample.html")
    html = fixture_path.read_text(encoding="utf-8")
    
    jobs = parse_jobs(html)
    
    assert len(jobs) == 10
    assert all(job.company == "Sagemcom" for job in jobs)
    assert all(job.title for job in jobs)
    assert all(job.url.startswith("https://") for job in jobs)
