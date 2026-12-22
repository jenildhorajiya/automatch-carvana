import pytest
from engine import BY_ID, compare_tradeoffs, monthly_payment, search_inventory
from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_zero_interest_loan():
    assert monthly_payment(12000, 0, 0, 12) == 1000.0

def test_zero_principal():
    assert monthly_payment(12000, 15000, 9, 60) == 0.0

def test_payment_sample():
    assert monthly_payment(24000, 3000, 7.5, 60) == 420.80

def test_bad_loan_input():
    with pytest.raises(ValueError):
        monthly_payment(10000, -1, 7, 60)

def test_filters_never_relaxed():
    cars, total = search_inventory(max_price=25000, body='SUV', min_mpg=35, priority='fuel')
    assert total >= 2
    assert all(v['price'] <= 25000 and v['body'] == 'SUV' and v['mpg'] >= 35 for v in cars)

def test_no_matches_is_valid():
    cars, total = search_inventory(max_price=15000, body='SUV', min_mpg=60, priority='fuel')
    assert cars == [] and total == 0

def test_compare_rejects_unknown():
    with pytest.raises(ValueError):
        compare_tradeoffs(['VH-101', 'fake'], 'fuel')

def test_api_preview(monkeypatch):
    monkeypatch.delenv('OPENAI_API_KEY', raising=False)
    result = client.post('/api/analyze', json={'max_price': 25000, 'body': 'SUV', 'min_mpg': 35})
    assert result.status_code == 200
    data = result.json()
    assert data['mode'] == 'preview'
    assert 'not an AI-generated' in data['explanation']
    assert len(data['vehicles']) >= 2
    assert all(v['price'] <= 25000 for v in data['vehicles'])

def test_api_rejects_bad_body():
    result = client.post('/api/analyze', json={'body': 'Ferrari'})
    assert result.status_code == 422

def test_prompt_exposed_without_secrets():
    result = client.get('/api/prompt')
    assert result.status_code == 200
    assert 'TRUST BOUNDARIES' in result.json()['system_prompt']
