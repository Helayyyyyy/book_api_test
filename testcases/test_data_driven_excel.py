from pathlib import Path
from openpyxl import load_workbook
import pytest
from common.base_request import post,delete

#读excel：第一行是表头，从第二行才是数据
data_path = Path(__file__).parent.parent /"data"/"books_data.xlsx"
wb = load_workbook(data_path) #打开工作簿
ws = wb.active #取第一个表

book_cases = []
for row in ws.iter_rows(min_row=2,values_only=True): #min_row=2 跳过表头
    book_cases.append({"title":row[0],"author":row[1],"stock":row[2]})


@pytest.mark.parametrize("case",book_cases)
def test_create_book_data_driven_excel(case,token):
    #excel 数据驱动新增图书，新增后删除清理
    headers = {"Authorization":"Bearer "+token}

    response = post("/books",body=case,headers=headers)
    assert response.status_code == 201
    assert response.json()["title"] == case["title"]

    book_id = response.json()["id"]
    delete(f"/books/{book_id}",headers=headers)

    print(f"\n用数据[{case['title']}]新增成功，已清理")