"""
uiautomator2 QQ UI元素定位演示程序

本程序演示了uiautomator2是如何找到QQ软件UI元素的定位方法
"""

import uiautomator2 as u2
import time
import json


def print_section(title):
    """打印分隔标题"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def explain_locator_methods():
    """解释uiautomator2的定位方法"""
    print_section("uiautomator2定位元素的方法")
    
    methods = {
        "1. resourceId定位": {
            "说明": "通过Android的resource-id属性定位，这是最可靠的定位方式",
            "示例": "d(resourceId='com.tencent.mobileqq:id/xxx')",
            "原理": "每个UI元素在Android中都有唯一的resource-id，类似于HTML的id属性"
        },
        "2. text定位": {
            "说明": "通过元素的文本内容定位",
            "示例": "d(text='登录') 或 d(textContains='登')",
            "原理": "查找显示文本完全匹配或包含指定文本的元素"
        },
        "3. description定位": {
            "说明": "通过content-desc属性定位，常用于无障碍访问",
            "示例": "d(description='搜索')",
            "原理": "content-desc是Android为无障碍功能提供的描述性文本"
        },
        "4. className定位": {
            "说明": "通过元素的类名定位，如TextView、Button等",
            "示例": "d(className='android.widget.TextView')",
            "原理": "Android UI元素都有对应的类名，但通常不够精确"
        },
        "5. 组合定位": {
            "说明": "组合多个属性进行精确定位",
            "示例": "d(className='Button', text='确定')",
            "原理": "同时满足多个条件，提高定位准确性"
        },
        "6. XPath定位": {
            "说明": "使用XPath表达式定位元素",
            "示例": "d.xpath('//*[@text=\"登录\"]')",
            "原理": "通过XML路径表达式在UI层级树中查找元素"
        }
    }
    
    for method, info in methods.items():
        print(f"\n{method}:")
        for key, value in info.items():
            print(f"  {key}: {value}")


def get_ui_hierarchy(d):
    """获取当前页面的UI层级结构"""
    print_section("获取UI层级结构")
    
    try:
        # 获取当前页面的XML dump
        xml_content = d.dump_hierarchy()
        
        # 保存到文件以便查看
        with open("ui_hierarchy.xml", "w", encoding="utf-8") as f:
            f.write(xml_content)
        
        print("✓ UI层级结构已保存到 ui_hierarchy.xml 文件")
        print("  这个XML文件包含了当前页面的所有UI元素及其属性")
        print("  你可以用文本编辑器打开查看完整的元素结构")
        
        # 显示前500个字符作为预览
        print("\n【UI层级预览（前500字符）】:")
        print(xml_content[:500] + "...")
        
        return xml_content
    except Exception as e:
        print(f"✗ 获取UI层级失败: {e}")
        return None


def demonstrate_element_location(d):
    """演示如何定位QQ的UI元素"""
    print_section("QQ UI元素定位演示")
    
    print("\n【步骤1: 等待QQ启动完成】")
    time.sleep(3)  # 等待应用启动
    
    print("\n【步骤2: 获取当前页面信息】")
    try:
        # 获取当前应用的包名
        current_app = d.app_current()
        print(f"当前应用: {current_app.get('package', '未知')}")
        print(f"当前Activity: {current_app.get('activity', '未知')}")
    except Exception as e:
        print(f"获取应用信息失败: {e}")
    
    print("\n【步骤3: 查找常见的UI元素】")
    
    # 演示不同的定位方式
    locators = [
        {
            "name": "查找所有TextView元素",
            "method": "d(className='android.widget.TextView')",
            "code": lambda: d(className='android.widget.TextView')
        },
        {
            "name": "查找所有Button元素",
            "method": "d(className='android.widget.Button')",
            "code": lambda: d(className='android.widget.Button')
        },
        {
            "name": "查找所有ImageView元素",
            "method": "d(className='android.widget.ImageView')",
            "code": lambda: d(className='android.widget.ImageView')
        }
    ]
    
    for locator in locators:
        try:
            print(f"\n尝试定位: {locator['name']}")
            print(f"定位方法: {locator['method']}")
            elements = locator['code']()
            count = len(elements)
            print(f"✓ 找到 {count} 个元素")
            
            # 显示前3个元素的详细信息
            if count > 0:
                print("  前3个元素信息:")
                for i, elem in enumerate(elements[:3]):
                    try:
                        info = elem.info
                        print(f"    元素{i+1}:")
                        print(f"      - text: {info.get('text', '无')}")
                        print(f"      - resourceId: {info.get('resourceId', '无')}")
                        print(f"      - className: {info.get('className', '无')}")
                        print(f"      - description: {info.get('contentDescription', '无')}")
                    except:
                        print(f"    元素{i+1}: 无法获取详细信息")
        except Exception as e:
            print(f"✗ 定位失败: {e}")


def explain_how_it_works():
    """解释uiautomator2的工作原理"""
    print_section("uiautomator2工作原理")
    
    explanation = """
uiautomator2定位UI元素的完整流程：

1. 【设备连接】
   - 通过ADB连接到Android设备
   - 在设备上安装uiautomator2服务端（ATX agent）

2. 【获取UI层级】
   - 调用Android的UI Automator框架
   - 获取当前Activity的UI层级树（XML格式）
   - 这个层级树包含了所有可见UI元素的完整信息

3. 【元素属性提取】
   每个UI元素包含以下属性：
   - resourceId: 资源的唯一标识符（最可靠）
   - text: 元素显示的文本内容
   - className: 元素的类名（如TextView、Button）
   - contentDescription: 无障碍描述
   - bounds: 元素在屏幕上的坐标位置
   - clickable: 是否可点击
   - enabled: 是否启用

4. 【定位策略】
   - 根据提供的定位条件（resourceId、text等）
   - 在UI层级树中搜索匹配的元素
   - 支持多种定位方式组合使用

5. 【元素操作】
   - 找到元素后，通过坐标或元素对象进行操作
   - 可以执行点击、输入、滑动等操作

【为什么需要resourceId？】
- resourceId是Android开发时定义的唯一标识
- 类似于HTML中的id属性
- 即使UI文本改变，resourceId通常保持不变
- 这是最稳定可靠的定位方式

【如何查看元素的resourceId？】
- 使用Android Studio的Layout Inspector
- 使用uiautomator2的dump_hierarchy()方法
- 使用adb shell uiautomator dump命令
"""
    print(explanation)


def main():
    """主函数"""
    print_section("uiautomator2 QQ UI元素定位演示程序")
    
    # 解释定位方法
    explain_locator_methods()
    
    # 解释工作原理
    explain_how_it_works()
    
    print_section("开始实际操作演示")
    
    try:
        # 连接设备
        print("\n【连接设备】")
        d = u2.connect()  # 默认连接第一个设备
        print(f"✓ 设备连接成功: {d.device_info}")
        
        # 启动QQ
        print("\n【启动QQ应用】")
        d.app_start("com.tencent.mobileqq")
        print("✓ QQ应用已启动")
        
        # 等待应用启动
        time.sleep(2)
        
        # 获取UI层级
        get_ui_hierarchy(d)
        
        # 演示元素定位
        demonstrate_element_location(d)
        
        print_section("演示完成")
        print("\n提示:")
        print("1. 查看 ui_hierarchy.xml 文件了解完整的UI结构")
        print("2. 使用Android Studio的Layout Inspector可以可视化查看UI元素")
        print("3. resourceId是最可靠的定位方式，建议优先使用")
        print("4. 可以通过元素的text、description等属性辅助定位")
        
    except Exception as e:
        print(f"\n✗ 程序执行出错: {e}")
        print("\n请确保:")
        print("1. 设备已通过ADB连接")
        print("2. 已安装uiautomator2: pip install uiautomator2")
        print("3. 设备上已安装QQ应用")


if __name__ == "__main__":
    main()

