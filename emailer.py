import smtplib
from dotenv import load_dotenv
from email.message import EmailMessage
from openai import OpenAI
import os

load_dotenv()

#openai.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_email(jobs):
	prompt = f"""
Create a concise daily job digest email.
For each job include title, company, location, why it fits, and apply link.

Jobs:
{jobs}
"""
#	resp = openai.ChatCompletion.create(
	response = client.chat.completions.create(
		model="gpt-4o-mini",
		messages=[{"role": "user", "content": prompt}],
		temperature=0.3
	)
	return response.choices[0].message.content


def send_email(body, sender, recipient):
	msg = EmailMessage()
	msg.set_content(body, subtype="html")
	msg["Subject"] = "Daily AI-Curated Job Matches"
	msg["From"] = sender
	msg["To"] = recipient

	with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
		server.login(os.getenv("GMAIL_USER"), os.getenv("GMAIL_APP_PASSWORD"))
		server.send_message(msg)
