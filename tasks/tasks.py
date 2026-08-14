import time
from celery import shared_task


@shared_task
def send_welcome_email(email):
    print(f"Sending welcome email to {email}...")
    time.sleep(5) # simulate email sending delay
    print(f"Email sent to {email}!")
    return f"Email sent to {email}"