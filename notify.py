"""Email the build + test result to the committer who triggered this build.

Pulls recipient from AUTHOR_EMAIL (Jenkins sets it from `git log -1 --format='%ae'`),
which comes from the commit itself — never hard-coded (per assignment Part-II).
"""
import os
import smtplib
import ssl
from email.message import EmailMessage

sender = 'umarshafqat502@gmail.com'
recipient = os.environ['AUTHOR_EMAIL']
author = os.environ.get('AUTHOR_NAME', '')
commit = os.environ.get('GIT_COMMIT', '')
build_result = os.environ.get('BUILD_RESULT', '?')
test_result = os.environ.get('TEST_RESULT', '?')
test_log = os.environ.get('TEST_LOG', '')
build_number = os.environ.get('BUILD_NUMBER', '?')

msg = EmailMessage()
msg['From'] = sender
msg['To'] = recipient
msg['Subject'] = f"CSC418 A3 Pipeline #{build_number} — build {build_result}, tests {test_result}"

body = (
    f"Hi {author or recipient},\n\n"
    f"Your push to the csc418-a3-webapp repository triggered the Jenkins pipeline.\n\n"
    f"Commit:  {commit}\n"
    f"Build:   {build_result}\n"
    f"Tests:   {test_result}\n\n"
    f"-- Selenium test output (tail) --\n{test_log}\n\n"
    f"-- Pipeline URL --\n{os.environ.get('BUILD_URL', '')}\n"
)
msg.set_content(body)

with smtplib.SMTP_SSL('smtp.gmail.com', 465,
                      context=ssl.create_default_context(), timeout=15) as smtp:
    smtp.login(sender, os.environ['GMAIL_APP_PASSWORD'])
    smtp.send_message(msg)

print(f"Email sent to {recipient}")
