import json
import sys

try:
    from fastapi.testclient import TestClient
except Exception as e:
    print("TestClient unavailable. Please install dependencies: pip install -r requirements.txt")
    sys.exit(2)

from app.main import app

client = TestClient(app)

print("Calling /health...")
resp = client.get("/health")
print("Status code:", resp.status_code)
print(json.dumps(resp.json(), indent=2))

print('\nCalling /ask with a sample question...')
body = {"question": "How do I apply for the internship?", "threshold": 0.3}
resp = client.post("/ask", json=body)
print("Status code:", resp.status_code)
try:
    print(json.dumps(resp.json(), indent=2))
except Exception:
    print(resp.text)

# Attempt to run pytest if available
print('\nAttempting to run unit tests with pytest (if installed)...')
try:
    import pytest
    ret = pytest.main(["-q"])
    print(f"pytest exit code: {ret}")
except Exception:
    print("pytest not available. To run tests install pytest and run: pytest -q")
