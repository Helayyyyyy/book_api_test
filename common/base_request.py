# -*- coding:utf-8 -*-
import os
import logging
import requests
from config.config import BASE_URL

TIMEOUT=10

#配置日志
os.makedirs("reports",exist_ok=True) #自动建reports目录
logger =logging.getLogger("book_api_test") #建一个记录器
logger.setLevel(logging.INFO) #记INFO以上级别
handler =logging.FileHandler("reports/test.log",encoding="utf-8")  #写进文件
handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
logger.addHandler(handler)

def get(path,params=None,headers=None):
    url=BASE_URL+path
    response = requests.get(url,params=params,headers=headers,timeout=TIMEOUT)
    logger.info(f"GET{url} -> {response.status_code}")
    return response

def post(path,body=None,headers=None):
    url=BASE_URL+path
    response = requests.post(url,json=body,headers=headers,timeout=TIMEOUT)
    logger.info(f"POST{url} -> {response.status_code}")
    return response

def put(path,body=None,headers=None):
    url=BASE_URL+path
    response = requests.put(url,json=body,headers=headers,timeout=TIMEOUT)
    logger.info(f"PUT{url} -> {response.status_code}")
    return response

def delete(path,headers=None):
    url=BASE_URL+path
    response = requests.delete(url,headers=headers,timeout=TIMEOUT)
    logger.info(f"DELETE{url} -> {response.status_code}")
    return response


