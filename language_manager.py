#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
語言管理模組
提供簡繁體中文介面文字切換功能
"""

import json
import os
from typing import Dict, Any


class LanguageManager:
    """語言管理器"""
    
    def __init__(self):
        self.current_language = 'traditional'  # 默認為繁體中文
        self.languages = self._load_languages()
    
    def _load_languages(self) -> Dict[str, Dict[str, str]]:
        """載入語言資源"""
        return {
            'traditional': {
                # 主視窗
                'window_title': '簡繁體中文轉換器',
                'main_title': '簡繁體中文文件轉換器',
                
                # 文件選擇
                'file_selection': '文件選擇',
                'select_input_file': '選擇輸入文件',
                'select_output_file': '選擇輸出文件',
                'select_output_location': '選擇輸出位置',
                'input_file_label': '輸入文件：',
                'output_file_label': '輸出文件：',
                'output_file_location': '輸出文件位置：',
                'no_file_selected': '未選擇文件',
                'no_output_selected': '未選擇輸出位置',
                
                # 轉換模式
                'conversion_mode': '轉換模式',
                'traditional_to_simplified': '繁體轉簡體',
                'simplified_to_traditional': '簡體轉繁體',
                
                # 文件類型
                'file_type': '文件類型',
                'txt': 'TXT',
                'docx': 'DOCX',
                'xlsx': 'XLSX',
                'pptx': 'PPTX',
                'doc': 'DOC',
                'xls': 'XLS',
                'ppt': 'PPT',
                
                # 預覽功能
                'conversion_preview': '轉換預覽',
                'preview_conversion': '預覽轉換',
                'language_detection': '語言檢測：',
                'preview_button': '預覽',
                'preview_placeholder': '選擇文件後將顯示轉換預覽...',
                'language_not_detected': '未檢測',
                'language_detected': '檢測到：',
                'traditional_chinese_detected': '繁體中文',
                'simplified_chinese_detected': '簡體中文',
                'unknown_language': '未知語言',
                
                # 控制按鈕
                'start_conversion': '開始轉換',
                'exit_application': '結束',
                'clear_selection': '清除',
                
                # 轉換選項
                'conversion_options': '轉換選項',
                'file_type_label': '文件類型：',
                'conversion_mode_label': '轉換模式：',
                'auto_detect': '自動檢測',
                
                # 轉換進度
                'conversion_progress': '轉換進度',
                'conversion_log': '轉換日誌',
                'ready': '準備就緒',
                'converting': '正在轉換...',
                'conversion_complete': '轉換完成！',
                'conversion_failed': '轉換失敗',
                
                # 菜單
                'file_menu': '文件',
                'settings_menu': '設置',
                'help_menu': '幫助',
                'recent_files': '最近文件',
                'clear_history': '清除歷史記錄',
                'preferences': '偏好設置',
                'usage_statistics': '使用統計',
                'about': '關於',
                
                # 對話框
                'preferences_dialog': '偏好設置',
                'usage_stats_dialog': '使用統計',
                'about_dialog': '關於',
                'language_settings': '語言設置',
                'interface_language': '介面語言',
                'traditional_chinese': '繁體中文',
                'simplified_chinese': '簡體中文',
                
                # 消息
                'no_file_selected': '請選擇輸入文件',
                'conversion_success': '轉換成功！',
                'file_not_found': '文件不存在',
                'invalid_file_format': '不支持的文件格式',
                'preview_failed': '預覽失敗',
                'language_switched': '語言已切換',
                'converting_file': '正在轉換文件...',
                'reading_file': '正在讀取文件...',
                'saving_file': '正在保存文件...',
                'converting_text': '正在轉換文字...',
                'file_conversion_success': '文件轉換成功！耗時',
                'conversion_failed_with_error': '轉換失敗：',
                'warning': '警告',
                'error': '錯誤',
                'success': '成功',
                'confirm': '確認',
                
                # 統計信息
                'total_conversions': '總轉換次數',
                'last_used': '最後使用',
                'most_used_file_types': '最常用文件類型',
                'most_used_conversion_modes': '最常用轉換模式',
                'average_conversion_time': '平均轉換時間',
                'seconds': '秒',
                
                # 關於信息
                'version': '版本',
                'author': '作者',
                'description': '一個跨平台的簡繁體中文文件轉換工具',
                'features': '功能特色',
                'cross_platform': '跨平台支援',
                'format_preservation': '格式保持',
                'font_consistency': '字體一致性',
                'smart_features': '智能功能',
                
                # 確認對話框
                'confirm_exit': '確認退出',
                'confirm_exit_message': '確定要退出應用程式嗎？',
                'confirm_clear_history': '確定要清除所有轉換歷史記錄嗎？',
                'history_cleared': '歷史記錄已清除',
                'file_not_exists': '文件不存在或已被移動',
                'conversion_in_progress': '轉換正在進行中，確定要退出嗎？',
                'yes': '是',
                'no': '否',
                'cancel': '取消',
                'ok': '確定',
                'close': '關閉',
                'save': '保存',
            },
            
            'simplified': {
                # 主视窗
                'window_title': '简繁中文转换器',
                'main_title': '简繁中文文件转换器',
                
                # 文件选择
                'file_selection': '文件选择',
                'select_input_file': '选择输入文件',
                'select_output_file': '选择输出文件',
                'select_output_location': '选择输出位置',
                'input_file_label': '输入文件：',
                'output_file_label': '输出文件：',
                'output_file_location': '输出文件位置：',
                'no_file_selected': '未选择文件',
                'no_output_selected': '未选择输出位置',
                
                # 转换模式
                'conversion_mode': '转换模式',
                'traditional_to_simplified': '繁转简',
                'simplified_to_traditional': '简转繁',
                
                # 文件类型
                'file_type': '文件类型',
                'txt': 'TXT',
                'docx': 'DOCX',
                'xlsx': 'XLSX',
                'pptx': 'PPTX',
                'doc': 'DOC',
                'xls': 'XLS',
                'ppt': 'PPT',
                
                # 预览功能
                'conversion_preview': '转换预览',
                'preview_conversion': '预览转换',
                'language_detection': '语言检测：',
                'preview_button': '预览',
                'preview_placeholder': '选择文件后将显示转换预览...',
                'language_not_detected': '未检测',
                'language_detected': '检测到：',
                'traditional_chinese_detected': '繁体中文',
                'simplified_chinese_detected': '简体中文',
                'unknown_language': '未知语言',
                
                # 控制按钮
                'start_conversion': '开始转换',
                'exit_application': '退出',
                'clear_selection': '清除',
                
                # 转换选项
                'conversion_options': '转换选项',
                'file_type_label': '文件类型：',
                'conversion_mode_label': '转换模式：',
                'auto_detect': '自动检测',
                
                # 转换进度
                'conversion_progress': '转换进度',
                'conversion_log': '转换日志',
                'ready': '准备就绪',
                'converting': '正在转换...',
                'conversion_complete': '转换完成！',
                'conversion_failed': '转换失败',
                
                # 菜单
                'file_menu': '文件',
                'settings_menu': '设置',
                'help_menu': '帮助',
                'recent_files': '最近文件',
                'clear_history': '清除历史记录',
                'preferences': '偏好设置',
                'usage_statistics': '使用统计',
                'about': '关于',
                
                # 对话框
                'preferences_dialog': '偏好设置',
                'usage_stats_dialog': '使用统计',
                'about_dialog': '关于',
                'language_settings': '语言设置',
                'interface_language': '界面语言',
                'traditional_chinese': '繁体中文',
                'simplified_chinese': '简体中文',
                
                # 消息
                'no_file_selected': '请选择输入文件',
                'conversion_success': '转换成功！',
                'file_not_found': '文件不存在',
                'invalid_file_format': '不支持的文件格式',
                'preview_failed': '预览失败',
                'language_switched': '语言已切换',
                'converting_file': '正在转换文件...',
                'reading_file': '正在读取文件...',
                'saving_file': '正在保存文件...',
                'converting_text': '正在转换文字...',
                'file_conversion_success': '文件转换成功！耗时',
                'conversion_failed_with_error': '转换失败：',
                'warning': '警告',
                'error': '错误',
                'success': '成功',
                'confirm': '确认',
                
                # 统计信息
                'total_conversions': '总转换次数',
                'last_used': '最后使用',
                'most_used_file_types': '最常用文件类型',
                'most_used_conversion_modes': '最常用转换模式',
                'average_conversion_time': '平均转换时间',
                'seconds': '秒',
                
                # 关于信息
                'version': '版本',
                'author': '作者',
                'description': '一个跨平台的简繁中文文件转换工具',
                'features': '功能特色',
                'cross_platform': '跨平台支持',
                'format_preservation': '格式保持',
                'font_consistency': '字体一致性',
                'smart_features': '智能功能',
                
                # 确认对话框
                'confirm_exit': '确认退出',
                'confirm_exit_message': '确定要退出应用程序吗？',
                'confirm_clear_history': '确定要清除所有转换历史记录吗？',
                'history_cleared': '历史记录已清除',
                'file_not_exists': '文件不存在或已被移动',
                'conversion_in_progress': '转换正在进行中，确定要退出吗？',
                'yes': '是',
                'no': '否',
                'cancel': '取消',
                'ok': '确定',
                'close': '关闭',
                'save': '保存',
            }
        }
    
    def get_text(self, key: str) -> str:
        """獲取當前語言的文本"""
        return self.languages[self.current_language].get(key, key)
    
    def switch_language(self, language: str):
        """切換語言"""
        if language in self.languages:
            self.current_language = language
            return True
        return False
    
    def get_current_language(self) -> str:
        """獲取當前語言"""
        return self.current_language
    
    def get_available_languages(self) -> Dict[str, str]:
        """獲取可用語言列表"""
        return {
            'traditional': self.get_text('traditional_chinese'),
            'simplified': self.get_text('simplified_chinese')
        }


# 全局語言管理器實例
language_manager = LanguageManager()
