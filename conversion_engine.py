#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
剪繁體中文轉換引擎
使用 opencc-python-reimplemented 進行剪繁體中文轉換
"""

import re
from typing import Any, Dict, List, Union


class ConversionEngine:
    """剪繁體中文轉換引擎"""
    
    def __init__(self):
        self.converter = None
        self._init_converter()
    
    def _init_converter(self):
        """初始化轉換器"""
        try:
            import opencc
            # 創建繁體轉簡體轉換器
            self.converter_t2s = opencc.OpenCC('t2s')
            # 創建簡體轉繁體轉換器
            self.converter_s2t = opencc.OpenCC('s2t')
        except ImportError:
            print("警告：未安裝 opencc-python-reimplemented，將使用內建轉換表")
            self.converter_t2s = None
            self.converter_s2t = None
            self._init_fallback_converter()
    
    def _init_fallback_converter(self):
        """初始化備用轉換器（內建轉換表）"""
        # 簡化的繁簡轉換表（常用字）
        self.t2s_dict = {
            '繁體': '繁体', '簡體': '简体', '轉換': '转换', '文件': '文件',
            '處理': '处理', '讀取': '读取', '寫入': '写入', '保存': '保存',
            '成功': '成功', '失敗': '失败', '錯誤': '错误', '警告': '警告',
            '選擇': '选择', '輸出': '输出', '輸入': '输入', '開始': '开始',
            '完成': '完成', '進度': '进度', '狀態': '状态', '準備': '准备',
            '就緒': '就绪', '清除': '清除', '日誌': '日志', '轉換器': '转换器',
            '支援': '支持', '格式': '格式', '類型': '类型', '模式': '模式',
            '自動': '自动', '檢測': '检测', '位置': '位置', '目錄': '目录',
            '存在': '存在', '不支援': '不支持', '缺少': '缺少', '庫': '库',
            '安裝': '安装', '請': '请', '先': '先', '後': '后', '再': '再',
            '和': '和', '或': '或', '的': '的', '在': '在', '中': '中',
            '上': '上', '下': '下', '左': '左', '右': '右', '前': '前',
            '後': '后', '內': '内', '外': '外', '裡': '里', '面': '面',
            '邊': '边', '間': '间', '時': '时', '間': '间', '候': '候',
            '刻': '刻', '分': '分', '秒': '秒', '年': '年', '月': '月',
            '日': '日', '週': '周', '期': '期', '次': '次', '回': '回',
            '遍': '遍', '趟': '趟', '場': '场', '局': '局', '次': '次',
            '個': '个', '隻': '只', '條': '条', '根': '根', '支': '支',
            '張': '张', '片': '片', '塊': '块', '顆': '颗', '粒': '粒',
            '滴': '滴', '點': '点', '線': '线', '面': '面', '體': '体',
            '形': '形', '狀': '状', '態': '态', '式': '式', '樣': '样',
            '類': '类', '種': '种', '型': '型', '號': '号', '碼': '码',
            '名': '名', '字': '字', '詞': '词', '語': '语', '句': '句',
            '段': '段', '章': '章', '節': '节', '篇': '篇', '頁': '页',
            '行': '行', '列': '列', '格': '格', '位': '位', '置': '置',
            '點': '点', '處': '处', '方': '方', '向': '向', '位': '位',
            '置': '置', '地': '地', '方': '方', '區': '区', '域': '域',
            '範': '范', '圍': '围', '範': '范', '圍': '围', '範': '范',
            '圍': '围', '範': '范', '圍': '围', '範': '范', '圍': '围'
        }
        
        # 簡體轉繁體（反向映射）
        self.s2t_dict = {v: k for k, v in self.t2s_dict.items()}
    
    def convert_text(self, content: Any, mode: str = 't2s') -> Any:
        """轉換文本內容"""
        if isinstance(content, str):
            return self._convert_string(content, mode)
        elif isinstance(content, dict):
            return self._convert_dict(content, mode)
        elif isinstance(content, list):
            return self._convert_list(content, mode)
        else:
            return content
    
    def _convert_string(self, text: str, mode: str) -> str:
        """轉換字符串"""
        if not text or not isinstance(text, str):
            return text
        
        if mode == 't2s':
            if self.converter_t2s:
                return self.converter_t2s.convert(text)
            else:
                return self._fallback_convert(text, self.t2s_dict)
        elif mode == 's2t':
            if self.converter_s2t:
                return self.converter_s2t.convert(text)
            else:
                return self._fallback_convert(text, self.s2t_dict)
        else:
            return text
    
    def _convert_dict(self, data: Dict, mode: str) -> Dict:
        """轉換字典"""
        result = {}
        for key, value in data.items():
            if isinstance(key, str):
                new_key = self._convert_string(key, mode)
            else:
                new_key = key
            
            if isinstance(value, (str, dict, list)):
                new_value = self.convert_text(value, mode)
            else:
                new_value = value
            
            result[new_key] = new_value
        return result
    
    def _convert_list(self, data: List, mode: str) -> List:
        """轉換列表"""
        result = []
        for item in data:
            if isinstance(item, (str, dict, list)):
                converted_item = self.convert_text(item, mode)
            else:
                converted_item = item
            result.append(converted_item)
        return result
    
    def _fallback_convert(self, text: str, conversion_dict: Dict[str, str]) -> str:
        """備用轉換方法"""
        result = text
        for traditional, simplified in conversion_dict.items():
            result = result.replace(traditional, simplified)
        return result
    
    def detect_language(self, text: str) -> str:
        """檢測文本語言（簡體/繁體）"""
        if not text:
            return 'unknown'
        
        # 簡體字特徵
        simplified_chars = ['这', '个', '是', '的', '了', '在', '有', '和', '人', '都', '一', '个', '上', '也', '很', '到', '说', '要', '就', '去', '你', '会', '着', '没有', '看', '好', '自己', '那', '它', '他', '她', '我们', '你们', '他们', '她们', '它', '们', '什么', '怎么', '为什么', '因为', '所以', '但是', '然后', '现在', '以前', '以后', '今天', '明天', '昨天', '现在', '这里', '那里', '哪里', '什么', '怎么', '为什么', '因为', '所以', '但是', '然后', '现在', '以前', '以后', '今天', '明天', '昨天', '现在', '这里', '那里', '哪里']
        
        # 繁體字特徵
        traditional_chars = ['這', '個', '是', '的', '了', '在', '有', '和', '人', '都', '一', '個', '上', '也', '很', '到', '說', '要', '就', '去', '你', '會', '著', '沒有', '看', '好', '自己', '那', '它', '他', '她', '我們', '你們', '他們', '她們', '它', '們', '什麼', '怎麼', '為什麼', '因為', '所以', '但是', '然後', '現在', '以前', '以後', '今天', '明天', '昨天', '現在', '這裡', '那裡', '哪裡', '什麼', '怎麼', '為什麼', '因為', '所以', '但是', '然後', '現在', '以前', '以後', '今天', '明天', '昨天', '現在', '這裡', '那裡', '哪裡']
        
        simplified_count = sum(1 for char in text if char in simplified_chars)
        traditional_count = sum(1 for char in text if char in traditional_chars)
        
        if simplified_count > traditional_count:
            return 'simplified'
        elif traditional_count > simplified_count:
            return 'traditional'
        else:
            return 'unknown'

