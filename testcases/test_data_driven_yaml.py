from pathlib import Path
import yaml
import pytest
from common.base_request import post,delete

#读数据文件：把json文字变成python列表
data_path =Path(__file__).parent.parent /"data"/"books_data.yaml"
with open(data_path,encoding="utf-8") as f:
    book_cases =yaml.safe_load(f)

@pytest.mark.parametrize("case",book_cases)
def test_create_book_data_driven(case,token):
    #数据驱动：新增图书，每条数据新增后删除
    headers ={"Authorization":"Bearer "+token}

    #1.用这组数据新增一本书
    response =post("/books",body=case,headers=headers)
    assert response.status_code ==201
    assert response.json()["title"] ==case["title"]

    #2.清理：删掉新增的，保持数据不变
    book_id =response.json()["id"]
    delete(f"/books/{book_id}",headers=headers)

    print(f"\n用数据[{case['title']}]新增成功，已清理")