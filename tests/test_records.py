from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_crud_lifecycle():
    # 1. 测试新建 (POST)
    response = client.post("/record/create", json={
        "amount": 100.5,
        "category": "测试",
        "note": "自动化测试",
        "date": "2026-10-29"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["amount"] == 100.5

    # 拿到新建的 id
    record_id = data["id"]

    # 2. 测试查询列表 (GET)
    # TODO: 用 client.get 请求 "/records"
    # TODO: 断言状态码是 200
    # TODO: 断言列表里包含刚才的 record_id
def test_crud_lifecycle2():
    response = client.get("/record/create", )
    # 3. 测试更新 (PUT)
    # TODO: 用 client.put 请求 f"/records/{record_id}"
    # TODO: 发送新的金额 {"amount": 200.0, "category": "修改", "date": "2026-10-29"}
    # TODO: 断言响应状态码 200，且金额变成 200.0

    # 4. 测试删除 (DELETE)
    # TODO: 用 client.delete 请求 f"/records/{record_id}"
    # TODO: 断言状态码 200

    # 5. 再次查询，确认真的删了 (GET)
    # TODO: 再次请求列表
    # TODO: 断言列表里不存在刚才的 record_id