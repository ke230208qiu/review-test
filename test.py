print("Hello World")
import sqlite3
import hashlib
import requests
import os

# 安全问题：硬编码密码
DB_PASSWORD = "admin123"
API_KEY = "sk-1234567890abcdef"

def getUserData(userId):
    # 安全问题：SQL 注入
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE id = " + userId
    result = conn.execute(query).fetchall()
    conn.close()
    return result

def get_all_users():
    # 性能问题：循环内逐条查询数据库（N+1 问题）
    ids = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    users = []
    for id in ids:
        conn = sqlite3.connect("users.db")
        user = conn.execute(f"SELECT * FROM users WHERE id = {id}").fetchone()
        users.append(user)
        conn.close()
    return users

def process_data(data_list):
    # 风格问题：变量名 a、b 不表意，无 docstring
    # 性能问题：list 当 set 用
    a = []
    for x in data_list:
        if x not in a:
            a.append(x)
    b = 0
    for x in a:
        b = b + x
    return b / len(a)

def fetch_secret(url):
    # 安全问题：不验证 SSL 证书
    resp = requests.get(url, verify=False, headers={"Authorization": f"Bearer {API_KEY}"})
    return resp.json()
