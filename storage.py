import sqlite3

DB = "jobs.db"

def init_db():
	conn = sqlite3.connect(DB)
	c = conn.cursor()
	c.execute("""
	CREATE TABLE IF NOT EXISTS jobs (
		id TEXT PRIMARY KEY,
		title TEXT,
		company TEXT,
		location TEXT,
		description TEXT,
		url TEXT,
		posted_date TEXT,
		score REAL
	)
	""")
	print("#################### I AM IN THE CREATE TABLE ######################")
	conn.commit()
	conn.close()

def job_exists(job_id):
	conn = sqlite3.connect(DB)
	c = conn.cursor()
	c.execute("SELECT 1 FROM jobs WHERE id=?", (job_id,))
	exists = c.fetchone() is not None
	conn.close()
	return exists

def save_job(job):
	conn = sqlite3.connect(DB)
	c = conn.cursor()
	c.execute("""
		INSERT OR IGNORE INTO jobs VALUES (?,?,?,?,?,?,?,?)
	""", (
		job['id'], job['title'], job['company'], job['location'],
		job['description'], job['url'], job['posted_date'], job['score']
	))
	print("#################### I AM IN THE SAVE TABLE ######################")
	conn.commit()
	conn.close()
