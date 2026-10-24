"""
核心业务部分：主要负责接受请求，写sql，返回响应
承担对输入sql数据写解析，对目标数据库进行连接和注入
sqlite3和

"""
from fastapi import APIRouter,HTTPException
# app文件夹下model文件中编写的校验
from app.models import RecordCreate,RecordResponse
# 根据
from app.database import get_connection

router = APIRouter()

# 对请求post进行数据校验，并根据
@router.post("/record/create", response_model=RecordResponse)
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






