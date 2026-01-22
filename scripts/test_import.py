import traceback
try:
    from fastapi.testclient import TestClient
    print('IMPORT_OK')
except Exception as e:
    traceback.print_exc()
    print('IMPORT_FAILED')
