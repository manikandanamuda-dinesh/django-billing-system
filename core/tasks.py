from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_invoice_email(customer_email, bill_details):
    subject = "Your Purchase Invoice"
    # For the interview, we will just send a simple text message
    message = f"Thank you for your purchase!\nTotal Amount: {bill_details}"
    send_mail(subject, message, 'noreply@billing.com', [customer_email])