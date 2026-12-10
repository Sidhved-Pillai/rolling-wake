# Rolling daily wake-up

Opens Rolling daily at 12:00 noon IST (06:30 UTC), with backup attempts at
12:10 PM and 12:20 PM IST (06:40 and 06:50 UTC), and clicks Streamlit's
public wake-up button if needed, and checks that the access-code login form
appears. It never signs in, receives credentials, or reads financial records.

Only this script, workflow and public app URL are published here. Rolling's
application source and database settings are not included.

Run manually from Actions → Wake Rolling at noon IST → Run workflow.
Failures appear in GitHub Actions; repository notification preferences control
email notifications. No screenshots, browser state or page contents are saved.

Standard GitHub-hosted runners in public repositories are free. Scheduled jobs
can be delayed or dropped by GitHub. After 60 days without repository activity,
GitHub disables public repository schedules; re-enable the workflow in Actions.
This is a daily best-effort wake-up, not an uptime guarantee. If Streamlit
changes its sleep screen, update the button locator in wake.py.
