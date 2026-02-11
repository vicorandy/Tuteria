import os

# Mock Settings for demonstration
CDN_SERVICE = "https://cdn.medbuddyafrica.com"
WEBSITE_URL = "https://medbuddyafrica.com"

# The environment can be 'production' or 'staging'
APP_ENVIRONMENT = os.getenv("APP_ENVIRONMENT", "staging")

# Workflow Webhook URLs
WORKFLOW_URLS = {
    "production": "https://automation.medbuddy.com/webhook/prod-notifications",
    "staging": "https://automation.medbuddy.com/webhook/staging-notifications",
}

WORKFLOW_WEBHOOK_URL = WORKFLOW_URLS.get(APP_ENVIRONMENT, WORKFLOW_URLS["staging"])
