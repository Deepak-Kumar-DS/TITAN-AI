from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health(): assert client.get('/health').json()['status']=='ok'
def test_summary_shape():
 d=client.get('/api/summary').json(); assert d['transactions']>0 and 'fraud_rate' in d
