#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Weditor启动辅助脚本
"""

import subprocess
import webbrowser
import time
import sys

def start_weditor():
    """启动Weditor并打开浏览器"""
    print("正在启动Weditor...")
    print("如果浏览器没有自动打开，请手动访问: http://localhost:17310")
    print("按 Ctrl+C 停止Weditor")
    
    try:
        # 启动Weditor
        process = subprocess.Popen([sys.executable, "-m", "weditor"])
        
        # 等待服务启动
        time.sleep(3)
        
        # 尝试打开浏览器
        try:
            webbrowser.open("http://localhost:17310")
        except:
            print("无法自动打开浏览器，请手动访问: http://localhost:17310")
        
        # 等待用户中断
        process.wait()
    except KeyboardInterrupt:
        print("\n正在停止Weditor...")
        process.terminate()
        print("Weditor已停止")

if __name__ == "__main__":
    start_weditor()
