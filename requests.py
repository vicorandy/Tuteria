class Response:
    def __init__(self, status_code, json_data):
        self.status_code = status_code
        self._json_data = json_data
    
    def json(self):
        return self._json_data
    
    def raise_for_status(self):
        if self.status_code >= 400:
            raise Exception(f"HTTP Error {self.status_code}")

def post(url, json=None, **kwargs):
    # This is a stub that will be patched in tests
    return Response(200, {})

class exceptions:
    class RequestException(Exception):
        pass
