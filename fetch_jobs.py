import hashlib
import requests
from datetime import datetime


# Example source: RemoteOK (no auth, good for MVP)


def fetch_jobs():
	fetch_url = "https://remoteok.com/api"
	headers = {
    	"User-Agent": "Mozilla/5.0"
	}
	resp = requests.get(fetch_url, headers=headers)
	print(resp.status_code)
	print(resp.json()[:3])
#	resp = requests.get("https://linkedin-job-search-api.p.rapidapi.com/active-jb-1h?limit=100&offset=0&description_type=text")
	data = resp.json()[1:]
	jobs = []
	for j in data:
		title = j.get("position", "")
		company = j.get("company", "")
#		company = j.get("organization", "")
		location = j.get("location", "Remote")
		desc = j.get("description", "")
#		desc = j.get("description_text", "")
		url = j.get("url", "")
		job_id = hashlib.md5(f"{company}{title}{location}".encode()).hexdigest()
#		job_id = hashlib.md5(f"{company}{title}".encode()).hexdigest()
		jobs.append({
			"id": job_id,
			"title": title,
			"company": company,
			"location": location,
			"description": desc,
			"url": url,
			"posted_date": datetime.utcnow().isoformat()
		})
	return jobs
