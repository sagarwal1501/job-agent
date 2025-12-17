from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#openai.api_key = os.getenv("OPENAI_API_KEY")


IDEAL_PROFILE = """
Product Manager
Principal or Senior Product Manager role
Strong AI / ML exposure
Platform or data products
Strategic ownership
"""


def score_job(job):
	prompt = f"""
Score this job from 0 to 1 based on fit.
Return ONLY a number.

Ideal profile:
{IDEAL_PROFILE}

Job:
Title: {job['title']}
Description: {job['description']}
"""
#	resp = openai.ChatCompletion.create(
	response = client.chat.completions.create(
		model="gpt-4o-mini",
		messages=[{"role": "user", "content": prompt}],
		temperature=0
	)
	return float(response.choices[0].message.content.strip())
