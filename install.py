#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安裝腳本
自動安裝所有必要的依賴庫
"""

import subprocess
import sys
import os


def install_requirements():
    """安裝 requirements.txt 中的依賴"""
    try:
        print("正在安裝依賴庫...")
        
        # 嘗試直接安裝
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ 依賴庫安裝完成！")
            return True
        except subprocess.CalledProcessError:
            print("⚠️  直接安裝失敗，嘗試使用虛擬環境...")
            
            # 創建虛擬環境
            if not os.path.exists("venv"):
                print("創建虛擬環境...")
                subprocess.check_call([sys.executable, "-m", "venv", "venv"])
            
            # 在虛擬環境中安裝
            if os.name == 'nt':  # Windows
                pip_path = os.path.join("venv", "Scripts", "pip")
            else:  # Unix/Linux/macOS
                pip_path = os.path.join("venv", "bin", "pip")
            
            subprocess.check_call([pip_path, "install", "-r", "requirements.txt"])
            print("✅ 虛擬環境中依賴庫安裝完成！")
            print("💡 請使用以下命令啟動應用程式：")
            if os.name == 'nt':
                print("   venv\\Scripts\\python main.py")
            else:
                print("   source venv/bin/activate && python main.py")
            return True
            
    except subprocess.CalledProcessError as e:
        print(f"❌ 安裝失敗：{e}")
        return False


def check_python_version():
    """檢查 Python 版本"""
    if sys.version_info < (3, 7):
        print("❌ 需要 Python 3.7 或更高版本")
        print(f"當前版本：{sys.version}")
        return False
    else:
        print(f"✅ Python 版本檢查通過：{sys.version}")
        return True


def main():
    """主函數"""
    print("繁體中文轉簡體中文文件轉換器 - 安裝腳本")
    print("=" * 50)
    
    # 檢查 Python 版本
    if not check_python_version():
        sys.exit(1)
    
    # 檢查 requirements.txt 是否存在
    if not os.path.exists("requirements.txt"):
        print("❌ 找不到 requirements.txt 文件")
        sys.exit(1)
    
    # 安裝依賴
    if install_requirements():
        print("\n🎉 安裝完成！")
        print("現在可以運行：python main.py")
    else:
        print("\n❌ 安裝失敗，請檢查錯誤信息")
        sys.exit(1)


if __name__ == "__main__":
    main()
