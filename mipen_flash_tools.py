#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小米巨能写刷机工具
模拟小米设备刷机工具的功能
"""

import sys
import random
import argparse
import re
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time


class MIPenFlashTools:
    """小米巨能写刷机工具主类"""
    
    def __init__(self):
        self.name = "小米巨能写刷机工具"
        self.version = "1.0.0"
        self.progress_callback = None
    
    def get_random_result(self):
        """随机返回success或error（各50%概率）"""
        return random.choice(['success', 'error'])
    
    def download_firmware(self, device):
        """下载固件"""
        if self.progress_callback:
            self.progress_callback(0, f"正在下载设备 {device} 的固件...")
        
        # 模拟下载进度
        for i in range(1, 101):
            if self.progress_callback:
                self.progress_callback(i, f"正在下载设备 {device} 的固件... {i}%")
            time.sleep(0.02)  # 模拟下载时间
        
        result = self.get_random_result()
        if result == 'success':
            if self.progress_callback:
                self.progress_callback(100, "success download")
        else:
            if self.progress_callback:
                self.progress_callback(100, "error download")
        return result
    
    def flash_firmware(self, device, file_path, reboot=False):
        """刷机固件"""
        if reboot:
            if self.progress_callback:
                self.progress_callback(0, f"正在刷入固件 {file_path} 到设备 {device} 并重启...")
            
            # 模拟刷机进度
            for i in range(1, 101):
                if self.progress_callback:
                    self.progress_callback(i, f"正在刷入固件 {file_path} 到设备 {device} 并重启... {i}%")
                time.sleep(0.03)
            
            result = self.get_random_result()
            if result == 'success':
                if self.progress_callback:
                    self.progress_callback(100, "success reboot and flash")
            else:
                if self.progress_callback:
                    self.progress_callback(100, "error reboot and flash")
        else:
            if self.progress_callback:
                self.progress_callback(0, f"正在刷入固件 {file_path} 到设备 {device}...")
            
            # 模拟刷机进度
            for i in range(1, 101):
                if self.progress_callback:
                    self.progress_callback(i, f"正在刷入固件 {file_path} 到设备 {device}... {i}%")
                time.sleep(0.03)
            
            result = self.get_random_result()
            if result == 'success':
                if self.progress_callback:
                    self.progress_callback(100, "success flash")
            else:
                if self.progress_callback:
                    self.progress_callback(100, "error flash")
        return result
    
    def reboot_device(self, mode):
        """重启设备到指定模式"""
        mode_map = {
            'fastboot': 'fastboot',
            'recovery': 'recovery',
            'bootloader': 'bootloader',
            'system': 'system',
            'download': 'download'
        }
        
        if mode not in mode_map:
            if self.progress_callback:
                self.progress_callback(100, f"error: 不支持的重启模式 '{mode}'")
            return 'error'
        
        if self.progress_callback:
            self.progress_callback(0, f"正在重启设备到 {mode} 模式...")
        
        # 模拟重启进度
        for i in range(1, 101):
            if self.progress_callback:
                self.progress_callback(i, f"正在重启设备到 {mode} 模式... {i}%")
            time.sleep(0.01)
        
        result = self.get_random_result()
        if result == 'success':
            if self.progress_callback:
                self.progress_callback(100, f"success reboot {mode}")
        else:
            if self.progress_callback:
                self.progress_callback(100, f"error reboot {mode}")
        return result
    
    def oem_unlock(self, unlock_code=None):
        """OEM解锁"""
        if unlock_code is None:
            if self.progress_callback:
                self.progress_callback(50, "正在执行OEM解锁...")
            time.sleep(1)
            if self.progress_callback:
                self.progress_callback(100, "error")
            return 'error'
        else:
            # 验证解锁码格式（0x+8位任意字符）
            if re.match(r'^0x.{8}$', unlock_code):
                if self.progress_callback:
                    self.progress_callback(50, f"正在使用解锁码 {unlock_code} 执行OEM解锁...")
                time.sleep(1)
                if self.progress_callback:
                    self.progress_callback(100, "success")
                return 'success'
            else:
                if self.progress_callback:
                    self.progress_callback(100, "error: 无效的解锁码格式")
                return 'error'
    
    def show_help(self):
        """显示帮助信息"""
        help_text = """可用命令：

1. 下载固件:
   mpft download --device=Xiaomi/MIPEN/300/==kaco

2. 刷机固件:
   mpft flash --device=Xiaomi/MIPEN/300/==kaco --file=Xiaomi_MIPEN_300_kaco.img

3. 刷机并重启:
   mpft flash --device=Xiaomi/MIPEN/300/==kaco --file=Xiaomi_MIPEN_300_kaco.img --reboot

4. 重启命令:
   mpft reboot fastboot
   mpft reboot recovery
   mpft reboot bootloader
   mpft reboot system
   mpft reboot download

5. OEM解锁:
   mpft fastboot oem unlock
   mpft fastboot oem unlock==0x+解锁码

"""
        return help_text
    
    def parse_command(self, command_str):
        """解析并执行命令"""
        command_str = command_str.strip()
        
        if not command_str:
            return "error: 空命令"
        
        if command_str.lower() == 'help':
            return self.show_help()
        
        # 解析命令
        parts = command_str.split()
        if len(parts) < 2:
            return "error: 无效的命令格式"
        
        base_cmd = parts[0]
        if base_cmd != 'mpft':
            return "error: 命令必须以 'mpft' 开头"
        
        sub_cmd = parts[1]
        
        if sub_cmd == 'download':
            # 解析下载命令
            device = None
            for part in parts[2:]:
                if part.startswith('--device='):
                    device = part.split('=')[1]
            
            if device:
                return self.download_firmware(device)
            else:
                return "error: 缺少 --device 参数"
        
        elif sub_cmd == 'flash':
            # 解析刷机命令
            device = None
            file_path = None
            reboot = False
            
            for part in parts[2:]:
                if part.startswith('--device='):
                    device = part.split('=')[1]
                elif part.startswith('--file='):
                    file_path = part.split('=')[1]
                elif part == '--reboot':
                    reboot = True
            
            if device and file_path:
                return self.flash_firmware(device, file_path, reboot)
            else:
                missing = []
                if not device:
                    missing.append('--device')
                if not file_path:
                    missing.append('--file')
                return f"error: 缺少参数 {', '.join(missing)}"
        
        elif sub_cmd == 'reboot':
            # 解析重启命令
            if len(parts) >= 3:
                mode = parts[2]
                return self.reboot_device(mode)
            else:
                return "error: 缺少重启模式参数"
        
        elif sub_cmd == 'fastboot':
            # 解析fastboot命令
            if len(parts) >= 4 and parts[2] == 'oem':
                # 检查unlock命令
                if parts[3].startswith('unlock'):
                    unlock_code = None
                    # 检查是否有解锁码
                    if '==' in parts[3]:
                        unlock_code = parts[3].split('==')[1]
                    elif len(parts) >= 5:
                        # 检查下一个参数是否是解锁码
                        if parts[4].startswith('0x'):
                            unlock_code = parts[4]
                    
                    return self.oem_unlock(unlock_code)
            else:
                return "error: 无效的fastboot命令格式"
        
        else:
            return f"error: 未知命令 '{sub_cmd}'"


class MIPenFlashGUI:
    """小米巨能写刷机工具GUI界面"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("小米巨能写刷机工具")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # 创建工具实例
        self.tool = MIPenFlashTools()
        self.tool.progress_callback = self.update_progress
        
        # 创建界面组件
        self.create_widgets()
        
        # 绑定回车键
        self.command_entry.bind('<Return>', self.execute_command)
        
        # 设置焦点
        self.command_entry.focus()
    
    def create_widgets(self):
        """创建界面组件"""
        # 顶部标题
        title_frame = ttk.Frame(self.root)
        title_frame.pack(fill='x', padx=10, pady=5)
        
        title_label = ttk.Label(title_frame, text="=== 小米巨能写刷机工具===", 
                               font=('微软雅黑', 14, 'bold'))
        title_label.pack()
        
        # 进度条
        progress_frame = ttk.Frame(self.root)
        progress_frame.pack(fill='x', padx=10, pady=5)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, length=780)
        self.progress_bar.pack(side='left', fill='x', expand=True)
        
        self.progress_label = ttk.Label(progress_frame, text="就绪", width=20)
        self.progress_label.pack(side='right', padx=(10, 0))
        
        # 输出区域
        output_frame = ttk.Frame(self.root)
        output_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, height=20, width=80,
                                                    wrap='word', font=('微软雅黑', 10),
                                                    state='normal')
        self.output_text.pack(fill='both', expand=True)
        # 设置输出区域为只读
        self.output_text.config(state='disabled')
        
        # 输入区域
        input_frame = ttk.Frame(self.root)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        command_label = ttk.Label(input_frame, text="mpft>")
        command_label.pack(side='left')
        
        self.command_entry = ttk.Entry(input_frame, font=('微软雅黑', 10))
        self.command_entry.pack(side='left', fill='x', expand=True, padx=(5, 5))
        
        execute_button = ttk.Button(input_frame, text="执行", command=self.execute_command)
        execute_button.pack(side='left')
        
        help_button = ttk.Button(input_frame, text="帮助", command=self.show_help)
        help_button.pack(side='left', padx=(5, 0))
        
        clear_button = ttk.Button(input_frame, text="清空", command=self.clear_output)
        clear_button.pack(side='left', padx=(5, 0))
        
        # 初始输出
        self.add_output("=== 小米巨能写刷机工具 v1.0.0 ===")
        self.add_output("输入 'help' 查看可用命令")
        self.add_output("输入命令后按回车或点击执行按钮")
        self.add_output("-" * 50)
    
    def add_output(self, text):
        """添加输出文本"""
        self.output_text.config(state='normal')
        self.output_text.insert('end', text + '\n')
        self.output_text.see('end')
        self.output_text.config(state='disabled')
        self.root.update_idletasks()
    
    def clear_output(self):
        """清空输出区域"""
        self.output_text.config(state='normal')
        self.output_text.delete('1.0', 'end')
        self.output_text.config(state='disabled')
        self.add_output("输出已清空")
        self.add_output("-" * 50)
    
    def update_progress(self, value, text):
        """更新进度条"""
        self.progress_var.set(value)
        self.progress_label.config(text=text)
        self.root.update_idletasks()
        
        # 如果进度完成，添加到输出
        if value == 100:
            self.add_output(text)
    
    def execute_command(self, event=None):
        """执行命令"""
        command = self.command_entry.get().strip()
        if not command:
            return
        
        # 添加命令到输出
        self.add_output(f"mpft> {command}")
        
        # 清空输入框
        self.command_entry.delete(0, 'end')
        
        # 重置进度条
        self.update_progress(0, "正在执行...")
        
        # 在新线程中执行命令，避免阻塞GUI
        def run_command():
            try:
                result = self.tool.parse_command(command)
                if isinstance(result, str) and not result.startswith('正在'):
                    self.root.after(0, lambda: self.add_output(result))
            except Exception as e:
                self.root.after(0, lambda: self.add_output(f"error: {str(e)}"))
            finally:
                self.root.after(0, lambda: self.update_progress(0, "就绪"))
                self.root.after(0, lambda: self.command_entry.focus())
        
        thread = threading.Thread(target=run_command)
        thread.daemon = True
        thread.start()
    
    def show_help(self):
        """显示帮助信息"""
        self.add_output("mpft>help")
        help_text = self.tool.show_help()
        self.add_output(help_text)
        self.add_output("-" * 50)


def main():
    """主函数"""
    # 命令行参数解析
    parser = argparse.ArgumentParser(description='小米巨能写刷机工具')
    parser.add_argument('--cli', action='store_true', help='使用命令行界面')
    parser.add_argument('command', nargs='*', help='要执行的命令')
    
    args = parser.parse_args()
    
    if args.cli:
        # 使用命令行界面
        tool = MIPenFlashTools()
        
        if args.command:
            # 执行单条命令
            result = tool.parse_command(' '.join(args.command))
            if isinstance(result, str):
                print(result)
        else:
            # 进入交互模式
            print("=== 小米巨能写刷机工具===")
            print("输入 'help' 查看可用命令")
            print("输入 'exit' 退出程序")
            print("-" * 40)
            
            while True:
                try:
                    command = input("mpft> ").strip()
                    if command.lower() == 'exit':
                        print("退出程序...")
                        break
                    
                    result = tool.parse_command(command)
                    if isinstance(result, str):
                        print(result)
                        
                except KeyboardInterrupt:
                    print("\n\n使用 'exit' 命令退出程序")
                except EOFError:
                    print("\n\n退出程序...")
                    break
    else:
        # 使用GUI界面
        root = tk.Tk()
        app = MIPenFlashGUI(root)
        
        # 如果有命令参数，自动执行
        if args.command:
            root.after(100, lambda: app.command_entry.insert(0, ' '.join(args.command)))
            root.after(200, app.execute_command)
        
        root.mainloop()


if __name__ == "__main__":
    main()
