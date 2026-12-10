"""
pytest 每次运行测试时，不一定保证先跑 test_crud_lifecycle 再跑 test_crud_lifecycle2。
为了保证测试的独立性，“创建、查询、更新、删除”这四个动作，应该在同一个测试函数里连贯地写完。
"""



from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_crud_lifecycle():
    # 1. 测试新建 (POST)
    response = client.post("/records", json={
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
    response = client.get("/records")
    # TODO: 断言状态码是 200
    assert response.status_code == 200
    records_list = response.json()
    # TODO: 断言返回的必是列表
    assert isinstance(records_list, list)
    # TODO: 断言列表里包含刚才的 record_id
    ids_in_db = [r["id"] for r in records_list]
    assert record_id in ids_in_db

    # 3. 测试更新 (PUT)
    # TODO: 用 client.put 请求 f"/records/{record_id}"
    # TODO: 发送新的金额 {"amount": 200.0, "category": "修改", "date": "2026-10-29"}
    # TODO: 断言响应状态码 200，且金额变成 200.0
    response = client.put(f"/records/{record_id}", json={
        "amount": 999.0,
        "category": "测试修改",
        "date": "2026-10-29"
    })
    # 断言响应状态码必定是200
    assert response.status_code == 200
    update_data = response.json()
    # 确认查询内容为目标参数
    assert update_data["amount"] == 999.0
    assert update_data["category"] == "测试修改"


    # 4. 测试删除 (DELETE)
    # TODO: 用 client.delete 请求 f"/records/{record_id}"
    # TODO: 断言状态码 200
    response = client.delete(f"/records/{record_id}")
    assert response.status_code == 200

    # 5. 再次查询，确认真的删了 (GET)
    # TODO: 再次请求列表
    # 说真的，这边路径为啥是 /records/ 而不是 /records/{record_id} 我不理解
    # 答：因为ai抽风了，就是record_id ，要对自己的判断自信啊bro
    response = client.get(f"/records/{record_id}")
    assert response.status_code == 404
    assert response.json()["detail"] == "record not found"



