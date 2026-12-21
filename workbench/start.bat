@echo off
chcp 65001 >nul
title 听书工作台 · PDF → 有声书
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo [错误] 没找到 Python。请先安装 Python 3.9+（安装时勾选 "Add python.exe to PATH"）
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo 首次运行：正在创建虚拟环境...
  python -m venv .venv
)

call ".venv\Scripts\activate.bat"

echo 正在检查/安装依赖（清华镜像）...
python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple -q

echo.
echo 启动中，稍后浏览器会自动打开 http://127.0.0.1:7880
python app.py

pause