"""
核心业务部分：主要负责接受请求，写sql，返回响应
承担对输入sql数据写解析，对目标数据库进行连接和注入
sqlite3和

"""
from typing import List

from fastapi import APIRouter,HTTPException
# app文件夹下model文件中编写的校验
from app.models import RecordCreate,RecordResponse
# 根据
from app.database import get_connection
# 将api路由注册到router对象下
router = APIRouter()

# 对请求post进行数据校验，并根据提交内容进行记录
@router.post("/records", response_model=RecordResponse)
def create_record(record: RecordCreate):
    conn = get_connection()# 校验通过后连接对应数据库
    try:
        """
        执行对数据库进行插入操作，将提交的提交请求进行处理(基于sql语言对数据库进行增加操作)
        """
        cursor = conn.execute(
            "INSERT INTO records (amount, category, note, date) VALUES (?, ?, ?, ?)",# 防止sql注入
            (record.amount, record.category, record.note, record.date)
        )
        # 返回结果为一个回执，调取lastrowid获取创建的最新id
        new_id = cursor.lastrowid
        conn.commit()# 提交

        return RecordResponse(
            id=new_id,
            amount=record.amount,
            category=record.category,
            note=record.note,
            date=record.date
        )
    except Exception as e:
        # 打包一个HTTPException的报错状态包给__前端__，返回内容str(e)
        # HTTPException提供status状态码，后跟详细内容
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        conn.close()
# 查询所有账目
@router.get("/records", response_model=List[RecordResponse])
def list_records():
    """查询所有账目"""
    conn = get_connection()
    try:
        # 1.执行查询
        cursor = conn.execute(
            "SELECT * FROM records ORDER BY amount DESC, id DESC",
        )
        # 2.对所有结果进行提取(fetch)
        rows = cursor.fetchall()

        # 3.直接返回，Fastapi会对返回 RecordResponse自动把
        return rows
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

# 对单条账目进行查询
@router.get("/records/{id}", response_model=RecordResponse)
def get_record(record_id: int):
    conn = get_connection()
    try:
        cursor = conn.execute(
            "SELECT * FROM records WHERE id = ?",
            (record_id,)
        )
        row = cursor.fetchone()# fetchone方法本身不检测对象是否存在
        if row is None:
            raise HTTPException(status_code=404, detail="record not found")
        return row

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

