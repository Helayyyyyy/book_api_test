# -*- coding: utf-8 -*-
"""
图书管理接口服务（Flask）
作用：给你自己提供"真实接口"，用来练 pytest 自动化测试。

怎么跑：
    pip install flask
    python app.py
起来后，接口地址就是 http://127.0.0.1:5000
"""
from flask import Flask, request, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False  # 让中文直接显示，不转成 \uXXXX 代码

# ---------- 数据（内存存储，重启服务就恢复初始） ----------
books = [
    {"id": 1, "title": "三体", "author": "刘慈欣", "stock": 5},
    {"id": 2, "title": "活着", "author": "余华", "stock": 3},
    {"id": 3, "title": "百年孤独", "author": "马尔克斯", "stock": 0},
]
next_id = 4  # 下一个新书的 id

# ---------- 登录账号（写死的，专门练鉴权用） ----------
USERNAME = "admin"
PASSWORD = "123456"
TOKEN = "abc123token"  # 登录成功后返回的 token


# ---------- 辅助函数：检查 token ----------
def check_token():
    """检查请求头里的 token 对不对（支持 "Bearer xxx" 格式）"""
    auth = request.headers.get("Authorization", "")
    token = auth.replace("Bearer ", "").strip()
    return token == TOKEN


# ---------- ① 登录 ----------
@app.route("/login", methods=["POST"])
def login():
    """登录：账号密码对了，就返回 token"""
    data = request.get_json()
    if data["username"] == USERNAME and data["password"] == PASSWORD:
        return jsonify({"token": TOKEN}), 200
    return jsonify({"error": "用户名或密码错误"}), 401


# ---------- ② 查图书列表（不需要登录） ----------
@app.route("/books", methods=["GET"])
def get_books():
    """查全部图书"""
    return jsonify(books), 200


# ---------- ③ 查某本书详情（不需要登录） ----------
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    """按 id 查一本书，查不到返回 404"""
    for b in books:
        if b["id"] == book_id:
            return jsonify(b), 200
    return jsonify({"error": "书不存在"}), 404


# ---------- ④ 新增图书（要 token） ----------
@app.route("/books", methods=["POST"])
def create_book():
    """新增一本书，成功返回 201 + 新书"""
    if not check_token():
        return jsonify({"error": "未登录或 token 无效"}), 401
    global next_id
    data = request.get_json()
    book = {
        "id": next_id,
        "title": data["title"],
        "author": data["author"],
        "stock": data.get("stock", 0),  # 库存没传就默认 0
    }
    next_id += 1
    books.append(book)
    return jsonify(book), 201


# ---------- ⑤ 修改图书（要 token） ----------
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    """改一本书的 title / author / stock"""
    if not check_token():
        return jsonify({"error": "未登录或 token 无效"}), 401
    data = request.get_json()
    for b in books:
        if b["id"] == book_id:
            b["title"] = data.get("title", b["title"])
            b["author"] = data.get("author", b["author"])
            b["stock"] = data.get("stock", b["stock"])
            return jsonify(b), 200
    return jsonify({"error": "书不存在"}), 404


# ---------- ⑥ 删除图书（要 token） ----------
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    """删一本书"""
    if not check_token():
        return jsonify({"error": "未登录或 token 无效"}), 401
    for b in books:
        if b["id"] == book_id:
            books.remove(b)
            return jsonify({"message": "删除成功"}), 200
    return jsonify({"error": "书不存在"}), 404


# ---------- ⑦ 借书（要 token） ----------
@app.route("/books/<int:book_id>/borrow", methods=["POST"])
def borrow_book(book_id):
    """借书：库存减 1，没库存返回 400"""
    if not check_token():
        return jsonify({"error": "未登录或 token 无效"}), 401
    for b in books:
        if b["id"] == book_id:
            if b["stock"] <= 0:
                return jsonify({"error": "库存不足"}), 400
            b["stock"] -= 1
            return jsonify(b), 200
    return jsonify({"error": "书不存在"}), 404

# ---------- ⑦ 还书（要 token） ----------
@app.route("/books/<int:book_id>/return", methods=["POST"])
def return_book(book_id):
    """还书：库存加 1"""
    if not check_token():
        return jsonify({"error": "未登录或 token 无效"}), 401
    for b in books:
        if b["id"] == book_id:
            b["stock"] += 1
            return jsonify(b), 200
    return jsonify({"error": "书不存在"}), 404



if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
