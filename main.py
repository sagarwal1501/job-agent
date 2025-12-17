import yaml
from fetch_jobs import fetch_jobs
from score_jobs import score_job
from storage import init_db, job_exists, save_job
from emailer import generate_email, send_email


init_db()

def load_config(path="config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)

#with open("config.yaml") as f:
#	config = yaml.safe_load(f)

config = load_config()

scored = []
for job in fetch_jobs():
	if job_exists(job['id']):
		continue
	score = score_job(job)
	print("#################### I AM IN THE MAIN CODE ######################")
	print(score)
	print("#################### I AM IN THE MAIN CODE ######################")
	if score > 0:
#	if score >= 0.75:
		job['score'] = score
		save_job(job)
		scored.append(job)


if scored:
	scored = sorted(scored, key=lambda x: x['score'], reverse=True)
	body = generate_email(scored[:config['max_jobs_per_email']])
	send_email(body, config['email']['from'], config['email']['to'])
