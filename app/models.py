"""
model层面用于对前后端交流内容格式进行定义
实现格式校验，使用数据文档生成，代码提示等
用到pydantic数据校验

设计思路：基于前后端数据类型，需要校验的内容存在区别等原因
对前后端数据校验分设两个模型，分别进行处理和响应

前端接收验证内容应为数据库创建所需信息
后端应回应内容有id：创建后生成,数目,分类,备注,日期

"""
from pydantic import BaseModel, ConfigDict


# 接收前端发来的信息
class RecordCreate(BaseModel):
    """新建账目时，前端应该发送的内容有"""
    amount:float
    category:str
    note:str|None = None
    date:str



# 对前端信息进行响应
class RecordResponse(BaseModel):

    id:int
    amount:float
    category:str
    note:str|None = None
    date:str
