#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能文件命名模組
提供智能的文件命名和目錄建議功能
"""

import os
import re
from datetime import datetime
from conversion_engine import ConversionEngine


class SmartNamingEngine:
    """智能文件命名引擎"""
    
    def __init__(self):
        self.conversion_engine = ConversionEngine()
    
    def generate_smart_filename(self, input_path, conversion_mode, user_preferences=None):
        """生成智能文件名
        
        Args:
            input_path: 輸入文件路徑
            conversion_mode: 轉換模式 ('t2s' 或 's2t')
            user_preferences: 用戶偏好設置
            
        Returns:
            tuple: (智能文件名, 檢測到的語言)
        """
        base_name = os.path.splitext(os.path.basename(input_path))[0]
        ext = os.path.splitext(input_path)[1]
        
        # 檢測原始語言
        detected_lang = self._detect_file_language(input_path)
        
        # 生成後綴
        suffix = self._generate_suffix(detected_lang, conversion_mode)
        
        # 添加時間戳（如果用戶偏好）
        if user_preferences and user_preferences.get('add_timestamp', False):
            timestamp = datetime.now().strftime("_%Y%m%d_%H%M%S")
            suffix += timestamp
        
        # 生成最終文件名
        smart_name = f"{base_name}{suffix}{ext}"
        
        return smart_name, detected_lang
    
    def _detect_file_language(self, file_path):
        """檢測文件語言
        
        Args:
            file_path: 文件路徑
            
        Returns:
            str: 檢測到的語言 ('traditional', 'simplified', 'unknown')
        """
        try:
            # 讀取文件前1000個字符進行檢測
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                sample = f.read(1000)
            
            return self.conversion_engine.detect_language(sample)
        except Exception:
            return 'unknown'
    
    def _generate_suffix(self, detected_lang, conversion_mode):
        """生成文件名後綴
        
        Args:
            detected_lang: 檢測到的語言
            conversion_mode: 轉換模式
            
        Returns:
            str: 文件名後綴
        """
        if detected_lang == 'traditional' and conversion_mode == 't2s':
            return "_簡體"
        elif detected_lang == 'simplified' and conversion_mode == 's2t':
            return "_繁體"
        elif detected_lang == 'traditional':
            return "_轉換"
        elif detected_lang == 'simplified':
            return "_轉換"
        else:
            return "_轉換"
    
    def suggest_output_directory(self, input_path, user_preferences=None):
        """建議輸出目錄
        
        Args:
            input_path: 輸入文件路徑
            user_preferences: 用戶偏好設置
            
        Returns:
            str: 建議的輸出目錄路徑
        """
        if user_preferences and user_preferences.get('output_directory'):
            preferred_dir = user_preferences['output_directory']
            if os.path.exists(preferred_dir):
                return preferred_dir
        
        # 默認使用輸入文件的目錄
        return os.path.dirname(input_path)
    
    def validate_filename(self, filename):
        """驗證文件名是否有效
        
        Args:
            filename: 文件名
            
        Returns:
            tuple: (是否有效, 錯誤信息)
        """
        if not filename:
            return False, "文件名不能為空"
        
        # 檢查非法字符
        illegal_chars = r'[<>:"/\\|?*]'
        if re.search(illegal_chars, filename):
            return False, "文件名包含非法字符"
        
        # 檢查文件名長度
        if len(filename) > 255:
            return False, "文件名過長"
        
        return True, ""
    
    def get_file_info(self, file_path):
        """獲取文件信息
        
        Args:
            file_path: 文件路徑
            
        Returns:
            dict: 文件信息
        """
        try:
            stat = os.stat(file_path)
            detected_lang = self._detect_file_language(file_path)
            
            return {
                'name': os.path.basename(file_path),
                'size': stat.st_size,
                'modified': datetime.fromtimestamp(stat.st_mtime),
                'language': detected_lang,
                'extension': os.path.splitext(file_path)[1],
                'directory': os.path.dirname(file_path)
            }
        except Exception as e:
            return {
                'name': os.path.basename(file_path),
                'error': str(e)
            }
