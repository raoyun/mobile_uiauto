"""
便捷的UI元素定位工具介绍和使用示例

本程序介绍了几种更便捷的定位UI元素的方法和工具
"""

import uiautomator2 as u2
import subprocess
import webbrowser
import time
import os


def print_section(title):
    """打印分隔标题"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def introduce_tools():
    """介绍各种定位工具"""
    print_section("便捷的UI元素定位工具")
    
    tools = {
        "1. Weditor (推荐)": {
            "描述": "基于Web的UI检查器，专为uiautomator2设计",
            "优点": [
                "可视化界面，直观易用",
                "实时查看UI层级结构",
                "点击元素自动生成定位代码",
                "支持截图和元素高亮",
                "跨平台，只需浏览器"
            ],
            "安装": "pip install weditor",
            "使用": "weditor  # 然后在浏览器打开 http://localhost:17310",
            "适用场景": "日常开发和调试，最推荐使用"
        },
        "2. uiautodev": {
            "描述": "命令行工具，可以快速查看和定位元素",
            "优点": [
                "命令行操作，快速高效",
                "可以快速查看元素属性",
                "支持交互式定位"
            ],
            "安装": "pip install -U uiautodev",
            "使用": "uiautodev",
            "适用场景": "命令行环境，快速定位"
        },
        "3. Android Studio Layout Inspector": {
            "描述": "Android官方开发工具",
            "优点": [
                "官方工具，功能强大",
                "可以查看详细的布局信息",
                "支持实时查看运行中的应用"
            ],
            "安装": "下载Android Studio",
            "使用": "Tools > Layout Inspector",
            "适用场景": "开发环境，需要详细分析布局"
        },
        "4. uiautomatorviewer (已废弃)": {
            "描述": "Android SDK自带的工具（已废弃）",
            "说明": "Android SDK工具，但Google已不再维护，建议使用Weditor替代"
        }
    }
    
    for tool_name, info in tools.items():
        print(f"\n{tool_name}")
        print("-" * 70)
        if "描述" in info:
            print(f"描述: {info['描述']}")
        if "优点" in info:
            print("优点:")
            for advantage in info['优点']:
                print(f"  - {advantage}")
        if "安装" in info:
            print(f"安装: {info['安装']}")
        if "使用" in info:
            print(f"使用: {info['使用']}")
        if "适用场景" in info:
            print(f"适用场景: {info['适用场景']}")


def demonstrate_weditor():
    """演示如何使用Weditor"""
    print_section("Weditor使用演示")
    
    print("""
[Weditor使用步骤]:

1. 安装Weditor:
   pip install weditor

2. 启动Weditor:
   weditor
   
   启动后会自动打开浏览器，如果没有自动打开，手动访问:
   http://localhost:17310

3. 连接设备:
   - 在浏览器中选择你的设备
   - 点击"连接"按钮

4. 查看UI元素:
   - 左侧显示UI层级树
   - 右侧显示当前页面截图
   - 点击截图中的元素，左侧会自动定位到对应节点

5. 获取定位代码:
   - 点击元素后，在右侧属性面板可以看到:
     * resourceId
     * text
     * className
     * bounds (坐标)
   - 可以直接复制这些属性用于定位

6. 生成定位代码:
   - Weditor会自动生成多种定位方式的代码
   - 可以直接复制使用

[示例定位代码生成]:
点击一个按钮后，Weditor可能会生成:
  d(resourceId="com.tencent.mobileqq:id/login_btn").click()
  d(text="登录").click()
  d(description="登录按钮").click()
""")


def demonstrate_uiautodev():
    """演示如何使用uiautodev"""
    print_section("uiautodev使用演示")
    
    print("""
[uiautodev使用步骤]:

1. 安装uiautodev:
   pip install -U uiautodev

2. 启动uiautodev:
   uiautodev
   
   这会启动一个交互式界面

3. 基本命令:
   - 查看当前页面: dump
   - 查找元素: find <条件>
   - 点击元素: click <条件>
   - 获取元素信息: info <条件>

4. 示例:
   uiautodev> dump  # 查看UI层级
   uiautodev> find text=登录  # 查找文本为"登录"的元素
   uiautodev> click resourceId=com.tencent.mobileqq:id/btn
""")


def create_weditor_helper():
    """创建一个辅助脚本来启动Weditor"""
    print_section("创建Weditor启动辅助脚本")
    
    script_content = """#!/usr/bin/env python
# -*- coding: utf-8 -*-
\"\"\"
Weditor启动辅助脚本
\"\"\"

import subprocess
import webbrowser
import time
import sys

def start_weditor():
    \"\"\"启动Weditor并打开浏览器\"\"\"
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
        print("\\n正在停止Weditor...")
        process.terminate()
        print("Weditor已停止")

if __name__ == "__main__":
    start_weditor()
"""
    
    with open("start_weditor.py", "w", encoding="utf-8") as f:
        f.write(script_content)
    
    print("[OK] 已创建 start_weditor.py 脚本")
    print("  运行方式: python start_weditor.py")


def create_element_finder_helper():
    """创建一个元素查找辅助工具"""
    print_section("创建元素查找辅助工具")
    
    script_content = """#!/usr/bin/env python
# -*- coding: utf-8 -*-
\"\"\"
元素查找辅助工具 - 快速查找和显示元素信息
\"\"\"

import uiautomator2 as u2
import sys

def find_elements(d, condition_type, condition_value):
    \"\"\"查找元素并显示详细信息\"\"\"
    try:
        if condition_type == "resourceId":
            elements = d(resourceId=condition_value)
        elif condition_type == "text":
            elements = d(text=condition_value)
        elif condition_type == "textContains":
            elements = d(textContains=condition_value)
        elif condition_type == "description":
            elements = d(description=condition_value)
        elif condition_type == "className":
            elements = d(className=condition_value)
        else:
            print(f"不支持的定位类型: {condition_type}")
            return
        
        count = len(elements)
        print(f"\\n找到 {count} 个元素")
        
        if count == 0:
            print("未找到匹配的元素")
            return
        
        print("\\n元素详细信息:")
        print("-" * 70)
        for i, elem in enumerate(elements):
            try:
                info = elem.info
                print(f"\\n[元素 {i+1}]")
                print(f"  resourceId: {info.get('resourceId', '无')}")
                print(f"  text: {info.get('text', '无')}")
                print(f"  className: {info.get('className', '无')}")
                print(f"  description: {info.get('contentDescription', '无')}")
                print(f"  bounds: {info.get('bounds', '无')}")
                print(f"  clickable: {info.get('clickable', False)}")
                print(f"  enabled: {info.get('enabled', False)}")
                
                # 生成定位代码
                print(f"\\n  定位代码示例:")
                if info.get('resourceId'):
                    print(f"    d(resourceId='{info['resourceId']}')")
                if info.get('text'):
                    print(f"    d(text='{info['text']}')")
                if info.get('contentDescription'):
                    print(f"    d(description='{info['contentDescription']}')")
                    
            except Exception as e:
                print(f"  获取元素信息失败: {e}")
                
    except Exception as e:
        print(f"查找元素失败: {e}")


def main():
    \"\"\"主函数\"\"\"
    if len(sys.argv) < 3:
        print("用法: python element_finder.py <类型> <值>")
        print("\\n类型选项:")
        print("  resourceId    - 通过resourceId查找")
        print("  text          - 通过text查找（完全匹配）")
        print("  textContains - 通过text查找（包含）")
        print("  description  - 通过description查找")
        print("  className    - 通过className查找")
        print("\\n示例:")
        print("  python element_finder.py text 登录")
        print("  python element_finder.py resourceId com.tencent.mobileqq:id/login_btn")
        return
    
    condition_type = sys.argv[1]
    condition_value = sys.argv[2]
    
    print(f"正在连接设备...")
    try:
        d = u2.connect()
        print(f"[OK] 设备连接成功")
        
        print(f"\\n正在查找: {condition_type} = {condition_value}")
        find_elements(d, condition_type, condition_value)
        
    except Exception as e:
        print(f"连接设备失败: {e}")
        print("请确保设备已通过ADB连接")


if __name__ == "__main__":
    main()
"""
    
    with open("element_finder.py", "w", encoding="utf-8") as f:
        f.write(script_content)
    
    print("[OK] 已创建 element_finder.py 工具")
    print("  使用方式:")
    print("    python element_finder.py text 登录")
    print("    python element_finder.py resourceId com.tencent.mobileqq:id/btn")


def show_best_practices():
    """显示最佳实践"""
    print_section("元素定位最佳实践")
    
    practices = """
[推荐的工具使用流程]:

1. [开发阶段 - 使用Weditor]
   - 启动Weditor查看UI结构
   - 点击元素获取定位信息
   - 复制生成的定位代码
   - 这是最直观高效的方式

2. [调试阶段 - 使用element_finder.py]
   - 快速验证定位是否准确
   - 查看元素的详细属性
   - 测试不同的定位方式

3. [定位优先级]:
   ① resourceId (最稳定，优先使用)
   ② text (如果resourceId不可用)
   ③ description (无障碍描述)
   ④ className + 其他属性组合
   ⑤ XPath (最后选择，性能较差)

4. [定位技巧]:
   - 优先使用resourceId，因为它最稳定
   - 如果元素没有resourceId，使用text
   - 避免使用坐标定位，适配性差
   - 使用组合定位提高准确性
   - 定期检查定位是否仍然有效

5. [常见问题]:
   - 元素找不到: 检查是否在正确的页面，等待页面加载
   - 定位不稳定: 使用resourceId替代text
   - 动态元素: 使用textContains或XPath
"""
    print(practices)


def main():
    """主函数"""
    print_section("便捷的UI元素定位工具指南")
    
    # 介绍各种工具
    introduce_tools()
    
    # 演示Weditor
    demonstrate_weditor()
    
    # 演示uiautodev
    demonstrate_uiautodev()
    
    # 创建辅助工具
    create_weditor_helper()
    create_element_finder_helper()
    
    # 显示最佳实践
    show_best_practices()
    
    print_section("总结")
    print("""
[推荐方案]:
1. 日常开发: 使用 Weditor (最推荐)
2. 快速查找: 使用 element_finder.py
3. 命令行: 使用 uiautodev

[下一步操作]:
1. 安装Weditor: pip install weditor
2. 运行: python start_weditor.py
3. 在浏览器中查看和定位元素
4. 使用element_finder.py验证定位
""")


if __name__ == "__main__":
    main()

