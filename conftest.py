import pytest
from common.base_request import post

@pytest.fixture(scope="session")
def token():
    #登录拿token，整个测试过程只登录一次
    body ={"username":"admin","password":"123456"}
    response=post("/login",body=body)
    return response.json()["token"]