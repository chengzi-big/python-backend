from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Python Backend API",
    description="一个基于 FastAPI 的后端服务",
    version="1.0.0"
)


@app.get("/")
async def root():
    """根路径"""
    return {"message": "欢迎使用 FastAPI 后端服务！"}


@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy"}


@app.get("/api/hello/{name}")
async def hello(name: str):
    """带路径参数的示例"""
    return {"message": f"你好, {name}!"}


@app.get("/api/items")
async def get_items(skip: int = 0, limit: int = 10):
    """带查询参数的示例"""
    return {
        "skip": skip,
        "limit": limit,
        "items": [f"item_{i}" for i in range(skip, skip + limit)]
    }


print("Hello, master!")

