from database import init_db, save_job, count_jobs
from scrapers.sagemcom import fetch_jobs



from database import init_db, save_job, count_jobs
from scrapers.sagemcom import fetch_jobs


def main():
    init_db()
    print(f"Jobs in the DB Before: {count_jobs()}")

    print("Fetching Sagemcom...")
    jobs = fetch_jobs()
    print(f"Fetched {len(jobs)} Jobs")

    new_jobs = 0
    for job in jobs:
        if save_job(job):
            new_jobs += 1

    print(f"Saved {new_jobs} new jobs")
    print(f"Jobs in database after this run: {count_jobs()}")

if __name__ == "__main__":
    main()

