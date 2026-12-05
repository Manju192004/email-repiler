# email-repiler

## Run the email replier

From the project directory:

```bash
cd email_replier
python3 -m pip install -r requirements.txt
python3 main.py
```

Set `GEMINI_API_KEY` in `email_replier/.env` before running. The app reads
instructions from `SKILL.md`, processes emails in `emails.json`, displays each
generated draft, and saves the results to `replies.json`. It does not send
emails.