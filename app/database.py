"""
这一模块用于程序端链接数据库文件，实现创建（初始化），链接两个功能
init_db(),get_connection()
数据库工具库——sqlite3
以下列出三个本文件或将用到的三个属性：
连接     | 打开数据库文件 |
游标     | 执行SQL语句   |
SQL语句  | 就是字符串    |

流程：连接-执行SQL语句-提交-关闭连接
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "accounting.db"
# 本项目的数据库名为accounting.db,本数据库项目只需要一个数据库

def init_db():# 初始化
    conn = sqlite3.connect(DB_PATH)# 连接
    conn.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            amount   REAL NOT NULL,
            category TEXT NOT NULL,
            note     TEXT,
            date     TEXT NOT NULL
        )
    """)# 执行SQL语句
    conn.commit()# 提交
    conn.close()# 关闭


if __name__ == "__main__":
    init_db()
    print("数据库已初始化")



