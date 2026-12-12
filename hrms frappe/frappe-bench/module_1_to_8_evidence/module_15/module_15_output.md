# Module 15 (Lab 15: Queue Truth Drill) Output

- **Module:** Module 15 (Lab 15)
- **Site:** site1.local
- **Sendmail Result:** OutgoingEmailError ("Please setup default outgoing Email Account from Tools > Email Account")
- **retry_sending_emails() Condition (queue.py:196-215):** status="Sending" with (now_datetime() - modified) > timedelta(minutes=15) and email_queue.retry < get_email_retry_limit()
- **Evidence Log:** module_1_to_8_evidence/module_15/01_lab15_run.txt
- **Status:** Completed
