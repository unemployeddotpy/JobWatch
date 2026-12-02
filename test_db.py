
from database import init_db, save_job, count_jobs
from jobs import Job


def main():
    init_db()

    print(f"Jobs in the DB before: {count_jobs()}")

    test_job = Job(
        company="esmelcharika",
        title="el5edma",
        url="https://5edma.com/el5edma",
    )

    print("\nInserting the same job twice:")

    first_insert = save_job(test_job)
    second_insert = save_job(test_job)

    print(f"Result 1: {first_insert}")
    print(f"Result 2: {second_insert}")
    print(f"Jobs in the DB after: {count_jobs()}")


if __name__ == "__main__":
    main()
