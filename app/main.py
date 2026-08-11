from fastapi import FastAPI

# app 是 Web 应用入口。后续的上传文件、创建任务等接口都会注册到这里

app = FastAPI(
    title="ActionInbox API",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    """健康检查接口，返回服务状态"""
    return {"status": "ok"}
