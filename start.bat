@echo off
REM 啟動腳本 (Windows)

echo 繁體中文轉簡體中文文件轉換器
echo ================================

REM 檢查 Python 是否安裝
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 未找到 Python，請先安裝 Python 3.7 或更高版本
    pause
    exit /b 1
)

REM 檢查依賴是否安裝
echo 檢查依賴庫...
python -c "import PyQt5" >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 缺少 PyQt5，正在安裝依賴...
    python install.py
    if %errorlevel% neq 0 (
        echo ❌ 依賴安裝失敗
        pause
        exit /b 1
    )
)

REM 啟動應用程式
echo 🚀 啟動應用程式...
python main.py

pause

