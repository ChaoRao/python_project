"""FastAPI 应用入口：患者就诊信息后端服务。"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api import patients

app = FastAPI(title="患者就诊信息后端服务", version="1.0.0")

# 允许本机前端开发服务器跨域访问。
# Vite 在 5173 被占用时会自动切到 5174/5175，用正则放行本机所有端口，
# 避免每次换端口都要改这里的配置。
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1):\d+",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 超声图像静态资源：访问路径 /ultrasound/heart.svg 等
static_dir = Path(__file__).resolve().parent / "static" / "ultrasound"
app.mount("/ultrasound", StaticFiles(directory=static_dir), name="ultrasound")

app.include_router(patients.router)


@app.get("/", tags=["健康检查"])
def root():
    return {"message": "患者就诊信息后端服务已启动", "docs": "/docs"}
