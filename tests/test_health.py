from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check_returns_ok():
    """健康检查接口应返回 200 和明确的 JSON 状态。"""
    response = client.get("/health")

    # 第一个断言检查 HTTP 请求是否成功。
    assert response.status_code == 200

    # 第二个断言检查返回的数据是否符合约定。
    assert response.json() == {"status": "ok"}