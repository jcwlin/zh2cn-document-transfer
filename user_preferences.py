#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用戶偏好學習模組
管理和學習用戶的使用偏好
"""

import json
import os
from datetime import datetime
from collections import defaultdict, Counter


class UserPreferenceManager:
    """用戶偏好管理器"""
    
    def __init__(self):
        self.preferences_file = "user_preferences.json"
        self.preferences = self.load_preferences()
    
    def load_preferences(self):
        """載入用戶偏好
        
        Returns:
            dict: 用戶偏好設置
        """
        if os.path.exists(self.preferences_file):
            try:
                with open(self.preferences_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"載入偏好文件失敗：{e}")
        
        # 默認偏好設置
        return {
            'conversion_history': [],
            'favorite_directories': [],
            'preferred_conversion_mode': 't2s',
            'add_timestamp': False,
            'output_directory': '',
            'file_type_preferences': {},
            'usage_stats': {
                'total_conversions': 0,
                'last_used': None,
                'most_used_file_types': {},
                'most_used_conversion_modes': {},
                'conversion_times': []
            },
            'ui_preferences': {
                'window_geometry': None,
                'last_input_directory': '',
                'last_output_directory': '',
                'show_preview': True,
                'auto_detect_language': True
            }
        }
    
    def save_preferences(self):
        """保存用戶偏好"""
        try:
            with open(self.preferences_file, 'w', encoding='utf-8') as f:
                json.dump(self.preferences, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存偏好失敗：{e}")
    
    def learn_from_conversion(self, input_file, output_file, conversion_mode, file_type, conversion_time=None):
        """從轉換記錄學習偏好
        
        Args:
            input_file: 輸入文件路徑
            output_file: 輸出文件路徑
            conversion_mode: 轉換模式
            file_type: 文件類型
            conversion_time: 轉換耗時（秒）
        """
        # 記錄轉換歷史
        conversion_record = {
            'timestamp': datetime.now().isoformat(),
            'input_file': input_file,
            'output_file': output_file,
            'conversion_mode': conversion_mode,
            'file_type': file_type,
            'input_dir': os.path.dirname(input_file),
            'output_dir': os.path.dirname(output_file),
            'conversion_time': conversion_time
        }
        
        self.preferences['conversion_history'].append(conversion_record)
        
        # 保持最近100條記錄
        if len(self.preferences['conversion_history']) > 100:
            self.preferences['conversion_history'] = self.preferences['conversion_history'][-100:]
        
        # 更新使用統計
        self._update_usage_stats(file_type, conversion_mode, conversion_time)
        
        # 學習常用目錄
        self._learn_favorite_directories(conversion_record)
        
        # 學習文件類型偏好
        self._learn_file_type_preferences(file_type, conversion_mode)
        
        # 保存偏好
        self.save_preferences()
    
    def _update_usage_stats(self, file_type, conversion_mode, conversion_time):
        """更新使用統計"""
        stats = self.preferences['usage_stats']
        stats['total_conversions'] += 1
        stats['last_used'] = datetime.now().isoformat()
        
        # 統計文件類型使用頻率
        if file_type not in stats['most_used_file_types']:
            stats['most_used_file_types'][file_type] = 0
        stats['most_used_file_types'][file_type] += 1
        
        # 統計轉換模式使用頻率
        if conversion_mode not in stats['most_used_conversion_modes']:
            stats['most_used_conversion_modes'][conversion_mode] = 0
        stats['most_used_conversion_modes'][conversion_mode] += 1
        
        # 記錄轉換時間
        if conversion_time is not None:
            stats['conversion_times'].append({
                'file_type': file_type,
                'time': conversion_time,
                'timestamp': datetime.now().isoformat()
            })
            
            # 保持最近50條轉換時間記錄
            if len(stats['conversion_times']) > 50:
                stats['conversion_times'] = stats['conversion_times'][-50:]
    
    def _learn_favorite_directories(self, conversion_record):
        """學習常用目錄"""
        input_dir = conversion_record['input_dir']
        output_dir = conversion_record['output_dir']
        
        favorite_dirs = self.preferences['favorite_directories']
        
        # 更新輸入目錄統計
        self._update_directory_stats(favorite_dirs, input_dir, 'input', conversion_record['timestamp'])
        
        # 更新輸出目錄統計
        self._update_directory_stats(favorite_dirs, output_dir, 'output', conversion_record['timestamp'])
        
        # 按使用頻率排序，保留前15個
        favorite_dirs.sort(key=lambda x: x['count'], reverse=True)
        self.preferences['favorite_directories'] = favorite_dirs[:15]
    
    def _update_directory_stats(self, favorite_dirs, directory, dir_type, timestamp):
        """更新目錄統計"""
        for dir_info in favorite_dirs:
            if dir_info['path'] == directory:
                dir_info['count'] += 1
                dir_info['last_used'] = timestamp
                break
        else:
            favorite_dirs.append({
                'path': directory,
                'count': 1,
                'last_used': timestamp,
                'type': dir_type
            })
    
    def _learn_file_type_preferences(self, file_type, conversion_mode):
        """學習文件類型偏好"""
        file_prefs = self.preferences['file_type_preferences']
        
        if file_type not in file_prefs:
            file_prefs[file_type] = {
                'preferred_mode': conversion_mode,
                'usage_count': 1,
                'last_used': datetime.now().isoformat()
            }
        else:
            file_prefs[file_type]['usage_count'] += 1
            file_prefs[file_type]['last_used'] = datetime.now().isoformat()
            
            # 如果這種轉換模式使用更頻繁，更新偏好
            mode_count = self.preferences['usage_stats']['most_used_conversion_modes'].get(conversion_mode, 0)
            current_mode_count = self.preferences['usage_stats']['most_used_conversion_modes'].get(
                file_prefs[file_type]['preferred_mode'], 0
            )
            
            if mode_count > current_mode_count:
                file_prefs[file_type]['preferred_mode'] = conversion_mode
    
    def get_suggested_conversion_mode(self, file_type=None):
        """獲取建議的轉換模式
        
        Args:
            file_type: 文件類型
            
        Returns:
            str: 建議的轉換模式
        """
        if file_type and file_type in self.preferences['file_type_preferences']:
            return self.preferences['file_type_preferences'][file_type]['preferred_mode']
        
        stats = self.preferences['usage_stats']
        mode_stats = stats['most_used_conversion_modes']
        
        if mode_stats:
            return max(mode_stats, key=mode_stats.get)
        
        return self.preferences.get('preferred_conversion_mode', 't2s')
    
    def get_suggested_output_directory(self):
        """獲取建議的輸出目錄
        
        Returns:
            str: 建議的輸出目錄路徑
        """
        favorite_dirs = self.preferences['favorite_directories']
        output_dirs = [d for d in favorite_dirs if d['type'] == 'output']
        
        if output_dirs:
            return output_dirs[0]['path']
        
        return self.preferences.get('output_directory', '')
    
    def get_suggested_input_directory(self):
        """獲取建議的輸入目錄
        
        Returns:
            str: 建議的輸入目錄路徑
        """
        favorite_dirs = self.preferences['favorite_directories']
        input_dirs = [d for d in favorite_dirs if d['type'] == 'input']
        
        if input_dirs:
            return input_dirs[0]['path']
        
        return self.preferences.get('ui_preferences', {}).get('last_input_directory', '')
    
    def get_recent_files(self, limit=10):
        """獲取最近使用的文件
        
        Args:
            limit: 返回的文件數量限制
            
        Returns:
            list: 最近使用的文件列表
        """
        history = self.preferences['conversion_history']
        recent_files = []
        
        for record in reversed(history[-limit:]):
            recent_files.append({
                'input_file': record['input_file'],
                'output_file': record['output_file'],
                'timestamp': record['timestamp'],
                'conversion_mode': record['conversion_mode'],
                'file_type': record['file_type']
            })
        
        return recent_files
    
    def get_usage_statistics(self):
        """獲取使用統計
        
        Returns:
            dict: 使用統計信息
        """
        stats = self.preferences['usage_stats']
        
        return {
            'total_conversions': stats['total_conversions'],
            'last_used': stats['last_used'],
            'most_used_file_types': dict(sorted(stats['most_used_file_types'].items(), 
                                              key=lambda x: x[1], reverse=True)),
            'most_used_conversion_modes': dict(sorted(stats['most_used_conversion_modes'].items(), 
                                                    key=lambda x: x[1], reverse=True)),
            'average_conversion_time': self._calculate_average_conversion_time()
        }
    
    def _calculate_average_conversion_time(self):
        """計算平均轉換時間"""
        conversion_times = self.preferences['usage_stats']['conversion_times']
        
        if not conversion_times:
            return 0
        
        total_time = sum(record['time'] for record in conversion_times if record['time'] is not None)
        return total_time / len(conversion_times)
    
    def update_ui_preference(self, key, value):
        """更新UI偏好設置
        
        Args:
            key: 偏好鍵
            value: 偏好值
        """
        if 'ui_preferences' not in self.preferences:
            self.preferences['ui_preferences'] = {}
        
        self.preferences['ui_preferences'][key] = value
        self.save_preferences()
    
    def get_ui_preference(self, key, default=None):
        """獲取UI偏好設置
        
        Args:
            key: 偏好鍵
            default: 默認值
            
        Returns:
            偏好值
        """
        return self.preferences.get('ui_preferences', {}).get(key, default)
    
    def clear_history(self):
        """清除歷史記錄"""
        self.preferences['conversion_history'] = []
        self.preferences['usage_stats']['conversion_times'] = []
        self.save_preferences()
    
    def export_preferences(self, export_path):
        """導出偏好設置
        
        Args:
            export_path: 導出路徑
        """
        try:
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(self.preferences, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"導出偏好失敗：{e}")
            return False
    
    def import_preferences(self, import_path):
        """導入偏好設置
        
        Args:
            import_path: 導入路徑
        """
        try:
            with open(import_path, 'r', encoding='utf-8') as f:
                imported_prefs = json.load(f)
            
            # 合併偏好設置
            self.preferences.update(imported_prefs)
            self.save_preferences()
            return True
        except Exception as e:
            print(f"導入偏好失敗：{e}")
            return False
