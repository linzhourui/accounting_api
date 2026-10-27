"""
主控文件，main文件用于

"""
from fastapi import FastAPI
from app.database import init_db
from app.routes import router

# 1. 实例化 FastAPI，fastapi默认在main文件启动
app = FastAPI(title="记账 API")

# 2. 启动时自动建表
init_db()

# 3. 挂载路由，
app.include_router(router)

