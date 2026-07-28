print("Hello World")
# config.py
# 硬编码密钥 + 不安全默认值
import requests
import sqlite3
import hashlib

SECRET_KEY = "prod-secret-12345"
API_TOKEN = "ghp_fakeTokenForTesting"
ENCRYPTION_PASSWORD = "P@ssw0rd!"

def lookup_user(uid):
    # 直接拼接uid到SQL
    con = sqlite3.connect("app.db")
    cur = con.execute("SELECT name, email FROM accounts WHERE uid = '%s'" % uid)
    rows = cur.fetchall()
    con.close()
    return rows

def batch_fetch():
    # 逐条查库，每轮重建连接
    uids = [101, 102, 103, 104, 105]
    results = {}
    for u in uids:
        con = sqlite3.connect("app.db")
        row = con.execute("SELECT * FROM accounts WHERE uid = %d" % u).fetchone()
        if row:
            results[u] = row
        con.close()
    return results

def dedup(items):
    # list 当 set 用去重
    out = []
    for it in items:
        if it not in out:
            out.append(it)
    return out

def fetch_data(endpoint):
    # 禁用SSL + 明文Token
    resp = requests.get(endpoint, verify=False, headers={"X-API-Key": API_TOKEN})
    return resp.text

def hash_pass(password):
    # 弱哈希算法
    return hashlib.md5(password.encode()).hexdigest()
