# Python Backend Service

基于 FastAPI 的后端服务项目。

## 环境设置

### 1. 激活虚拟环境

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行服务

```bash
uvicorn main:app --reload
```

服务将在 `http://localhost:8000` 启动。

### 4. 查看 API 文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 5. 退出虚拟环境

```bash
deactivate
```

## API 端点

- `GET /` - 根路径
- `GET /health` - 健康检查
- `GET /api/hello/{name}` - 问候接口（路径参数）
- `GET /api/items?skip=0&limit=10` - 获取项目列表（查询参数）

## 开发

在虚拟环境激活后，你可以开始开发你的 Python 后端服务。
