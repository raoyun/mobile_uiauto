#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
元素查找辅助工具 - 快速查找和显示元素信息
"""

import uiautomator2 as u2
import sys

def find_elements(d, condition_type, condition_value):
    """查找元素并显示详细信息"""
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
        print(f"\n找到 {count} 个元素")
        
        if count == 0:
            print("未找到匹配的元素")
            return
        
        print("\n元素详细信息:")
        print("-" * 70)
        for i, elem in enumerate(elements):
            try:
                info = elem.info
                print(f"\n[元素 {i+1}]")
                print(f"  resourceId: {info.get('resourceId', '无')}")
                print(f"  text: {info.get('text', '无')}")
                print(f"  className: {info.get('className', '无')}")
                print(f"  description: {info.get('contentDescription', '无')}")
                print(f"  bounds: {info.get('bounds', '无')}")
                print(f"  clickable: {info.get('clickable', False)}")
                print(f"  enabled: {info.get('enabled', False)}")
                
                # 生成定位代码
                print(f"\n  定位代码示例:")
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
    """主函数"""
    if len(sys.argv) < 3:
        print("用法: python element_finder.py <类型> <值>")
        print("\n类型选项:")
        print("  resourceId    - 通过resourceId查找")
        print("  text          - 通过text查找（完全匹配）")
        print("  textContains - 通过text查找（包含）")
        print("  description  - 通过description查找")
        print("  className    - 通过className查找")
        print("\n示例:")
        print("  python element_finder.py text 登录")
        print("  python element_finder.py resourceId com.tencent.mobileqq:id/login_btn")
        return
    
    condition_type = sys.argv[1]
    condition_value = sys.argv[2]
    
    print(f"正在连接设备...")
    try:
        d = u2.connect()
        print(f"[OK] 设备连接成功")
        
        print(f"\n正在查找: {condition_type} = {condition_value}")
        find_elements(d, condition_type, condition_value)
        
    except Exception as e:
        print(f"连接设备失败: {e}")
        print("请确保设备已通过ADB连接")


if __name__ == "__main__":
    main()
