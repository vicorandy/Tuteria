import os
import sys
from unittest.mock import MagicMock, patch

# Ensure we can import from the current directory
sys.path.append(os.getcwd())

def test_integration_flow():
    print("--- Testing Integration Flow ---")
    
    # Mocking a User and Lead for the test context
    class MockObject:
        def __init__(self, **kwargs):
            for k, v in kwargs.items():
                setattr(self, k, v)

    mock_user = MockObject(email="test@user.com", name="John Doe")
    mock_lead = MockObject(user=MockObject(name="Jane Referrer"), course=MockObject(name="Data Science 101"))

    # Test Staging Environment
    print("\n[Test 1] Environment: Staging")
    os.environ["APP_ENVIRONMENT"] = "staging"
    
    # We must reload settings and utility because of the module-level environment check
    if 'mock_settings' in sys.modules: del sys.modules['mock_settings']
    if 'utils.integrations' in sys.modules: del sys.modules['utils.integrations']
    
    from utils.integrations import send_referral_followup
    import mock_settings as settings
    
    print(f"Target URL: {settings.WORKFLOW_WEBHOOK_URL}")
    
    with patch('requests.post') as mock_post:
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {"status": "success", "id": "wf_123"}
        
        result = send_referral_followup(mock_user, mock_lead, "USD", 50)
        
        # Verify the call
        args, kwargs = mock_post.call_args
        payload = kwargs['json']
        
        print(f"Result: {result}")
        print(f"Payload dispatched to: {args[0]}")
        print(f"Metadata Env: {payload['metadata']['environment']}")
        assert payload['metadata']['environment'] == "staging"
        assert args[0] == "https://automation.medbuddy.com/webhook/staging-notifications"

    # Test Production Environment
    print("\n[Test 2] Environment: Production")
    os.environ["APP_ENVIRONMENT"] = "production"
    
    if 'mock_settings' in sys.modules: del sys.modules['mock_settings']
    if 'utils.integrations' in sys.modules: del sys.modules['utils.integrations']
    
    from utils.integrations import send_referral_followup
    import mock_settings as settings
    
    print(f"Target URL: {settings.WORKFLOW_WEBHOOK_URL}")
    
    with patch('requests.post') as mock_post:
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {"status": "success", "id": "wf_456"}
        
        result = send_referral_followup(mock_user, mock_lead, "USD", 50)
        
        args, kwargs = mock_post.call_args
        payload = kwargs['json']
        
        print(f"Result: {result}")
        print(f"Payload dispatched to: {args[0]}")
        print(f"Metadata Env: {payload['metadata']['environment']}")
        assert payload['metadata']['environment'] == "production"
        assert args[0] == "https://automation.medbuddy.com/webhook/prod-notifications"

    print("\n--- All tests passed! ---")

if __name__ == "__main__":
    test_integration_flow()
