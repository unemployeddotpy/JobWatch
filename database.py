import sqlite3
from jobs import Job

DB_PATH="jobwatch.db"

def init_db():
	conn=sqlite3.connect(DB_PATH)
	try:
		conn.execute("""
			CREATE TABLE IF NOT EXISTS jobs(
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			company TEXT NOT NULL,
			title TEXT NOT NULL,
			url TEXT NOT NULL,
			first_seen_at TEXT NOT NULL DEFAULT (datetime('now')),
			UNIQUE(company,url)
			)
		""")
		conn.commit()
	finally:
		conn.close()

def save_job(job:Job) -> bool:
	conn = sqlite3.connect(DB_PATH)
	try:
		conn.execute("""
		INSERT INTO jobs (company,title,url) VALUES
		(?,?,?)""", (job.company,job.title,job.url)
		)
		conn.commit()
		return True
	except sqlite3.IntegrityError:
		return False
	finally:
		conn.close()
		
		
def count_jobs() -> int:
	conn=sqlite3.connect(DB_PATH)
	try:
		row = conn.execute("SELECT COUNT(*) FROM jobs").fetchone()
		return row[0]
	finally:
		conn.close()
	
	
	
		
	
