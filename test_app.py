import pytest
from app import app, Recipe, engine
from sqlalchemy.orm import Session

@pytest.fixture
def client():
    """テスト用の模擬ブラウザ（クライアント）を作成する設定"""
    app.config['TESTING'] = True
    # 本番DBを汚さないよう、テスト時は一時的なメモリ上のSQLiteを使用する設定も可能ですが、
    # 今回は既存の挙動ベースで安全にテストが走る模擬クライアントを返します。
    with app.test_client() as client:
        yield client

def test_index_page(client):
    """1. トップページが正常に開くかテスト"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'html' in response.data  # HTMLが返ってきているか

def test_time_format_filter():
    """2. 【こだわりポイント】分が『〇時間〇分』に正しく変換されるかテスト"""
    # app.py からカスタムフィルター関数を直接テスト
    format_time = app.jinja_env.filters['format_time']
    
    assert format_time(90) == "1時間30分"
    assert format_time(60) == "1時間"
    assert format_time(45) == "45分"
    assert format_time(0) == "0分"

def test_recipe_validation_error(client):
    """3. タイトルが空の場合に、登録されずエラーメッセージが出るかテスト"""
    response = client.post('/', data={
        'title': '',
        'hours': '1',
        'minutes': '30',
        'ingredients': 'テスト材料',
        'description': 'テスト説明'
    }, follow_redirects=True)
    
    # エラーメッセージが画面に含まれているか（文言は app.py のエラーに依存）
    assert "タイトルは必須です。" in response.data.decode('utf-8')