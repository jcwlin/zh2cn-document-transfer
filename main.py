#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
繁體中文轉簡體中文文件轉換器
支援 txt, docx, xlsx, pptx 格式
跨平台 PyQt5 應用程式
"""

import sys
import os
import traceback
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QPushButton, QLabel, QTextEdit, 
                            QFileDialog, QProgressBar, QMessageBox, QComboBox,
                            QGroupBox, QGridLayout, QCheckBox, QSpinBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor

from file_handlers import FileHandlerFactory
from conversion_engine import ConversionEngine
from smart_naming import SmartNamingEngine
from user_preferences import UserPreferenceManager


class ConversionWorker(QThread):
    """文件轉換工作線程"""
    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    finished = pyqtSignal(bool, str)
    
    def __init__(self, input_file, output_file, file_type, conversion_mode='t2s'):
        super().__init__()
        self.input_file = input_file
        self.output_file = output_file
        self.file_type = file_type
        self.conversion_mode = conversion_mode
        self.start_time = None
        
    def run(self):
        try:
            self.start_time = datetime.now()
            self.status.emit("正在轉換文件...")
            
            # 創建轉換引擎
            engine = ConversionEngine()
            
            # 獲取文件處理器
            handler = FileHandlerFactory.get_handler(self.file_type)
            
            # 設置轉換模式到處理器
            handler.conversion_mode = self.conversion_mode
            
            # 讀取文件內容
            self.status.emit("正在讀取文件...")
            content = handler.read_file(self.input_file)
            
            # 對於保持格式的文件處理器，直接保存
            if self.file_type in ['DOCX', 'XLSX', 'PPTX']:
                self.status.emit("正在保存文件...")
                handler.write_file(self.output_file, content)
            else:
                # 對於其他格式，使用傳統轉換方式
                self.status.emit("正在轉換文字...")
                converted_content = engine.convert_text(content, self.conversion_mode)
                
                # 保存轉換後的文件
                self.status.emit("正在保存文件...")
                handler.write_file(self.output_file, converted_content)
            
            # 計算轉換時間
            end_time = datetime.now()
            conversion_time = (end_time - self.start_time).total_seconds()
            
            self.progress.emit(100)
            self.status.emit("轉換完成！")
            self.finished.emit(True, f"文件轉換成功！耗時 {conversion_time:.2f} 秒")
            
        except Exception as e:
            error_msg = f"轉換失敗：{str(e)}"
            self.status.emit(error_msg)
            self.finished.emit(False, error_msg)


class MainWindow(QMainWindow):
    """主視窗"""
    
    def __init__(self):
        super().__init__()
        self.worker = None
        self.smart_naming = SmartNamingEngine()
        self.preference_manager = UserPreferenceManager()
        self.suggested_output_path = ""
        self.init_ui()
        
    def init_ui(self):
        """初始化用戶介面"""
        self.setWindowTitle("繁體中文轉簡體中文文件轉換器")
        self.setGeometry(100, 100, 800, 600)
        
        # 創建菜單欄
        self.create_menu_bar()
        
        # 設置樣式
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f0f0;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #cccccc;
                border-radius: 5px;
                margin-top: 1ex;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #4CAF50;
                border: none;
                color: white;
                padding: 8px 16px;
                text-align: center;
                font-size: 14px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)
        
        # 創建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 創建主佈局
        main_layout = QVBoxLayout(central_widget)
        
        # 標題
        title_label = QLabel("繁體中文轉簡體中文文件轉換器")
        title_label.setAlignment(Qt.AlignCenter)
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        main_layout.addWidget(title_label)
        
        # 文件選擇區域
        file_group = QGroupBox("文件選擇")
        file_layout = QGridLayout(file_group)
        
        # 輸入文件
        self.input_label = QLabel("選擇要轉換的文件：")
        self.input_path_label = QLabel("未選擇文件")
        self.input_path_label.setStyleSheet("color: #666666; font-style: italic;")
        self.input_button = QPushButton("選擇文件")
        self.input_button.clicked.connect(self.select_input_file)
        
        file_layout.addWidget(self.input_label, 0, 0)
        file_layout.addWidget(self.input_path_label, 0, 1)
        file_layout.addWidget(self.input_button, 0, 2)
        
        # 輸出文件
        self.output_label = QLabel("輸出文件位置：")
        self.output_path_label = QLabel("未選擇輸出位置")
        self.output_path_label.setStyleSheet("color: #666666; font-style: italic;")
        self.output_button = QPushButton("選擇輸出位置")
        self.output_button.clicked.connect(self.select_output_file)
        
        file_layout.addWidget(self.output_label, 1, 0)
        file_layout.addWidget(self.output_path_label, 1, 1)
        file_layout.addWidget(self.output_button, 1, 2)
        
        main_layout.addWidget(file_group)
        
        # 預覽區域
        preview_group = QGroupBox("轉換預覽")
        preview_layout = QVBoxLayout(preview_group)
        
        # 語言檢測結果
        self.language_detection_label = QLabel("未檢測")
        self.language_detection_label.setStyleSheet("color: #666666; font-style: italic;")
        preview_layout.addWidget(self.language_detection_label)
        
        # 預覽文本
        self.preview_text = QTextEdit()
        self.preview_text.setMaximumHeight(100)
        self.preview_text.setReadOnly(True)
        self.preview_text.setPlaceholderText("選擇文件後將顯示轉換預覽...")
        preview_layout.addWidget(self.preview_text)
        
        # 預覽按鈕
        self.preview_button = QPushButton("預覽轉換")
        self.preview_button.clicked.connect(self.preview_conversion)
        self.preview_button.setEnabled(False)
        preview_layout.addWidget(self.preview_button)
        
        main_layout.addWidget(preview_group)
        
        # 轉換選項區域
        options_group = QGroupBox("轉換選項")
        options_layout = QGridLayout(options_group)
        
        # 文件類型
        options_layout.addWidget(QLabel("文件類型："), 0, 0)
        self.file_type_combo = QComboBox()
        self.file_type_combo.addItems(["自動檢測", "TXT", "DOC", "DOCX", "XLS", "XLSX", "PPT", "PPTX"])
        options_layout.addWidget(self.file_type_combo, 0, 1)
        
        # 轉換模式
        options_layout.addWidget(QLabel("轉換模式："), 1, 0)
        self.conversion_mode_combo = QComboBox()
        self.conversion_mode_combo.addItems(["繁體轉簡體", "簡體轉繁體"])
        options_layout.addWidget(self.conversion_mode_combo, 1, 1)
        
        main_layout.addWidget(options_group)
        
        # 進度區域
        progress_group = QGroupBox("轉換進度")
        progress_layout = QVBoxLayout(progress_group)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        progress_layout.addWidget(self.progress_bar)
        
        self.status_label = QLabel("準備就緒")
        self.status_label.setAlignment(Qt.AlignCenter)
        progress_layout.addWidget(self.status_label)
        
        main_layout.addWidget(progress_group)
        
        # 控制按鈕
        button_layout = QHBoxLayout()
        
        self.convert_button = QPushButton("開始轉換")
        self.convert_button.clicked.connect(self.start_conversion)
        self.convert_button.setEnabled(False)
        
        self.clear_button = QPushButton("清除")
        self.clear_button.clicked.connect(self.clear_selections)
        
        self.exit_button = QPushButton("結束")
        self.exit_button.clicked.connect(self.close_application)
        self.exit_button.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                border: none;
                color: white;
                padding: 8px 16px;
                text-align: center;
                font-size: 14px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #d32f2f;
            }
            QPushButton:pressed {
                background-color: #b71c1c;
            }
        """)
        
        button_layout.addWidget(self.convert_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addStretch()  # 添加彈性空間
        button_layout.addWidget(self.exit_button)
        
        main_layout.addLayout(button_layout)
        
        # 日誌區域
        log_group = QGroupBox("轉換日誌")
        log_layout = QVBoxLayout(log_group)
        
        self.log_text = QTextEdit()
        self.log_text.setMaximumHeight(150)
        self.log_text.setReadOnly(True)
        log_layout.addWidget(self.log_text)
        
        main_layout.addWidget(log_group)
        
        # 初始化變數
        self.input_file_path = ""
        self.output_file_path = ""
        
    def select_input_file(self):
        """選擇輸入文件（增強版）"""
        # 獲取建議的目錄
        suggested_dir = self.preference_manager.get_suggested_input_directory()
        
        file_dialog = QFileDialog()
        file_dialog.setFileMode(QFileDialog.ExistingFile)
        file_dialog.setNameFilter("支援的文件 (*.txt *.doc *.docx *.xls *.xlsx *.ppt *.pptx);;所有文件 (*.*)")
        
        if suggested_dir and os.path.exists(suggested_dir):
            file_dialog.setDirectory(suggested_dir)
        
        if file_dialog.exec_():
            file_paths = file_dialog.selectedFiles()
            if file_paths:
                self.input_file_path = file_paths[0]
                self.input_path_label.setText(os.path.basename(self.input_file_path))
                self.input_path_label.setStyleSheet("color: #000000;")
                
                # 更新UI偏好
                self.preference_manager.update_ui_preference('last_input_directory', 
                                                           os.path.dirname(self.input_file_path))
                
                # 自動檢測文件類型
                file_ext = os.path.splitext(self.input_file_path)[1].upper()
                if file_ext == '.TXT':
                    self.file_type_combo.setCurrentText("TXT")
                elif file_ext == '.DOC':
                    self.file_type_combo.setCurrentText("DOC")
                elif file_ext == '.DOCX':
                    self.file_type_combo.setCurrentText("DOCX")
                elif file_ext == '.XLS':
                    self.file_type_combo.setCurrentText("XLS")
                elif file_ext == '.XLSX':
                    self.file_type_combo.setCurrentText("XLSX")
                elif file_ext == '.PPT':
                    self.file_type_combo.setCurrentText("PPT")
                elif file_ext == '.PPTX':
                    self.file_type_combo.setCurrentText("PPTX")
                
                # 啟用預覽功能
                self.preview_button.setEnabled(True)
                
                # 自動生成智能文件名
                self.generate_smart_output_name()
                
                self.update_convert_button_state()
                
    def select_output_file(self):
        """選擇輸出文件位置（增強版）"""
        if not self.input_file_path:
            QMessageBox.warning(self, "警告", "請先選擇輸入文件！")
            return
        
        # 預設使用輸入文件同目錄
        input_dir = os.path.dirname(self.input_file_path)
        
        # 如果沒有建議的路徑，使用智能生成的文件名
        if not self.suggested_output_path:
            self.generate_smart_output_name()
        
        default_name = os.path.basename(self.suggested_output_path)
        
        file_dialog = QFileDialog()
        file_dialog.setFileMode(QFileDialog.AnyFile)
        file_dialog.setAcceptMode(QFileDialog.AcceptSave)
        file_dialog.setDirectory(input_dir)  # 預設為輸入文件同目錄
        file_dialog.selectFile(default_name)
        file_dialog.setNameFilter("支援的文件 (*.txt *.doc *.docx *.xls *.xlsx *.ppt *.pptx);;所有文件 (*.*)")
        
        if file_dialog.exec_():
            file_paths = file_dialog.selectedFiles()
            if file_paths:
                self.output_file_path = file_paths[0]
                self.output_path_label.setText(os.path.basename(self.output_file_path))
                self.output_path_label.setStyleSheet("color: #000000;")
                
                # 更新UI偏好
                self.preference_manager.update_ui_preference('last_output_directory', 
                                                           os.path.dirname(self.output_file_path))
                
                self.update_convert_button_state()
                
    def update_convert_button_state(self):
        """更新轉換按鈕狀態"""
        if self.input_file_path and self.output_file_path:
            self.convert_button.setEnabled(True)
        else:
            self.convert_button.setEnabled(False)
            
    def start_conversion(self):
        """開始轉換"""
        if not self.input_file_path or not self.output_file_path:
            QMessageBox.warning(self, "警告", "請選擇輸入和輸出文件！")
            return
            
        # 檢查文件是否存在
        if not os.path.exists(self.input_file_path):
            QMessageBox.critical(self, "錯誤", "輸入文件不存在！")
            return
            
        # 檢查輸出目錄是否存在
        output_dir = os.path.dirname(self.output_file_path)
        if not os.path.exists(output_dir):
            QMessageBox.critical(self, "錯誤", "輸出目錄不存在！")
            return
            
        # 禁用按鈕
        self.convert_button.setEnabled(False)
        self.input_button.setEnabled(False)
        self.output_button.setEnabled(False)
        
        # 顯示進度條
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        
        # 獲取文件類型
        file_type = self.file_type_combo.currentText()
        if file_type == "自動檢測":
            file_ext = os.path.splitext(self.input_file_path)[1].upper()
            if file_ext == '.TXT':
                file_type = "TXT"
            elif file_ext == '.DOC':
                file_type = "DOC"
            elif file_ext == '.DOCX':
                file_type = "DOCX"
            elif file_ext == '.XLS':
                file_type = "XLS"
            elif file_ext == '.XLSX':
                file_type = "XLSX"
            elif file_ext == '.PPT':
                file_type = "PPT"
            elif file_ext == '.PPTX':
                file_type = "PPTX"
            else:
                QMessageBox.critical(self, "錯誤", "不支援的文件格式！")
                self.reset_ui_state()
                return
        
        # 獲取轉換模式
        conversion_mode = 't2s' if self.conversion_mode_combo.currentText() == "繁體轉簡體" else 's2t'
        
        # 創建並啟動工作線程
        self.worker = ConversionWorker(self.input_file_path, self.output_file_path, file_type, conversion_mode)
        self.worker.progress.connect(self.progress_bar.setValue)
        self.worker.status.connect(self.status_label.setText)
        self.worker.finished.connect(self.conversion_finished)
        self.worker.start()
        
        self.log_message(f"開始轉換：{os.path.basename(self.input_file_path)}")
        
    def conversion_finished(self, success, message):
        """轉換完成回調（增強版）"""
        self.reset_ui_state()
        
        if success:
            # 學習用戶偏好
            file_type = self.file_type_combo.currentText()
            conversion_mode = 't2s' if self.conversion_mode_combo.currentText() == "繁體轉簡體" else 's2t'
            
            # 提取轉換時間
            conversion_time = None
            if "耗時" in message:
                try:
                    time_str = message.split("耗時")[1].split("秒")[0].strip()
                    conversion_time = float(time_str)
                except:
                    pass
            
            self.preference_manager.learn_from_conversion(
                self.input_file_path,
                self.output_file_path,
                conversion_mode,
                file_type,
                conversion_time
            )
            
            QMessageBox.information(self, "成功", message)
            self.log_message(f"轉換成功：{os.path.basename(self.output_file_path)}")
        else:
            QMessageBox.critical(self, "錯誤", message)
            self.log_message(f"轉換失敗：{message}")
            
    def reset_ui_state(self):
        """重置UI狀態"""
        self.convert_button.setEnabled(True)
        self.input_button.setEnabled(True)
        self.output_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.progress_bar.setValue(0)
        
    def clear_selections(self):
        """清除選擇"""
        self.input_file_path = ""
        self.output_file_path = ""
        self.input_path_label.setText("未選擇文件")
        self.input_path_label.setStyleSheet("color: #666666; font-style: italic;")
        self.output_path_label.setText("未選擇輸出位置")
        self.output_path_label.setStyleSheet("color: #666666; font-style: italic;")
        self.file_type_combo.setCurrentText("自動檢測")
        self.conversion_mode_combo.setCurrentText("繁體轉簡體")
        self.status_label.setText("準備就緒")
        self.log_text.clear()
        self.update_convert_button_state()
        
    def log_message(self, message):
        """添加日誌消息"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.append(f"[{timestamp}] {message}")
    
    def create_menu_bar(self):
        """創建菜單欄"""
        menubar = self.menuBar()
        
        # 文件菜單
        file_menu = menubar.addMenu('文件')
        
        # 最近文件子菜單
        recent_menu = file_menu.addMenu('最近文件')
        self.update_recent_files_menu(recent_menu)
        
        file_menu.addSeparator()
        
        # 清除歷史
        clear_history_action = file_menu.addAction('清除歷史記錄')
        clear_history_action.triggered.connect(self.clear_conversion_history)
        
        # 設置菜單
        settings_menu = menubar.addMenu('設置')
        
        # 偏好設置
        preferences_action = settings_menu.addAction('偏好設置')
        preferences_action.triggered.connect(self.show_preferences_dialog)
        
        # 使用統計
        stats_action = settings_menu.addAction('使用統計')
        stats_action.triggered.connect(self.show_usage_statistics)
        
        # 幫助菜單
        help_menu = menubar.addMenu('幫助')
        about_action = help_menu.addAction('關於')
        about_action.triggered.connect(self.show_about)
    
    def generate_smart_output_name(self):
        """生成智能輸出文件名"""
        if not self.input_file_path:
            return
        
        conversion_mode = 't2s' if self.conversion_mode_combo.currentText() == "繁體轉簡體" else 's2t'
        
        smart_name, detected_lang = self.smart_naming.generate_smart_filename(
            self.input_file_path, 
            conversion_mode,
            self.preference_manager.preferences
        )
        
        # 更新語言檢測顯示
        lang_text = {
            'traditional': '繁體中文',
            'simplified': '簡體中文',
            'unknown': '未知語言'
        }.get(detected_lang, '未知語言')
        
        self.language_detection_label.setText(f"檢測到：{lang_text}")
        self.language_detection_label.setStyleSheet("color: #2196F3; font-weight: bold;")
        
        # 設置建議的輸出文件名（預設為輸入文件同目錄）
        input_dir = os.path.dirname(self.input_file_path)
        self.suggested_output_path = os.path.join(input_dir, smart_name)
        self.output_path_label.setText(f"建議：{smart_name}")
        self.output_path_label.setStyleSheet("color: #4CAF50; font-weight: bold;")
        
        # 自動設置輸出文件路徑
        self.output_file_path = self.suggested_output_path
        self.update_convert_button_state()
    
    def preview_conversion(self):
        """預覽轉換結果"""
        if not self.input_file_path:
            return
        
        try:
            # 讀取文件樣本
            sample_content = self.get_file_sample()
            
            if not sample_content:
                self.preview_text.setText("無法讀取文件內容")
                return
            
            # 檢測語言
            engine = ConversionEngine()
            detected_lang = engine.detect_language(sample_content)
            
            # 獲取轉換模式
            conversion_mode = 't2s' if self.conversion_mode_combo.currentText() == "繁體轉簡體" else 's2t'
            
            # 轉換樣本
            converted_sample = engine.convert_text(sample_content, conversion_mode)
            
            # 顯示預覽
            preview_text = f"原始：{sample_content[:200]}...\n\n轉換後：{converted_sample[:200]}..."
            self.preview_text.setText(preview_text)
            
        except Exception as e:
            self.preview_text.setText(f"預覽失敗：{str(e)}")
    
    def get_file_sample(self, max_chars=500):
        """獲取文件樣本"""
        try:
            with open(self.input_file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read(max_chars)
        except Exception:
            return ""
    
    def update_recent_files_menu(self, menu):
        """更新最近文件菜單"""
        menu.clear()
        
        recent_files = self.preference_manager.get_recent_files(5)
        
        if not recent_files:
            no_files_action = menu.addAction('暫無最近文件')
            no_files_action.setEnabled(False)
            return
        
        for file_info in recent_files:
            action_text = f"{os.path.basename(file_info['input_file'])} ({file_info['conversion_mode']})"
            action = menu.addAction(action_text)
            action.triggered.connect(lambda checked, path=file_info['input_file']: self.load_recent_file(path))
    
    def load_recent_file(self, file_path):
        """載入最近文件"""
        if os.path.exists(file_path):
            self.input_file_path = file_path
            self.input_path_label.setText(os.path.basename(file_path))
            self.input_path_label.setStyleSheet("color: #000000;")
            self.preview_button.setEnabled(True)
            self.generate_smart_output_name()
            self.update_convert_button_state()
        else:
            QMessageBox.warning(self, "警告", "文件不存在或已被移動")
    
    def clear_conversion_history(self):
        """清除轉換歷史"""
        reply = QMessageBox.question(self, "確認", "確定要清除所有轉換歷史記錄嗎？",
                                   QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.preference_manager.clear_history()
            QMessageBox.information(self, "成功", "歷史記錄已清除")
    
    def show_preferences_dialog(self):
        """顯示偏好設置對話框"""
        from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QCheckBox, QLineEdit, QPushButton
        
        dialog = QDialog(self)
        dialog.setWindowTitle("偏好設置")
        dialog.setModal(True)
        dialog.resize(400, 300)
        
        layout = QVBoxLayout(dialog)
        
        # 添加時間戳選項
        timestamp_checkbox = QCheckBox("在文件名中添加時間戳")
        timestamp_checkbox.setChecked(self.preference_manager.preferences.get('add_timestamp', False))
        layout.addWidget(timestamp_checkbox)
        
        # 默認輸出目錄
        layout.addWidget(QLabel("默認輸出目錄："))
        output_dir_edit = QLineEdit()
        output_dir_edit.setText(self.preference_manager.preferences.get('output_directory', ''))
        layout.addWidget(output_dir_edit)
        
        # 按鈕
        button_layout = QHBoxLayout()
        save_button = QPushButton("保存")
        cancel_button = QPushButton("取消")
        
        def save_preferences():
            self.preference_manager.preferences['add_timestamp'] = timestamp_checkbox.isChecked()
            self.preference_manager.preferences['output_directory'] = output_dir_edit.text()
            self.preference_manager.save_preferences()
            dialog.accept()
        
        save_button.clicked.connect(save_preferences)
        cancel_button.clicked.connect(dialog.reject)
        
        button_layout.addWidget(save_button)
        button_layout.addWidget(cancel_button)
        layout.addLayout(button_layout)
        
        dialog.exec_()
    
    def show_usage_statistics(self):
        """顯示使用統計"""
        stats = self.preference_manager.get_usage_statistics()
        
        stats_text = f"""
使用統計報告
================

總轉換次數：{stats['total_conversions']}
最後使用：{stats['last_used'] or '從未使用'}

最常用的文件類型：
"""
        for file_type, count in list(stats['most_used_file_types'].items())[:5]:
            stats_text += f"  {file_type}: {count} 次\n"
        
        stats_text += "\n最常用的轉換模式：\n"
        for mode, count in list(stats['most_used_conversion_modes'].items())[:3]:
            mode_name = "繁體轉簡體" if mode == 't2s' else "簡體轉繁體"
            stats_text += f"  {mode_name}: {count} 次\n"
        
        if stats['average_conversion_time'] > 0:
            stats_text += f"\n平均轉換時間：{stats['average_conversion_time']:.2f} 秒"
        
        QMessageBox.information(self, "使用統計", stats_text)
    
    def show_about(self):
        """顯示關於對話框"""
        about_text = """
繁體中文轉簡體中文文件轉換器 v2.0

功能特色：
• 支援 TXT、DOCX、XLSX、PPTX 格式
• 智能語言檢測和預覽
• 智能文件命名
• 用戶偏好學習
• 跨平台支援

開發者：AI Assistant
版本：2.0.0
        """
        QMessageBox.about(self, "關於", about_text)
    
    def close_application(self):
        """關閉應用程式"""
        # 檢查是否有正在進行的轉換
        if self.worker and self.worker.isRunning():
            reply = QMessageBox.question(self, "確認退出", 
                                       "轉換正在進行中，確定要退出嗎？",
                                       QMessageBox.Yes | QMessageBox.No,
                                       QMessageBox.No)
            if reply == QMessageBox.No:
                return
        
        # 保存用戶偏好
        try:
            self.preference_manager.save_preferences()
        except Exception as e:
            print(f"保存偏好失敗：{e}")
        
        # 關閉應用程式
        self.close()


def main():
    """主函數"""
    app = QApplication(sys.argv)
    app.setApplicationName("繁體中文轉簡體中文文件轉換器")
    
    # 設置應用程式圖標（如果有的話）
    # app.setWindowIcon(QIcon("icon.png"))
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

