import subprocess
from jobs import Job

def send_job_alert(job: Job) -> None:
    
    title = f"New Job: {job.title}"
    message = f"Company: {job.company}\nLink: {job.url}"
    
    try:
        
        subprocess.run(["notify-send", title, message], check=True)
        print(f"Alert sent for: {job.title}")
    except Exception as e:
        print(f"Failed to send desktop alert: {e}")
