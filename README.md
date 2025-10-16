# 剪繁體中文轉換器 | ZH2CN Document Converter

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-green.svg)](https://pypi.org/project/PyQt5/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](https://github.com)

A cross-platform PyQt5 application for converting Traditional Chinese documents to Simplified Chinese (and vice versa) while preserving all formatting and fonts. Supports TXT, DOCX, XLSX, PPTX, DOC, XLS, PPT formats.

一個跨平台的 PyQt5 應用程式，用於將繁體中文文件轉換為簡體中文（或反之），同時完全保持格式和字體。支援 TXT、DOCX、XLSX、PPTX、DOC、XLS、PPT 格式。

## ✨ Features | 功能特色

### 🎯 Core Features | 核心功能
- **Cross-platform Support | 跨平台支援**: Windows, macOS, Linux
- **Bidirectional Conversion | 雙向轉換**: Traditional ↔ Simplified Chinese
- **Format Preservation | 格式保持**: Complete preservation of document structure and formatting
- **Font Consistency | 字體一致性**: Perfect preservation of fonts, sizes, styles, and colors
- **Smart Features | 智能功能**: Preview, smart naming, user preferences learning

### 📁 Supported Formats | 支援格式

| Format | Support Level | Description |
|--------|---------------|-------------|
| **TXT** | ✅ Full | Plain text files |
| **DOCX** | ✅ Full | Modern Word documents with complete formatting |
| **XLSX** | ✅ Full | Modern Excel spreadsheets with formulas and formatting |
| **PPTX** | ✅ Full | Modern PowerPoint presentations with layouts and animations |
| **DOC** | ⚠️ Limited | Legacy Word documents (converted to TXT) |
| **XLS** | ✅ Full | Legacy Excel spreadsheets with formatting |
| **PPT** | ⚠️ Limited | Legacy PowerPoint presentations (converted to TXT) |

### 🎨 Format Preservation | 格式保持功能

- **DOCX**: Complete preservation of paragraphs, tables, headers, footers, styles
- **XLSX**: Complete preservation of worksheets, cell formatting, formulas
- **PPTX**: Complete preservation of slide layouts, text boxes, tables, animations
- **Smart Conversion**: Only text content is converted, all formatting and structure remain intact

### 🔤 Font Consistency Guarantee | 字體一致性保證

- **Font Name**: Complete preservation of original fonts (e.g., Microsoft JhengHei, PMingLiU)
- **Font Size**: Complete preservation of original sizes (e.g., 12pt, 16pt, 24pt)
- **Font Style**: Complete preservation of bold, italic, underline styles
- **Font Color**: Complete preservation of original colors (e.g., red, blue)
- **Precise Conversion**: Text fragments processed individually to ensure complete format preservation

## 🚀 Quick Start | 快速開始

### Prerequisites | 系統要求
- Python 3.8 or higher
- PyQt5
- Required libraries (see requirements.txt)

### Installation | 安裝

1. **Clone the repository | 克隆倉庫**
```bash
git clone https://github.com/yourusername/ZH2CN_document.git
cd ZH2CN_document
```

2. **Install dependencies | 安裝依賴**
```bash
# Automatic installation (recommended)
python install.py

# Or manual installation
pip install -r requirements.txt
```

3. **Run the application | 運行應用程式**
```bash
# Cross-platform startup
./start.sh    # macOS/Linux
start.bat     # Windows

# Or manual startup
python main.py
```

## 📖 Usage | 使用方法

### Basic Usage | 基本使用

1. **Select Input File | 選擇輸入文件**
   - Click "選擇輸入文件" button
   - Choose your document (TXT, DOCX, XLSX, PPTX, DOC, XLS, PPT)

2. **Choose Conversion Mode | 選擇轉換模式**
   - Traditional → Simplified (繁體轉簡體)
   - Simplified → Traditional (簡體轉繁體)

3. **Preview (Optional) | 預覽（可選）**
   - Click "轉換預覽" to see a sample conversion
   - Review language detection results

4. **Set Output Location | 設置輸出位置**
   - Default: Same directory as input file
   - Custom: Click "選擇輸出文件" to specify location

5. **Start Conversion | 開始轉換**
   - Click "開始轉換" button
   - Monitor progress in the status bar

### Advanced Features | 高級功能

#### Smart File Naming | 智能文件命名
- Automatic generation of output filenames
- Timestamp addition option
- Language detection integration

#### User Preferences | 用戶偏好
- Learning from conversion history
- Recent files tracking
- Usage statistics
- Customizable settings

#### Menu Bar Functions | 菜單欄功能
- **File | 文件**: Recent files, clear history
- **Settings | 設置**: Preferences, usage statistics
- **Help | 幫助**: About information

## 🏗️ Project Structure | 項目結構

```
ZH2CN_document/
├── main.py                 # Main application entry point
├── file_handlers.py        # File format handlers
├── conversion_engine.py    # Text conversion engine
├── smart_naming.py         # Smart file naming system
├── user_preferences.py     # User preferences management
├── install.py             # Automatic dependency installer
├── requirements.txt       # Python dependencies
├── start.sh              # macOS/Linux startup script
├── start.bat             # Windows startup script
├── test_format_preservation.py  # Format preservation tests
├── test_font_consistency.py     # Font consistency tests
└── README.md             # This file
```

## 🔧 Technical Details | 技術細節

### Architecture | 架構設計
- **GUI Framework**: PyQt5 for cross-platform compatibility
- **Text Conversion**: OpenCC library for accurate Chinese conversion
- **File Processing**: Native document object manipulation for format preservation
- **Threading**: QThread for non-blocking file conversion
- **Design Patterns**: Factory pattern for file handlers, Strategy pattern for conversion modes

### Key Components | 核心組件

#### File Handlers | 文件處理器
- `DocxFileHandler`: DOCX format with complete formatting preservation
- `XlsxFileHandler`: XLSX format with formula and formatting preservation
- `PptxFileHandler`: PPTX format with layout and animation preservation
- `TxtFileHandler`: Plain text file processing
- `DocFileHandler`, `XlsFileHandler`, `PptFileHandler`: Legacy format support

#### Conversion Engine | 轉換引擎
- OpenCC integration for accurate Traditional/Simplified conversion
- Fallback conversion dictionary for offline operation
- Bidirectional conversion support (T2S/S2T)

#### Smart Features | 智能功能
- Language detection and preview
- Intelligent file naming with timestamp options
- User preference learning and adaptation
- Recent files and usage statistics tracking

## 🧪 Testing | 測試

### Test Files | 測試文件
- `test_format_preservation.py`: Tests format preservation for DOCX, XLSX, PPTX
- `test_font_consistency.py`: Tests font consistency across all formats

### Running Tests | 運行測試
```bash
# Format preservation tests
python test_format_preservation.py

# Font consistency tests
python test_font_consistency.py
```

## 📋 Requirements | 系統要求

### Python Dependencies | Python 依賴
```
PyQt5>=5.15.0
openpyxl>=3.0.0
python-docx>=0.8.11
python-pptx>=0.6.21
opencc-python-reimplemented>=0.1.6
chardet>=4.0.0
xlrd>=2.0.0
xlwt>=1.3.0
olefile>=0.46
```

### System Requirements | 系統要求
- **Operating System**: Windows 10+, macOS 10.14+, Ubuntu 18.04+
- **Python**: 3.8 or higher
- **Memory**: 512MB RAM minimum
- **Storage**: 100MB free space

## 🐛 Troubleshooting | 故障排除

### Common Issues | 常見問題

#### Installation Issues | 安裝問題
```bash
# If pip installation fails on macOS
python install.py  # Uses virtual environment automatically

# Manual virtual environment setup
python -m venv venv
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

#### Font Issues | 字體問題
- Ensure system has Chinese fonts installed
- Check font permissions on Linux systems
- Verify font files are not corrupted

#### File Format Issues | 文件格式問題
- Legacy formats (.doc, .ppt) have limited support
- Complex formatting in older files may not be fully preserved
- Use modern formats (.docx, .xlsx, .pptx) for best results

## 🤝 Contributing | 貢獻指南

We welcome contributions! Please follow these steps:

歡迎貢獻！請遵循以下步驟：

1. **Fork the repository | 分叉倉庫**
2. **Create a feature branch | 創建功能分支**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes | 進行修改**
4. **Add tests | 添加測試**
5. **Submit a pull request | 提交拉取請求**

### Development Setup | 開發環境設置
```bash
git clone https://github.com/yourusername/ZH2CN_document.git
cd ZH2CN_document
python -m venv venv
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

## 📄 License | 許可證

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

本項目採用 MIT 許可證 - 詳見 [LICENSE](LICENSE) 文件。

## 🙏 Acknowledgments | 致謝

- **OpenCC**: For providing accurate Chinese text conversion
- **PyQt5**: For cross-platform GUI framework
- **python-docx, openpyxl, python-pptx**: For document format support
- **Contributors**: All contributors who helped improve this project

## 📞 Support | 支援

If you encounter any issues or have questions:

如果您遇到任何問題或有疑問：

- **Issues**: [GitHub Issues](https://github.com/yourusername/ZH2CN_document/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/ZH2CN_document/discussions)
- **Email**: your.email@example.com

## 🔄 Version History | 版本歷史

### v2.1.0 (Latest)
- ✅ **Font Consistency**: Perfect font preservation across all formats
- ✅ **Enhanced Format Preservation**: Improved DOCX, XLSX, PPTX handling
- ✅ **Bug Fixes**: Fixed font color handling in PPTX files
- ✅ **Code Cleanup**: Removed unnecessary files and improved structure

### v2.0.0
- ✅ **Format Preservation**: Complete formatting preservation for DOCX, XLSX, PPTX
- ✅ **Legacy Format Support**: Added support for .doc, .xls, .ppt files
- ✅ **Smart Features**: Preview, smart naming, user preferences
- ✅ **Menu System**: Complete menu bar with recent files and settings
- ✅ **Exit Button**: Safe application exit functionality

### v1.0.0
- ✅ **Initial Release**: Basic TXT, DOCX, XLSX, PPTX support
- ✅ **Bidirectional Conversion**: Traditional ↔ Simplified Chinese conversion

---

**Made with ❤️ for the Chinese language community | 為中文語言社群用心製作**

[![GitHub stars](https://img.shields.io/github/stars/yourusername/ZH2CN_document?style=social)](https://github.com/yourusername/ZH2CN_document)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/ZH2CN_document?style=social)](https://github.com/yourusername/ZH2CN_document)