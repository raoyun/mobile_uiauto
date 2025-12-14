# uiautomator2 QQ UI元素定位工具集

这是一个基于 uiautomator2 的 Android UI 自动化测试工具集，专门用于演示和帮助定位 QQ 应用的 UI 元素。项目包含了完整的定位方法说明、实用工具和最佳实践指南。

## 📋 项目简介

本项目提供了以下功能：

- **UI元素定位演示**：详细演示 uiautomator2 如何定位 QQ 应用的 UI 元素
- **定位工具介绍**：介绍多种便捷的 UI 元素定位工具（Weditor、uiautodev 等）
- **实用辅助工具**：提供快速查找和定位元素的命令行工具
- **最佳实践指南**：包含元素定位的优先级和技巧

## 🚀 快速开始

### 环境要求

- Python 3.7+
- Android 设备（已开启 USB 调试）
- ADB 工具已安装并配置

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd uiauto2_test
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

**注意**：如果在 Windows 上安装 `weditor` 失败，请使用：
```bash
pip install setuptools
pip install git+https://github.com/openatx/weditor.git
```

3. **连接设备**
```bash
adb devices
```

确保设备已连接并显示为 `device` 状态。

## 📁 项目结构

```
uiauto2_test/
├── README.md                    # 项目说明文档
├── requirements.txt            # Python依赖包
├── qq_ui_locator_demo.py        # QQ UI元素定位演示程序
├── element_locator_tools.py     # 定位工具介绍和说明
├── element_finder.py           # 元素查找辅助工具
├── start_weditor.py            # Weditor启动脚本
└── ui_hierarchy.xml            # UI层级结构文件（运行后生成）
```

## 🛠️ 工具说明

### 1. qq_ui_locator_demo.py

演示 uiautomator2 如何定位 QQ 应用的 UI 元素，包括：

- 各种定位方法的详细说明
- uiautomator2 工作原理解释
- 实际操作演示
- UI 层级结构获取

**使用方法：**
```bash
python qq_ui_locator_demo.py
```

**功能：**
- 自动连接设备
- 启动 QQ 应用
- 获取并保存 UI 层级结构到 `ui_hierarchy.xml`
- 演示多种定位方式查找元素

### 2. element_locator_tools.py

介绍便捷的 UI 元素定位工具，包括：

- Weditor（推荐）
- uiautodev
- Android Studio Layout Inspector
- 最佳实践指南

**使用方法：**
```bash
python element_locator_tools.py
```

运行后会生成两个辅助工具：
- `start_weditor.py` - Weditor 启动脚本
- `element_finder.py` - 元素查找工具

### 3. element_finder.py

快速查找和显示元素信息的命令行工具。

**使用方法：**
```bash
# 通过text查找
python element_finder.py text 登录

# 通过resourceId查找
python element_finder.py resourceId com.tencent.mobileqq:id/login_btn

# 通过textContains查找
python element_finder.py textContains 登

# 通过description查找
python element_finder.py description 搜索按钮

# 通过className查找
python element_finder.py className android.widget.Button
```

**输出信息：**
- 元素数量
- 每个元素的详细信息（resourceId、text、className、description、bounds等）
- 自动生成的定位代码示例

### 4. start_weditor.py

Weditor 启动辅助脚本，自动启动 Weditor 并打开浏览器。

**使用方法：**
```bash
python start_weditor.py
```

然后在浏览器中访问 `http://localhost:17310` 即可使用 Weditor 可视化查看和定位 UI 元素。

## 📖 uiautomator2 定位方法

### 1. resourceId 定位（推荐）

最稳定可靠的定位方式：

```python
d(resourceId="com.tencent.mobileqq:id/login_btn").click()
```

### 2. text 定位

通过元素的文本内容定位：

```python
d(text="登录").click()
d(textContains="登").click()  # 部分匹配
```

### 3. description 定位

通过 content-desc 属性定位：

```python
d(description="搜索按钮").click()
```

### 4. className 定位

通过元素的类名定位：

```python
d(className="android.widget.Button").click()
```

### 5. 组合定位

组合多个属性进行精确定位：

```python
d(className="Button", text="确定").click()
```

### 6. XPath 定位

使用 XPath 表达式定位：

```python
d.xpath('//*[@text="登录"]').click()
```

## 🎯 定位优先级

建议按以下优先级选择定位方式：

1. **resourceId** - 最稳定，优先使用
2. **text** - 如果 resourceId 不可用
3. **description** - 无障碍描述
4. **className + 其他属性组合** - 提高准确性
5. **XPath** - 最后选择，性能较差

## 🔧 使用 Weditor（推荐）

Weditor 是基于 Web 的 UI 检查器，专为 uiautomator2 设计，是最直观高效的元素定位工具。

### 安装

```bash
# 如果 pip install weditor 失败，使用：
pip install setuptools
pip install git+https://github.com/openatx/weditor.git
```

### 启动

```bash
# 方式1：直接运行
python -m weditor

# 方式2：使用启动脚本
python start_weditor.py
```

### 使用步骤

1. 在浏览器中打开 `http://localhost:17310`
2. 选择你的设备并点击"连接"
3. 左侧显示 UI 层级树，右侧显示当前页面截图
4. 点击截图中的元素，左侧会自动定位到对应节点
5. 在右侧属性面板查看元素的 resourceId、text、className 等属性
6. 复制生成的定位代码

## 📝 示例代码

### 基本使用

```python
import uiautomator2 as u2

# 连接设备
d = u2.connect()

# 启动QQ应用
d.app_start("com.tencent.mobileqq")

# 等待应用启动
import time
time.sleep(2)

# 通过resourceId定位并点击
d(resourceId="com.tencent.mobileqq:id/login_btn").click()

# 通过text定位并输入
d(text="账号").set_text("your_account")

# 获取UI层级
xml_content = d.dump_hierarchy()
with open("ui_hierarchy.xml", "w", encoding="utf-8") as f:
    f.write(xml_content)
```

## ⚠️ 常见问题

### 1. 设备连接失败

**问题**：`adb devices` 显示设备未连接

**解决**：
- 检查 USB 调试是否开启
- 检查 USB 连接线
- 尝试重新连接设备
- 运行 `adb kill-server && adb start-server`

### 2. 元素找不到

**问题**：定位元素时提示找不到

**解决**：
- 检查是否在正确的页面
- 等待页面加载完成（使用 `time.sleep()`）
- 检查定位方式是否正确
- 使用 `element_finder.py` 验证定位

### 3. Weditor 安装失败

**问题**：在 Windows 上 `pip install weditor` 失败

**解决**：
```bash
pip install setuptools
pip install git+https://github.com/openatx/weditor.git
```

### 4. 定位不稳定

**问题**：使用 text 定位时，元素有时找不到

**解决**：
- 优先使用 resourceId 定位
- 使用 textContains 进行部分匹配
- 使用组合定位提高准确性

## 📚 相关资源

- [uiautomator2 官方文档](https://github.com/openatx/uiautomator2)
- [Weditor GitHub](https://github.com/openatx/weditor)
- [Android UI Automator 文档](https://developer.android.com/training/testing/ui-automator)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证。

## 👤 作者

如有问题或建议，欢迎联系。

---

**提示**：首次使用前，请确保设备已通过 ADB 连接，并且设备上已安装目标应用（如 QQ）。

