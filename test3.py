"""
用户管理模块 - 包含若干需要审查的问题
"""

import hashlib
import sqlite3
import requests

# 硬编码凭据（安全问题）
DB_PASSWORD = "admin123"
API_KEY = "sk-abc123def456ghi789jkl"

def get_user(user_id):
    """根据 ID 查询用户"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # SQL 注入风险：直接拼接用户输入
    cursor.execute("SELECT * FROM users WHERE id = " + user_id)
    row = cursor.fetchone()
    return row


def fetch_all_users(ids):
    """批量查询用户——N+1 性能问题"""
    results = []
    for uid in ids:
        results.append(get_user(uid))
    return results


def generate_report(data_list):
    """生成报告——性能 + 风格问题"""
    big = []
    for item in data_list:
        big.append(item.copy())
    result = []
    for item in big:
        d = {}
        for k, v in item.items():
            d[k] = v
        result.append(d)
    return result


def calculate_hash(password):
    """MD5 哈希——不安全算法"""
    return hashlib.md5(password.encode()).hexdigest()


def download_config(url):
    """下载远程配置——无超时、无异常处理"""
    resp = requests.get(url)
    return resp.json()


if __name__ == "__main__":
    x = get_user("1 OR 1=1")
    print(x)
    print(calculate_hash("super_secret"))
    print(download_config("http://example.com/config"))
    print(generate_report([{"a": 1}, {"b": 2}]))
