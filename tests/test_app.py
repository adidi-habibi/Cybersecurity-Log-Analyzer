from analyzer import analyze
from pathlib import Path
from app import app

def test_demo():
    events, rejected = analyze((Path(__file__).resolve().parents[1]/'sample_logs/demo.log').read_text())
    assert len(events)==8 and rejected==0
    assert sum(e['severity']=='High' for e in events)==2

def test_invalid():
    assert analyze('bad line') == ([],1)

def test_dashboard():
    assert app.test_client().get('/').status_code == 200

def test_export():
    response=app.test_client().post('/',data={'logs':'2026-12-13T10:00:00 FAIL demo 192.0.2.1','export':'1'})
    assert response.status_code==200 and b'Failed login' in response.data
