#!/bin/bash
# 啟動腳本 (Linux/macOS)

echo "繁體中文轉簡體中文文件轉換器"
echo "================================"

# 檢查 Python 是否安裝
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3，請先安裝 Python 3.7 或更高版本"
    exit 1
fi

# 檢查虛擬環境是否存在
if [ -d "venv" ]; then
    echo "🔧 使用虛擬環境..."
    source venv/bin/activate
    python main.py
else
    # 檢查依賴是否安裝
    echo "檢查依賴庫..."
    python3 -c "import PyQt5" 2>/dev/null
    if [ $? -ne 0 ]; then
        echo "❌ 缺少 PyQt5，正在安裝依賴..."
        python3 install.py
        if [ $? -ne 0 ]; then
            echo "❌ 依賴安裝失敗"
            exit 1
        fi
        
        # 如果創建了虛擬環境，使用它
        if [ -d "venv" ]; then
            echo "🔧 使用新創建的虛擬環境..."
            source venv/bin/activate
        fi
    fi
    
    # 啟動應用程式
    echo "🚀 啟動應用程式..."
    python3 main.py
fi
