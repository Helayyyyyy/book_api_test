from common.base_request import get,post,put,delete

def test_get_books():
    """测试：查图书列表"""
    response = get("/books")
    assert response.status_code ==200
    books = response.json() #拿到返回的图书列表
    assert len(books) ==3 #初始有3本书
    print (f"\n查到{len(books)}本书")

def test_craete_book(token):
    #测试：新增图书，带token
    #格式规定，Bearer和token之间必须有一个空格
    headers ={"Authorization":"Bearer " + token}
    body ={"title":"测试书","author":"测试作者","stock":10}
    response = post("/books",body=body,headers=headers)
    assert response.status_code==201
    assert response.json()["title"]=="测试书"
    assert response.json()["author"]=="测试作者"
    assert response.json()["stock"]==10
    #单引号和双引号作用一直，但不能重复出现同一个引号
    print(f"\n新增成功，新书id是{response.json()['id']}")


def test_get_book_detail():
    #测试：查1号书详情
    response = get("/books/1")
    assert response.status_code==200
    book =response.json()
    assert book["title"]=="三体"
    print(f"\n查到书名：{book['title']}")


def test_update_book(token):
    #测试：修改1号书
    headers ={"Authorization":"Bearer " + token}
    body ={"title":"三体（修订版）"}
    response = put("/books/1",body=body,headers=headers)
    assert response.status_code ==200
    assert response.json()["title"] =="三体（修订版）"
    print(f"\n修改后书名：{response.json()['title']}")

def test_delete_book(token):
    #测试：新增一本书，删掉，验证真删了
    headers ={"Authorization":"Bearer "+token}

    #1.先新增一本书，拿到它的id
    body ={"title":"待删除的书","author":"李四","stock":2}
    create_resp=post("/books",body=body,headers=headers)
    assert create_resp.status_code ==201
    book_id =create_resp.json()["id"] #取id

    #2.用这个id删它
    delete_resp =delete(f"/books/{book_id}",headers=headers)
    assert delete_resp.status_code ==200

    #3.再查，应该404，已经删了
    get_resp =get(f"/books/{book_id}")
    assert get_resp.status_code ==404
    print(f"\n删掉了id={book_id}的书")


def test_borrow_book(token):
    #测试：借书，库存减1
    headers ={"Authorization":"Bearer "+token}

    #先查2号书借之前的库存
    before =get("/books/2").json()["stock"]

    #借一次
    borrow_resp =post("/books/2/borrow",headers=headers)
    assert borrow_resp.status_code ==200
    assert borrow_resp.json()["stock"] ==before-1

    print(f"\n借之前库存{before},借之后库存{borrow_resp.json()['stock']}")


def test_return_book(token):
    #测试：还书，库存加 1
    headers ={"Authorization":"Bearer "+token}

    #先查2号书之前的库存
    before =get("/books/2").json()["stock"]

    #还一次
    return_resp=post("/books/2/return",headers=headers)
    assert return_resp.status_code ==200
    assert return_resp.json()["stock"] ==before+1

    print(f"\n还之前库存{before},还之后库存:{return_resp.json()['stock']}")

def test_book_full_flow(token):
    #测试：新增-查-改-借-删，一条完整的业务流程
    headers ={"Authorization":"Bearer "+token}

    #1.新增一本书，拿到id
    body ={"title":"流程测试书","author":"张三","stock":3}
    create_resp1 =post("/books",body=body,headers=headers)
    assert create_resp1.status_code ==201
    book_id =create_resp1.json()["id"]

    #2.用id查书本详情，确认新增成功
    get_resp1 =get(f"/books/{book_id}")
    assert get_resp1.status_code ==200
    assert get_resp1.json()["title"] =="流程测试书"

    #3.用id改书名
    put_resp1 =put(f"/books/{book_id}",body={"title":"流程测试书（修改版）"},headers=headers)
    assert put_resp1.status_code ==200
    assert put_resp1.json()["title"] =="流程测试书（修改版）"

    #4.用id借一次，库存减1
    before =get(f"/books/{book_id}").json()['stock']
    borrow_resp1 =post(f"/books/{book_id}/borrow",headers=headers)
    assert borrow_resp1.status_code ==200
    assert borrow_resp1.json()["stock"] ==before -1

    #5.用id还书
    return_resp1=post(f"/books/{book_id}/return",headers=headers)
    assert return_resp1.status_code ==200
    assert return_resp1.json()["stock"] == before

    #6.用id删书
    delete_resp1 =delete(f"/books/{book_id}",headers=headers)
    assert delete_resp1.status_code ==200

    #6.再查，应该404，删掉了
    assert get(f"/books/{book_id}").status_code ==404

    print(f"\n完整流程跑通，新增id={book_id}-查-改-借-还-删")


     
