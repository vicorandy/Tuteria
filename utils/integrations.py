import requests
import logging
from datetime import datetime
# In a real app, you would: from django.conf import settings
# For this demo, we import our mock_settings
import mock_settings as settings

logger = logging.getLogger(__name__)

def dispatch_to_workflow(action, payload):
    """
    Generic utility to dispatch actions to the company's automation workflow tool.
    Enforces technical decision to route all 3rd party integrations through workflows.
    """
    workflow_url = settings.WORKFLOW_WEBHOOK_URL
    
    # Enrich payload with environment metadata
    enriched_payload = {
        "metadata": {
            "action": action,
            "environment": settings.APP_ENVIRONMENT,
            "timestamp": datetime.utcnow().isoformat(),
            "source": "django-backend"
        },
        "data": payload
    }
    
    try:
        response = requests.post(workflow_url, json=enriched_payload, timeout=10)
        response.raise_for_status()
        
        # log success
        logger.info(f"Successfully dispatched {action} to workflow ({settings.APP_ENVIRONMENT})")
        return response.json()
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Failed to dispatch {action} to workflow: {str(e)}")
        # Handle re-queuing or alerting here if necessary
        return None

def send_referral_followup(user, lead, currency, referral_amount):
    """
    Specific wrapper for the referral followup email, 
    replacing the old post_to_cdn_postmark_service call.
    """
    payload = {
        "to": user.email,
        "from": "Medbuddy <info@medbuddyafrica.com>",
        "template": "medbuddy_referral_followup",
        "context": {
            "user_first_name": (user.name or "").split(" ")[0],
            "referred_user_name": lead.user.name,
            "course_name": lead.course.name,
            "currency": currency,
            "referral_value": referral_amount,
            "referral_tracking_page_url": f"{settings.WEBSITE_URL}/app/referrals",
            "recipient": user.email,
        }
    }
    
    return dispatch_to_workflow("send-mail", payload)
