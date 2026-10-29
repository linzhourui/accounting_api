# 这是一份工作流训练项目，目标为创建一个实现对本地数据库实现访问，调取的记账api

---

## 本项目数据建模如下：
### 1.id 整数
### 2.amout 小数
### 3.category 字符串
### 4.note 字符串 ——备注
### 5.date 日期  ——发生日期

## 项目预设目录（由ai生成）
    accounting/
    ├── .venv/
    ├── .gitignore
    ├── README.md
    ├── requirements.txt
    ├── app/
    │   ├── __init__.py
    │   ├── main.py          ← FastAPI 入口
    │   ├── models.py        ← Pydantic 模型（请求/响应）
    │   ├── database.py      ← 数据库连接
    │   └── routes.py        ← 路由
    └── tests/
        ├── __init__.py
        └── test_records.py



## 接下来对上述内容进行记述,数据库实现方法为sql。<br>以下对sql表格的性质与python中面向sql数据格式生成的机制进行介绍。
## 这是一份根据上述需求编写的sql数据表生成
    CREATE TABLE records (
        id       INTEGER PRIMARY KEY AUTOINCREMENT,
        amount   REAL NOT NULL,
        category TEXT NOT NULL,
        note     TEXT,
        date     TEXT NOT NULL
    );
## 对上述内容进行介绍

---
## id INTEGER PRIMARY KEY AUTOINCREMENT
### id 唯一、自动递增、每创建一个，id自动加1

---
## amount   REAL NOT NULL
### 数目，类型为实数，限定非空，必填

---
## category TEXT NOT NULL
### 类型，内容类型为文本，限定非空，必填

---
## note     TEXT
### 备注：内容为文本（非必填）

---
## date     TEXT NOT NULL
### 日期，类型为文本，必填（必须项） 

---

## 基于RESTful的设计思路：用URL表示资源,用HTTP方法表示操作
## 功能实现

| 操作    | 请求方式       | 接口url              |
|-------|------------|--------------------|
| 加一笔账  | `POST`     | ` /records`        |
| 查账    | `GET`      | ` /records`        |
| 查一笔账  | `GET `     | ` /records/{id}`   |
| 改一笔账  | `PUT `     | `/records/{id}`    |
| 删除一笔账 | `DELETE`   | `/records/{id}`    |

对于掌握一定python代码能力，但对sql方面领域保有兴趣的朋友可以尝试一下。
项目基于ai指导编写，<s>如果出现明显的不协调都是大肥鱼的错,千万不要找作者</s>


