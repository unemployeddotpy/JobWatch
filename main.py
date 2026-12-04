from database import init_db, save_job, count_jobs
from scrapers import sagemcom
from notify.desktop import send_job_alert

def main() -> None:
    init_db()
    print(f"Jobs in database before this run: {count_jobs()}")

    # We put our scrapers in a list so we can add more later
    sources = [
        sagemcom,
    ]

    for source in sources:
        name = source.__name__.split(".")[-1]
        print(f"\nFetching {name}...")
        
        try:
            # This is the magic part. If it fails, we jump to the except block.
            jobs = source.fetch_jobs()
            print(f"Fetched {len(jobs)} jobs from {name}")
        except Exception as e:
            # We catch the error, print it, and continue to the next source.
            print(f"ERROR: Failed to fetch {name}. Reason: {e}")
            continue

        new_jobs = 0
        for job in jobs:
            if save_job(job):
                new_jobs += 1
                send_job_alert(job)
                
        print(f"Saved {new_jobs} new jobs from {name}")

    print(f"\nJobs in database after this run: {count_jobs()}")

if __name__ == "__main__":
    main()
