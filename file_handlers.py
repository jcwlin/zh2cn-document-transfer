#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件處理器模組
支援多種文件格式的讀取和寫入
"""

import os
import chardet
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Union


class BaseFileHandler(ABC):
    """文件處理器基類"""
    
    @abstractmethod
    def read_file(self, file_path: str) -> Any:
        """讀取文件內容"""
        pass
    
    @abstractmethod
    def write_file(self, file_path: str, content: Any) -> None:
        """寫入文件內容"""
        pass
    
    @abstractmethod
    def get_supported_extensions(self) -> List[str]:
        """獲取支援的文件擴展名"""
        pass


class TxtFileHandler(BaseFileHandler):
    """TXT文件處理器"""
    
    def read_file(self, file_path: str) -> str:
        """讀取TXT文件"""
        try:
            # 檢測文件編碼
            with open(file_path, 'rb') as f:
                raw_data = f.read()
                encoding_result = chardet.detect(raw_data)
                encoding = encoding_result.get('encoding', 'utf-8')
                
            # 使用檢測到的編碼讀取文件
            with open(file_path, 'r', encoding=encoding, errors='ignore') as f:
                content = f.read()
                
            return content
            
        except Exception as e:
            raise Exception(f"讀取TXT文件失敗：{str(e)}")
    
    def write_file(self, file_path: str, content: str) -> None:
        """寫入TXT文件"""
        try:
            # 確保輸出目錄存在
            output_dir = os.path.dirname(file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
                
            # 使用UTF-8編碼寫入文件
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
        except Exception as e:
            raise Exception(f"寫入TXT文件失敗：{str(e)}")
    
    def get_supported_extensions(self) -> List[str]:
        return ['.txt']


class DocFileHandler(BaseFileHandler):
    """DOC文件處理器（舊版Word格式）"""
    
    def read_file(self, file_path: str) -> str:
        """讀取DOC文件"""
        try:
            import olefile
            import struct
            
            # 檢查是否為OLE文件
            if not olefile.isOleFile(file_path):
                raise Exception("不是有效的DOC文件")
            
            ole = olefile.OleFileIO(file_path)
            
            # 嘗試讀取WordDocument流
            if ole.exists('WordDocument'):
                stream = ole._olestream(ole._find('WordDocument'))
                # 簡單的文本提取（這是一個簡化版本）
                content = stream.read()
                # 這裡需要更複雜的解析邏輯來提取文本
                # 為了簡化，我們返回一個提示
                return "DOC文件內容提取功能需要更複雜的實現"
            else:
                raise Exception("無法找到WordDocument流")
                
        except ImportError:
            raise Exception("缺少python-olefile庫，請安裝：pip install python-olefile")
        except Exception as e:
            raise Exception(f"讀取DOC文件失敗：{str(e)}")
    
    def write_file(self, file_path: str, content: str) -> None:
        """寫入DOC文件"""
        try:
            # 確保輸出目錄存在
            output_dir = os.path.dirname(file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # DOC格式寫入需要更複雜的實現
            # 這裡我們創建一個簡單的文本文件作為替代
            txt_path = file_path.replace('.doc', '.txt')
            with open(txt_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"注意：DOC格式寫入功能有限，已保存為TXT格式：{txt_path}")
            
        except Exception as e:
            raise Exception(f"寫入DOC文件失敗：{str(e)}")
    
    def get_supported_extensions(self) -> List[str]:
        return ['.doc']


class DocxFileHandler(BaseFileHandler):
    """DOCX文件處理器（保持格式版本）"""
    
    def read_file(self, file_path: str) -> Any:
        """讀取DOCX文件並保持完整結構"""
        try:
            from docx import Document
            
            # 直接返回 Document 對象以保持完整結構
            return Document(file_path)
            
        except ImportError:
            raise Exception("缺少python-docx庫，請安裝：pip install python-docx")
        except Exception as e:
            raise Exception(f"讀取DOCX文件失敗：{str(e)}")
    
    def write_file(self, file_path: str, content: Any) -> None:
        """寫入DOCX文件（保持格式）"""
        try:
            from docx import Document
            from conversion_engine import ConversionEngine
            
            # 確保輸出目錄存在
            output_dir = os.path.dirname(file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # 如果 content 是 Document 對象，直接處理
            from docx.document import Document as DocxDocument
            if hasattr(content, 'paragraphs') and hasattr(content, 'tables'):
                doc = content
            else:
                # 如果是字典格式，創建新文檔
                doc = Document()
                for paragraph_data in content.get('paragraphs', []):
                    p = doc.add_paragraph(paragraph_data['text'])
                    if paragraph_data.get('style'):
                        try:
                            p.style = paragraph_data['style']
                        except:
                            pass
                
                for table_data in content.get('tables', []):
                    if table_data:
                        table = doc.add_table(rows=len(table_data), cols=len(table_data[0]))
                        for i, row_data in enumerate(table_data):
                            for j, cell_data in enumerate(row_data):
                                table.cell(i, j).text = cell_data
            
            # 創建轉換引擎
            engine = ConversionEngine()
            
            # 獲取轉換模式（默認為 t2s）
            conversion_mode = getattr(self, 'conversion_mode', 't2s')
            
            # 轉換所有段落中的文本
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    # 轉換段落文本
                    converted_text = engine.convert_text(paragraph.text, conversion_mode)
                    
                    # 保持原有格式，只替換文本內容
                    for run in paragraph.runs:
                        if run.text.strip():
                            # 保存原有的字體格式
                            original_font = run.font
                            font_name = original_font.name
                            font_size = original_font.size
                            font_bold = original_font.bold
                            font_italic = original_font.italic
                            font_underline = original_font.underline
                            font_color = original_font.color
                            
                            # 轉換文本
                            run.text = engine.convert_text(run.text, conversion_mode)
                            
                            # 恢復字體格式
                            if font_name:
                                run.font.name = font_name
                            if font_size:
                                run.font.size = font_size
                            if font_bold is not None:
                                run.font.bold = font_bold
                            if font_italic is not None:
                                run.font.italic = font_italic
                            if font_underline is not None:
                                run.font.underline = font_underline
                            if font_color and font_color.rgb:
                                run.font.color.rgb = font_color.rgb
            
            # 轉換表格中的文本
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            # 轉換單元格中的每個段落
                            for paragraph in cell.paragraphs:
                                for run in paragraph.runs:
                                    if run.text.strip():
                                        # 保存原有的字體格式
                                        original_font = run.font
                                        font_name = original_font.name
                                        font_size = original_font.size
                                        font_bold = original_font.bold
                                        font_italic = original_font.italic
                                        font_underline = original_font.underline
                                        font_color = original_font.color
                                        
                                        # 轉換文本
                                        run.text = engine.convert_text(run.text, conversion_mode)
                                        
                                        # 恢復字體格式
                                        if font_name:
                                            run.font.name = font_name
                                        if font_size:
                                            run.font.size = font_size
                                        if font_bold is not None:
                                            run.font.bold = font_bold
                                        if font_italic is not None:
                                            run.font.italic = font_italic
                                        if font_underline is not None:
                                            run.font.underline = font_underline
                                        if font_color and font_color.rgb:
                                            run.font.color.rgb = font_color.rgb
            
            # 轉換頁眉頁腳
            for section in doc.sections:
                if section.header:
                    for paragraph in section.header.paragraphs:
                        for run in paragraph.runs:
                            if run.text.strip():
                                # 保存原有的字體格式
                                original_font = run.font
                                font_name = original_font.name
                                font_size = original_font.size
                                font_bold = original_font.bold
                                font_italic = original_font.italic
                                font_underline = original_font.underline
                                font_color = original_font.color
                                
                                # 轉換文本
                                run.text = engine.convert_text(run.text, conversion_mode)
                                
                                # 恢復字體格式
                                if font_name:
                                    run.font.name = font_name
                                if font_size:
                                    run.font.size = font_size
                                if font_bold is not None:
                                    run.font.bold = font_bold
                                if font_italic is not None:
                                    run.font.italic = font_italic
                                if font_underline is not None:
                                    run.font.underline = font_underline
                                if font_color and font_color.rgb:
                                    run.font.color.rgb = font_color.rgb
                
                if section.footer:
                    for paragraph in section.footer.paragraphs:
                        for run in paragraph.runs:
                            if run.text.strip():
                                # 保存原有的字體格式
                                original_font = run.font
                                font_name = original_font.name
                                font_size = original_font.size
                                font_bold = original_font.bold
                                font_italic = original_font.italic
                                font_underline = original_font.underline
                                font_color = original_font.color
                                
                                # 轉換文本
                                run.text = engine.convert_text(run.text, conversion_mode)
                                
                                # 恢復字體格式
                                if font_name:
                                    run.font.name = font_name
                                if font_size:
                                    run.font.size = font_size
                                if font_bold is not None:
                                    run.font.bold = font_bold
                                if font_italic is not None:
                                    run.font.italic = font_italic
                                if font_underline is not None:
                                    run.font.underline = font_underline
                                if font_color and font_color.rgb:
                                    run.font.color.rgb = font_color.rgb
            
            # 保存文件
            doc.save(file_path)
            
        except ImportError:
            raise Exception("缺少python-docx庫，請安裝：pip install python-docx")
        except Exception as e:
            raise Exception(f"寫入DOCX文件失敗：{str(e)}")
    
    def get_supported_extensions(self) -> List[str]:
        return ['.docx']


class XlsFileHandler(BaseFileHandler):
    """XLS文件處理器（舊版Excel格式）"""
    
    def read_file(self, file_path: str) -> Dict[str, Any]:
        """讀取XLS文件"""
        try:
            import xlrd
            
            workbook = xlrd.open_workbook(file_path)
            content = {
                'worksheets': {}
            }
            
            # 讀取所有工作表
            for sheet_name in workbook.sheet_names():
                worksheet = workbook.sheet_by_name(sheet_name)
                sheet_data = []
                
                # 讀取所有有數據的單元格
                for row_idx in range(worksheet.nrows):
                    row_data = []
                    for col_idx in range(worksheet.ncols):
                        cell = worksheet.cell(row_idx, col_idx)
                        # 處理不同類型的單元格值
                        if cell.ctype == xlrd.XL_CELL_TEXT:
                            row_data.append(cell.value)
                        elif cell.ctype == xlrd.XL_CELL_NUMBER:
                            row_data.append(cell.value)
                        elif cell.ctype == xlrd.XL_CELL_DATE:
                            row_data.append(cell.value)
                        else:
                            row_data.append(str(cell.value))
                    sheet_data.append(row_data)
                
                content['worksheets'][sheet_name] = sheet_data
            
            return content
            
        except ImportError:
            raise Exception("缺少xlrd庫，請安裝：pip install xlrd")
        except Exception as e:
            raise Exception(f"讀取XLS文件失敗：{str(e)}")
    
    def write_file(self, file_path: str, content: Dict[str, Any]) -> None:
        """寫入XLS文件"""
        try:
            import xlwt
            
            # 確保輸出目錄存在
            output_dir = os.path.dirname(file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            workbook = xlwt.Workbook()
            
            # 創建工作表
            for sheet_name, sheet_data in content.get('worksheets', {}).items():
                worksheet = workbook.add_sheet(sheet_name)
                
                # 寫入數據
                for row_idx, row_data in enumerate(sheet_data):
                    for col_idx, cell_data in enumerate(row_data):
                        worksheet.write(row_idx, col_idx, cell_data)
            
            # 如果沒有工作表，創建一個默認的
            if not content.get('worksheets'):
                worksheet = workbook.add_sheet('Sheet1')
            
            workbook.save(file_path)
            
        except ImportError:
            raise Exception("缺少xlwt庫，請安裝：pip install xlwt")
        except Exception as e:
            raise Exception(f"寫入XLS文件失敗：{str(e)}")
    
    def get_supported_extensions(self) -> List[str]:
        return ['.xls']


class XlsxFileHandler(BaseFileHandler):
    """XLSX文件處理器（保持格式版本）"""
    
    def read_file(self, file_path: str) -> Any:
        """讀取XLSX文件並保持完整結構"""
        try:
            from openpyxl import load_workbook
            
            # 直接返回 Workbook 對象以保持完整結構
            return load_workbook(file_path)
            
        except ImportError:
            raise Exception("缺少openpyxl庫，請安裝：pip install openpyxl")
        except Exception as e:
            raise Exception(f"讀取XLSX文件失敗：{str(e)}")
    
    def write_file(self, file_path: str, content: Any) -> None:
        """寫入XLSX文件（保持格式）"""
        try:
            from openpyxl import Workbook
            from conversion_engine import ConversionEngine
            
            # 確保輸出目錄存在
            output_dir = os.path.dirname(file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # 如果 content 是 Workbook 對象，直接處理
            if hasattr(content, 'worksheets'):  # 是 Workbook 對象
                workbook = content
            else:
                # 如果是字典格式，創建新工作簿
                workbook = Workbook()
                workbook.remove(workbook.active)
                
                for sheet_name, sheet_data in content.get('worksheets', {}).items():
                    worksheet = workbook.create_sheet(title=sheet_name)
                    for row_idx, row_data in enumerate(sheet_data, 1):
                        for col_idx, cell_data in enumerate(row_data, 1):
                            worksheet.cell(row=row_idx, column=col_idx, value=cell_data)
            
            # 創建轉換引擎
            engine = ConversionEngine()
            
            # 獲取轉換模式（默認為 t2s）
            conversion_mode = getattr(self, 'conversion_mode', 't2s')
            
            # 轉換所有工作表中的文本
            for sheet_name in workbook.sheetnames:
                worksheet = workbook[sheet_name]
                
                # 遍歷所有有數據的單元格
                for row in worksheet.iter_rows():
                    for cell in row:
                        if cell.value is not None and isinstance(cell.value, str):
                            # 保存原有的字體格式
                            original_font = cell.font
                            font_name = original_font.name
                            font_size = original_font.size
                            font_bold = original_font.bold
                            font_italic = original_font.italic
                            font_underline = original_font.underline
                            font_color = original_font.color
                            
                            # 轉換單元格文本
                            converted_text = engine.convert_text(cell.value, conversion_mode)
                            cell.value = converted_text
                            
                            # 恢復字體格式
                            if font_name:
                                cell.font = cell.font.copy(name=font_name)
                            if font_size:
                                cell.font = cell.font.copy(size=font_size)
                            if font_bold is not None:
                                cell.font = cell.font.copy(bold=font_bold)
                            if font_italic is not None:
                                cell.font = cell.font.copy(italic=font_italic)
                            if font_underline is not None:
                                cell.font = cell.font.copy(underline=font_underline)
                            if font_color and font_color.rgb:
                                cell.font = cell.font.copy(color=font_color)
            
            # 保存文件
            workbook.save(file_path)
            
        except ImportError:
            raise Exception("缺少openpyxl庫，請安裝：pip install openpyxl")
        except Exception as e:
            raise Exception(f"寫入XLSX文件失敗：{str(e)}")
    
    def get_supported_extensions(self) -> List[str]:
        return ['.xlsx']


class PptFileHandler(BaseFileHandler):
    """PPT文件處理器（舊版PowerPoint格式）"""
    
    def read_file(self, file_path: str) -> Dict[str, Any]:
        """讀取PPT文件"""
        try:
            import olefile
            
            # 檢查是否為OLE文件
            if not olefile.isOleFile(file_path):
                raise Exception("不是有效的PPT文件")
            
            ole = olefile.OleFileIO(file_path)
            
            # PPT格式的文本提取非常複雜
            # 這裡我們返回一個提示，實際實現需要更複雜的邏輯
            content = {
                'slides': [
                    {
                        'slide_number': 1,
                        'shapes': [
                            {
                                'text': 'PPT文件內容提取功能需要更複雜的實現',
                                'shape_type': 'text'
                            }
                        ]
                    }
                ]
            }
            
            return content
                
        except ImportError:
            raise Exception("缺少python-olefile庫，請安裝：pip install python-olefile")
        except Exception as e:
            raise Exception(f"讀取PPT文件失敗：{str(e)}")
    
    def write_file(self, file_path: str, content: Dict[str, Any]) -> None:
        """寫入PPT文件"""
        try:
            # 確保輸出目錄存在
            output_dir = os.path.dirname(file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # PPT格式寫入需要更複雜的實現
            # 這裡我們創建一個簡單的文本文件作為替代
            txt_path = file_path.replace('.ppt', '.txt')
            with open(txt_path, 'w', encoding='utf-8') as f:
                for slide_data in content.get('slides', []):
                    f.write(f"幻燈片 {slide_data.get('slide_number', 1)}:\n")
                    for shape_data in slide_data.get('shapes', []):
                        f.write(f"  {shape_data.get('text', '')}\n")
                    f.write("\n")
            
            print(f"注意：PPT格式寫入功能有限，已保存為TXT格式：{txt_path}")
            
        except Exception as e:
            raise Exception(f"寫入PPT文件失敗：{str(e)}")
    
    def get_supported_extensions(self) -> List[str]:
        return ['.ppt']


class PptxFileHandler(BaseFileHandler):
    """PPTX文件處理器（保持格式版本）"""
    
    def read_file(self, file_path: str) -> Any:
        """讀取PPTX文件並保持完整結構"""
        try:
            from pptx import Presentation
            
            # 直接返回 Presentation 對象以保持完整結構
            return Presentation(file_path)
            
        except ImportError:
            raise Exception("缺少python-pptx庫，請安裝：pip install python-pptx")
        except Exception as e:
            raise Exception(f"讀取PPTX文件失敗：{str(e)}")
    
    def write_file(self, file_path: str, content: Any) -> None:
        """寫入PPTX文件（保持格式）"""
        try:
            from pptx import Presentation
            from conversion_engine import ConversionEngine
            
            # 確保輸出目錄存在
            output_dir = os.path.dirname(file_path)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # 如果 content 是 Presentation 對象，直接處理
            if hasattr(content, 'slides'):  # 是 Presentation 對象
                prs = content
            else:
                # 如果是字典格式，創建新簡報
                prs = Presentation()
                for slide_data in content.get('slides', []):
                    slide_layout = prs.slide_layouts[0]
                    slide = prs.slides.add_slide(slide_layout)
                    for shape_data in slide_data.get('shapes', []):
                        if shape_data['text']:
                            if slide.shapes.title:
                                slide.shapes.title.text = shape_data['text']
                            else:
                                textbox = slide.shapes.add_textbox(0, 0, 0, 0)
                                textbox.text = shape_data['text']
            
            # 創建轉換引擎
            engine = ConversionEngine()
            
            # 獲取轉換模式（默認為 t2s）
            conversion_mode = getattr(self, 'conversion_mode', 't2s')
            
            # 轉換所有幻燈片中的文本
            for slide in prs.slides:
                for shape in slide.shapes:
                    # 處理文本框
                    if hasattr(shape, 'text') and shape.text.strip():
                        converted_text = engine.convert_text(shape.text, conversion_mode)
                        shape.text = converted_text
                    
                    # 處理表格
                    if hasattr(shape, 'table'):
                        for row in shape.table.rows:
                            for cell in row.cells:
                                if cell.text.strip():
                                    converted_text = engine.convert_text(cell.text, conversion_mode)
                                    cell.text = converted_text
                    
                    # 處理文本框中的段落
                    if hasattr(shape, 'text_frame'):
                        for paragraph in shape.text_frame.paragraphs:
                            for run in paragraph.runs:
                                if run.text.strip():
                                    # 保存原有的字體格式
                                    original_font = run.font
                                    font_name = original_font.name
                                    font_size = original_font.size
                                    font_bold = original_font.bold
                                    font_italic = original_font.italic
                                    font_underline = original_font.underline
                                    font_color = original_font.color
                                    
                                    # 轉換文本
                                    run.text = engine.convert_text(run.text, conversion_mode)
                                    
                                    # 恢復字體格式
                                    if font_name:
                                        run.font.name = font_name
                                    if font_size:
                                        run.font.size = font_size
                                    if font_bold is not None:
                                        run.font.bold = font_bold
                                    if font_italic is not None:
                                        run.font.italic = font_italic
                                    if font_underline is not None:
                                        run.font.underline = font_underline
                                    if font_color and hasattr(font_color, 'rgb') and font_color.rgb:
                                        run.font.color.rgb = font_color.rgb
            
            # 保存文件
            prs.save(file_path)
            
        except ImportError:
            raise Exception("缺少python-pptx庫，請安裝：pip install python-pptx")
        except Exception as e:
            raise Exception(f"寫入PPTX文件失敗：{str(e)}")
    
    def get_supported_extensions(self) -> List[str]:
        return ['.pptx']


class FileHandlerFactory:
    """文件處理器工廠類"""
    
    _handlers = {
        'TXT': TxtFileHandler(),
        'DOC': DocFileHandler(),
        'DOCX': DocxFileHandler(),
        'XLS': XlsFileHandler(),
        'XLSX': XlsxFileHandler(),
        'PPT': PptFileHandler(),
        'PPTX': PptxFileHandler()
    }
    
    @classmethod
    def get_handler(cls, file_type: str) -> BaseFileHandler:
        """根據文件類型獲取對應的處理器"""
        handler = cls._handlers.get(file_type.upper())
        if not handler:
            raise Exception(f"不支援的文件類型：{file_type}")
        return handler
    
    @classmethod
    def get_supported_types(cls) -> List[str]:
        """獲取所有支援的文件類型"""
        return list(cls._handlers.keys())
    
    @classmethod
    def get_supported_extensions(cls) -> List[str]:
        """獲取所有支援的文件擴展名"""
        extensions = []
        for handler in cls._handlers.values():
            extensions.extend(handler.get_supported_extensions())
        return extensions

