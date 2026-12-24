# book_api_test · 图书管理接口自动化测试

> 自建 Flask 图书接口服务 + pytest 自动化测试，覆盖鉴权、数据驱动、接口关联、日志和 allure 报告，一套完整的接口自动化实战项目。

## 技术栈

| 类别 | 技术 |
|------|------|
| 语言 | Python 3.13 |
| 接口服务 | Flask |
| 测试框架 | pytest |
| HTTP 请求 | requests |
| 数据驱动 | JSON / YAML |
| 测试报告 | allure |
| 日志 | logging |

## 功能特性

- ✅ **自建接口服务**：Flask 编写图书管理接口（登录 / 查 / 增 / 改 / 删 / 借书）
- ✅ **请求封装**：get / post / put / delete 统一封装，支持 headers 传 token
- ✅ **鉴权**：登录获取 token，`fixture + scope="session"` 一次登录、全程复用
- ✅ **数据驱动**：支持 JSON / YAML 两种数据源，加数据 = 加测试，代码不改
- ✅ **接口关联**：一个接口的返回（如 id）作为下一个接口的入参，串起"新增→查→改→借→删"完整业务流程
- ✅ **日志**：logging 记录每个请求的方法、地址和状态码，出问题可回放排查
- ✅ **报告**：allure 生成网页报告（含通过率、用例列表）

## 项目结构

```
book_api_test/
├── app.py                    # Flask 图书接口服务
├── conftest.py               # 公共 fixture（登录拿 token）
├── requirements.txt          # 依赖清单
├── config/
│   └── config.py             # 接口地址 BASE_URL
├── common/
│   └── base_request.py       # requests 封装 + 日志
├── testcases/
│   ├── test_books.py         # 增删改查借 + 完整业务流程
│   ├── test_data_driven.py   # 数据驱动（JSON）
│   └── test_data_driven_yaml.py  # 数据驱动（YAML）
├── data/
│   ├── books_data.json       # 测试数据（JSON）
│   └── books_data.yaml       # 测试数据（YAML）
└── reports/                  # 日志 + allure 报告
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动接口服务

```bash
python app.py
```

> 服务启动后监听 `http://127.0.0.1:5000`（保持该终端窗口运行，别关）。

### 3. 运行测试

新开一个终端：

```bash
# 跑全部测试
python -m pytest

# 跑单个测试文件
python -m pytest testcases/test_books.py -v -s
```

## 生成 allure 报告

```bash
# 第 1 步：跑测试，生成 allure 数据
python -m pytest --alluredir=reports/allure

# 第 2 步：把数据生成 HTML 报告
allure generate reports/allure -o reports/html --clean

# 第 3 步：浏览器打开报告
allure open reports/html
```

> 生成 allure 报告需要本机安装 Java 和 allure 命令行工具。

## 接口说明

登录账号：`admin` / `123456`

| 方法 | 地址 | 说明 | 需要 token |
|------|------|------|-----------|
| POST | /login | 登录获取 token | 否 |
| GET | /books | 查询图书列表 | 否 |
| GET | /books/{id} | 查询某本书详情 | 否 |
| POST | /books | 新增图书 | 是 |
| PUT | /books/{id} | 修改图书 | 是 |
| DELETE | /books/{id} | 删除图书 | 是 |
| POST | /books/{id}/borrow | 借书（库存 -1） | 是 |

## 接口地址配置

接口服务地址统一在 `config/config.py` 里配置：

```python
BASE_URL = "http://127.0.0.1:5000"
```

地址变了只改这一处，测试代码不用动。
