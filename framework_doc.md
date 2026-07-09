# Playwright 自动化测试框架 - 完整文档

## 目录

1. [框架概述](#1-框架概述)
2. [项目结构](#2-项目结构)
3. [核心模块详解](#3-核心模块详解)
   3.1 [配置模块](#31-配置模块)
   3.2 [浏览器引擎模块](#32-浏览器引擎模块)
   3.3 [页面基类](#33-页面基类)
   3.4 [页面对象模型](#34-页面对象模型)
   3.5 [测试用例模块](#35-测试用例模块)
   3.6 [测试报告模块](#36-测试报告模块)
   3.7 [工具函数模块](#37-工具函数模块)
4. [运行方式](#4-运行方式)
5. [配置说明](#5-配置说明)
6. [编写新测试用例](#6-编写新测试用例)
7. [最佳实践](#7-最佳实践)

---

## 1. 框架概述

本框架基于 Python Playwright 构建，采用 Page Object Model (POM) 设计模式，提供完整的自动化测试解决方案。

### 核心特点

- **模块化设计**：各模块职责清晰，易于维护和扩展
- **POM模式**：页面元素和操作封装在页面对象中，降低代码重复
- **丰富的工具函数**：提供日志、时间、文件、装饰器等工具
- **完整的测试报告**：自动生成美观的 HTML 测试报告
- **灵活的配置**：支持多环境、多浏览器配置
- **详细的中文注释**：所有代码都有详细的中文注释

### 技术栈

- **Python**：3.8+
- **Playwright**：1.40+
- **unittest**：Python 内置测试框架

---

## 2. 项目结构

```
/Users/bytedance/Desktop/Playwright/
├── config.py                 # 配置文件模块
├── settings.py               # 全局设置模块
├── browser_engine.py         # 浏览器引擎封装类
├── base_page.py              # 页面基类
├── page_objects/             # 页面对象模型（POM模式）
│   ├── __init__.py
│   ├── login_page.py         # 登录页面
│   └── home_page.py          # 首页
├── tests/                    # 测试用例模块
│   ├── __init__.py
│   ├── test_login.py         # 登录测试用例
│   └── test_home_page.py     # 首页测试用例
├── utils/                    # 工具函数模块
│   ├── __init__.py
│   ├── logger.py             # 日志工具
│   ├── time_utils.py         # 时间工具
│   ├── file_utils.py         # 文件工具
│   ├── browser_utils.py      # 浏览器工具
│   └── decorators.py         # 装饰器
├── report.py                 # 测试报告生成模块
├── run.py                    # 主运行入口
└── requirements.txt          # 依赖文件
```

---

## 3. 核心模块详解

### 3.1 配置模块

**文件路径**：`config.py`

**功能说明**：定义框架的所有配置参数，支持通过类属性进行灵活配置。

**主要配置类**：

| 配置类 | 说明 |
|--------|------|
| `BrowserConfig` | 浏览器相关配置（类型、视口、超时等） |
| `EnvironmentConfig` | 测试环境配置（dev/test/prod） |
| `ReportConfig` | 测试报告配置（生成路径、标题等） |
| `LogConfig` | 日志配置（级别、输出方式等） |
| `TestConfig` | 测试执行配置（重试、并行等） |

**使用示例**：

```python
from config import browser_config, environment_config

# 获取浏览器类型
print(browser_config.BROWSER_TYPE)  # 'chromium'

# 获取当前环境的基础URL
print(environment_config.base_url)  # 'https://test.example.com'
```

---

### 3.2 浏览器引擎模块

**文件路径**：`browser_engine.py`

**功能说明**：封装 Playwright 浏览器操作，提供统一的浏览器管理接口。

**主要类**：`BrowserEngine`

**核心方法**：

| 方法 | 说明 |
|------|------|
| `start()` | 启动浏览器引擎 |
| `stop()` | 停止浏览器引擎 |
| `new_page()` | 创建新页面 |
| `close_page()` | 关闭页面 |
| `navigate(url)` | 导航到指定URL |
| `screenshot()` | 截取当前页面截图 |
| `execute_script()` | 执行 JavaScript 脚本 |
| `save_context_state()` | 保存上下文状态（保持登录） |

**使用示例**：

```python
from browser_engine import browser_engine

# 启动浏览器
browser_engine.start()

# 创建新页面
browser_engine.new_page()

# 导航到URL
browser_engine.navigate("https://www.example.com")

# 截图
browser_engine.screenshot("example")

# 停止浏览器
browser_engine.stop()
```

---

### 3.3 页面基类

**文件路径**：`base_page.py`

**功能说明**：定义所有页面类的基类，封装通用的页面操作方法。

**主要类**：`BasePage`

**核心方法**：

| 方法 | 说明 |
|------|------|
| `click(selector)` | 点击元素 |
| `fill(selector, value)` | 填写输入框 |
| `type(selector, text)` | 逐字符输入文本 |
| `clear(selector)` | 清空输入框 |
| `select_option(selector, value)` | 选择下拉框选项 |
| `check(selector)` | 勾选复选框 |
| `uncheck(selector)` | 取消勾选复选框 |
| `hover(selector)` | 鼠标悬停 |
| `get_text(selector)` | 获取元素文本 |
| `get_attribute(selector, attr)` | 获取元素属性 |
| `is_visible(selector)` | 检查元素是否可见 |
| `wait_for_element_visible(selector)` | 等待元素可见 |
| `wait_for_element_clickable(selector)` | 等待元素可点击 |
| `scroll_to_element(selector)` | 滚动到指定元素 |
| `switch_to_frame(selector)` | 切换到 iframe |

**使用示例**：

```python
from base_page import BasePage

# 创建页面实例
page = BasePage()

# 点击元素
page.click("#submit-btn")

# 填写输入框
page.fill("#username", "test_user")

# 获取文本
text = page.get_text("#title")

# 等待元素可见
page.wait_for_element_visible("#loading")
```

---

### 3.4 页面对象模型

**目录路径**：`page_objects/`

**功能说明**：采用 POM 模式封装页面元素和操作方法。

**已实现的页面对象**：

#### 3.4.1 登录页面 (`login_page.py`)

**类名**：`LoginPage`

**定位器**：

| 定位器 | 说明 |
|--------|------|
| `_LOCATOR_USERNAME_INPUT` | 用户名输入框 |
| `_LOCATOR_PASSWORD_INPUT` | 密码输入框 |
| `_LOCATOR_LOGIN_BUTTON` | 登录按钮 |
| `_LOCATOR_REMEMBER_ME_CHECKBOX` | 记住我复选框 |
| `_LOCATOR_ERROR_MESSAGE` | 错误提示消息 |

**方法**：

| 方法 | 说明 |
|------|------|
| `navigate()` | 导航到登录页面 |
| `enter_username(username)` | 输入用户名 |
| `enter_password(password)` | 输入密码 |
| `click_login_button()` | 点击登录按钮 |
| `login(username, password, remember_me)` | 完整登录流程 |
| `get_error_message()` | 获取错误提示 |

#### 3.4.2 首页 (`home_page.py`)

**类名**：`HomePage`

**定位器**：

| 定位器 | 说明 |
|--------|------|
| `_LOCATOR_PAGE_TITLE` | 页面标题 |
| `_LOCATOR_NAV_HOME` | 导航栏首页链接 |
| `_LOCATOR_NAV_PRODUCTS` | 导航栏产品链接 |
| `_LOCATOR_NAV_USER` | 用户信息区域 |
| `_LOCATOR_SEARCH_INPUT` | 搜索框 |
| `_LOCATOR_FEATURE_CARDS` | 功能卡片 |

**方法**：

| 方法 | 说明 |
|------|------|
| `navigate()` | 导航到首页 |
| `get_page_title()` | 获取页面标题 |
| `is_user_logged_in()` | 检查用户是否登录 |
| `search(keyword)` | 执行搜索 |
| `get_feature_card_count()` | 获取功能卡片数量 |
| `logout()` | 执行退出登录 |

**使用示例**：

```python
from page_objects.login_page import LoginPage
from page_objects.home_page import HomePage

# 创建登录页面对象
login_page = LoginPage()

# 执行登录
login_page.login("username", "password", remember_me=True)

# 创建首页对象
home_page = HomePage()

# 验证登录状态
assert home_page.is_user_logged_in()

# 获取用户信息
user_info = home_page.get_user_info()
```

---

### 3.5 测试用例模块

**目录路径**：`tests/`

**功能说明**：基于 unittest 框架编写测试用例。

**已实现的测试用例**：

#### 3.5.1 登录测试 (`test_login.py`)

**测试类**：`TestLogin`

**测试用例**：

| 测试方法 | 说明 |
|----------|------|
| `test_login_success` | 成功登录 |
| `test_login_with_wrong_password` | 使用错误密码登录 |
| `test_login_with_empty_username` | 使用空用户名登录 |
| `test_login_with_empty_password` | 使用空密码登录 |
| `test_login_with_remember_me` | 登录时勾选记住我 |
| `test_login_without_remember_me` | 登录时不勾选记住我 |
| `test_forgot_password_link` | 点击忘记密码链接 |
| `test_register_link` | 点击注册链接 |

#### 3.5.2 首页测试 (`test_home_page.py`)

**测试类**：`TestHomePage`

**测试用例**：

| 测试方法 | 说明 |
|----------|------|
| `test_page_title` | 验证页面标题 |
| `test_navigation_links` | 验证导航链接 |
| `test_click_nav_home` | 点击首页链接 |
| `test_click_nav_products` | 点击产品链接 |
| `test_search_functionality` | 搜索功能测试 |
| `test_feature_cards` | 验证功能卡片 |
| `test_carousel_displayed` | 验证轮播图显示 |
| `test_footer_displayed` | 验证页脚显示 |

---

### 3.6 测试报告模块

**文件路径**：`report.py`

**功能说明**：生成美观的 HTML 测试报告。

**主要类**：

| 类名 | 说明 |
|------|------|
| `TestResult` | 单个测试用例结果 |
| `TestSuiteResult` | 测试套件结果 |
| `HTMLReportGenerator` | HTML 报告生成器 |

**报告特点**：

- 响应式设计，支持移动端
- 包含测试摘要（通过率、耗时等）
- 支持截图嵌入报告
- 显示失败测试的错误信息

**使用示例**：

```python
from report import HTMLReportGenerator, TestSuiteResult, TestResult

# 创建报告生成器
generator = HTMLReportGenerator()

# 创建测试套件结果
suite_result = TestSuiteResult("测试套件")

# 添加测试结果
test_result = TestResult("test_case_1")
test_result.complete("passed")
suite_result.add_test_result(test_result)

# 生成报告
generator.add_test_suite(suite_result)
report_path = generator.save()
```

---

### 3.7 工具函数模块

**目录路径**：`utils/`

**功能说明**：提供各种实用工具函数。

#### 3.7.1 日志工具 (`logger.py`)

**功能**：配置和记录日志。

**使用示例**：

```python
from utils.logger import logger

logger.debug("调试信息")
logger.info("一般信息")
logger.warning("警告信息")
logger.error("错误信息")
logger.critical("严重错误")
```

#### 3.7.2 时间工具 (`time_utils.py`)

**功能**：时间相关操作。

**主要函数**：

| 函数 | 说明 |
|------|------|
| `get_current_time(format)` | 获取当前时间字符串 |
| `get_timestamp()` | 获取秒级时间戳 |
| `generate_unique_id(prefix)` | 生成唯一ID |
| `format_duration(seconds)` | 格式化持续时间 |

**使用示例**：

```python
from utils.time_utils import get_current_time, generate_unique_id

# 获取当前时间
now = get_current_time()  # '2024-01-01 12:00:00'

# 生成唯一ID
uid = generate_unique_id("test_")  # 'test_1704067200000'
```

#### 3.7.3 文件工具 (`file_utils.py`)

**功能**：文件读写操作。

**主要函数**：

| 函数 | 说明 |
|------|------|
| `read_json_file(path)` | 读取 JSON 文件 |
| `write_json_file(path, data)` | 写入 JSON 文件 |
| `read_yaml_file(path)` | 读取 YAML 文件 |
| `write_yaml_file(path, data)` | 写入 YAML 文件 |
| `read_csv_file(path)` | 读取 CSV 文件 |
| `write_csv_file(path, data)` | 写入 CSV 文件 |

**使用示例**：

```python
from utils.file_utils import read_json_file, write_json_file

# 读取 JSON 文件
data = read_json_file("data/config.json")

# 写入 JSON 文件
write_json_file("data/result.json", {"key": "value"})
```

#### 3.7.4 浏览器工具 (`browser_utils.py`)

**功能**：浏览器相关辅助操作。

**主要函数**：

| 函数 | 说明 |
|------|------|
| `take_screenshot(name)` | 截取当前页面截图 |
| `take_element_screenshot(selector, name)` | 截取指定元素截图 |
| `get_cookies()` | 获取当前页面 Cookies |
| `set_cookies(cookies)` | 设置 Cookies |
| `get_local_storage()` | 获取 LocalStorage |
| `set_local_storage(key, value)` | 设置 LocalStorage |
| `execute_click(selector)` | 使用 JS 执行点击 |
| `block_images()` | 阻止页面加载图片 |

**使用示例**：

```python
from utils.browser_utils import take_screenshot, get_cookies, block_images

# 截取截图
screenshot_path = take_screenshot("test_page")

# 获取 Cookies
cookies = get_cookies()

# 阻止加载图片（加快页面加载）
block_images()
```

#### 3.7.5 装饰器 (`decorators.py`)

**功能**：提供各种装饰器。

**主要装饰器**：

| 装饰器 | 说明 |
|--------|------|
| `@retry(max_retries=3)` | 重试装饰器 |
| `@timeout(seconds=60)` | 超时装饰器 |
| `@log_function_call()` | 日志装饰器 |
| `@measure_time` | 耗时统计装饰器 |
| `@singleton` | 单例装饰器 |
| `@memoize` | 记忆化装饰器 |

**使用示例**：

```python
from utils.decorators import retry, measure_time, log_function_call

@retry(max_retries=3, delay=1.0)
def unstable_function():
    """可能会失败的函数，自动重试3次"""
    pass

@measure_time
def slow_function():
    """耗时较长的函数，自动记录耗时"""
    pass

@log_function_call(log_level="info")
def important_function():
    """重要函数，记录调用日志"""
    pass
```

---

## 4. 运行方式

### 4.1 环境准备

```bash
# 安装依赖
python3 -m pip install -r requirements.txt

# 安装浏览器驱动（首次运行）
python3 -m playwright install chromium
```

### 4.2 运行测试

```bash
# 运行所有测试用例
python3 run.py

# 运行指定测试类
python3 run.py test_login

# 运行指定测试用例
python3 run.py test_login.TestLogin.test_login_success

# 运行多个测试用例
python3 run.py test_login test_home_page

# 生成指定路径的报告
python3 run.py -r ./reports/my_report.html

# 启用详细日志
python3 run.py -v

# 指定测试环境（dev/test/prod）
python3 run.py --env test

# 指定浏览器类型（chromium/firefox/webkit）
python3 run.py --browser chromium

# 无头模式运行（不显示浏览器窗口）
python3 run.py --headless

# 组合使用
python3 run.py -v --env test --browser chromium --headless -r ./reports/report.html
```

### 4.3 命令行参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `test_names` | 要运行的测试用例名称 | 所有测试 |
| `-r, --report` | 报告保存路径 | 自动生成 |
| `-v, --verbose` | 启用详细日志 | 关闭 |
| `--env` | 测试环境 | test |
| `--browser` | 浏览器类型 | chromium |
| `--headless` | 无头模式 | 关闭 |

---

## 5. 配置说明

所有配置都在 `config.py` 文件中定义。

### 5.1 浏览器配置 (`BrowserConfig`)

```python
# 浏览器类型: chromium, firefox, webkit
BROWSER_TYPE = "chromium"

# 是否无头模式
HEADLESS = False

# 视口大小
VIEWPORT_WIDTH = 1920
VIEWPORT_HEIGHT = 1080

# 是否最大化窗口
MAXIMIZE_WINDOW = True

# 默认超时时间（毫秒）
DEFAULT_TIMEOUT = 30000

# 页面加载超时时间（毫秒）
PAGE_LOAD_TIMEOUT = 60000

# 是否保存上下文状态（保持登录）
SAVE_CONTEXT = True
```

### 5.2 环境配置 (`EnvironmentConfig`)

```python
# 环境类型
ENV_TYPE = "test"

# 各环境基础URL
BASE_URLS = {
    "dev": "https://dev.example.com",
    "test": "https://test.example.com",
    "prod": "https://www.example.com"
}
```

### 5.3 报告配置 (`ReportConfig`)

```python
# 是否生成HTML报告
GENERATE_HTML_REPORT = True

# 报告保存目录
REPORT_DIR = "./reports"

# 报告标题
REPORT_TITLE = "Playwright自动化测试报告"

# 是否在报告中包含截图
INCLUDE_SCREENSHOT_IN_REPORT = True
```

### 5.4 日志配置 (`LogConfig`)

```python
# 日志级别: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL = "INFO"

# 是否输出到控制台
LOG_TO_CONSOLE = True

# 是否输出到文件
LOG_TO_FILE = True

# 日志文件最大大小（10MB）
LOG_FILE_MAX_SIZE = 10 * 1024 * 1024

# 保留日志文件数量
LOG_FILE_BACKUP_COUNT = 5
```

### 5.5 测试配置 (`TestConfig`)

```python
# 是否失败重试
ENABLE_RETRY_ON_FAILURE = True

# 重试次数
RETRY_COUNT = 2

# 是否并行执行
ENABLE_PARALLEL = False

# 并行工作进程数
PARALLEL_WORKERS = 4
```

---

## 6. 编写新测试用例

### 6.1 创建新的页面对象

在 `page_objects/` 目录创建新文件，例如 `product_page.py`：

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from base_page import BasePage
from config import environment_config


class ProductPage(BasePage):
    """产品页面类"""
    
    # 页面URL
    _PAGE_PATH = "/products"
    
    # 元素定位器
    _LOCATOR_PRODUCT_LIST = ".product-list .product-item"
    _LOCATOR_PRODUCT_NAME = ".product-name"
    _LOCATOR_PRODUCT_PRICE = ".product-price"
    _LOCATOR_ADD_TO_CART = ".add-to-cart-btn"
    
    @property
    def url(self):
        return f"{environment_config.base_url}{self._PAGE_PATH}"
    
    def navigate(self):
        """导航到产品页面"""
        self._page.goto(self.url)
        self.wait_for_page_load()
    
    def wait_for_page_load(self):
        """等待页面加载完成"""
        self.wait_for_element_visible(self._LOCATOR_PRODUCT_LIST)
    
    def get_product_count(self):
        """获取产品数量"""
        return self.get_element_count(self._LOCATOR_PRODUCT_LIST)
    
    def add_to_cart(self, product_index=0):
        """添加产品到购物车"""
        products = self.get_elements(self._LOCATOR_PRODUCT_LIST)
        if product_index < len(products):
            add_button = products[product_index].locator(self._LOCATOR_ADD_TO_CART)
            add_button.click()
```

### 6.2 创建新的测试用例

在 `tests/` 目录创建新文件，例如 `test_product_page.py`：

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import unittest

from browser_engine import browser_engine
from page_objects.product_page import ProductPage
from utils.logger import logger


class TestProductPage(unittest.TestCase):
    """产品页面测试类"""
    
    @classmethod
    def setUpClass(cls):
        """测试套件初始化"""
        logger.info("========== 开始执行产品页面测试 ==========")
        browser_engine.start()
        cls.product_page = ProductPage()
    
    @classmethod
    def tearDownClass(cls):
        """测试套件清理"""
        logger.info("========== 产品页面测试执行完成 ==========")
        browser_engine.stop()
    
    def setUp(self):
        """每个测试用例初始化"""
        logger.info(f"------ 开始执行: {self._testMethodName} ------")
        self.product_page.navigate()
    
    def tearDown(self):
        """每个测试用例清理"""
        browser_engine.screenshot(name=self._testMethodName)
        logger.info(f"------ 完成执行: {self._testMethodName} ------")
    
    def test_product_list_displayed(self):
        """测试产品列表是否显示"""
        logger.info("测试场景: 产品列表显示")
        count = self.product_page.get_product_count()
        self.assertGreater(count, 0, "产品列表应为空")
    
    def test_add_to_cart(self):
        """测试添加到购物车"""
        logger.info("测试场景: 添加产品到购物车")
        self.product_page.add_to_cart(0)
        # 添加验证逻辑...


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

---

## 7. 最佳实践

### 7.1 元素定位策略

1. **优先使用 CSS 选择器**：比 XPath 更简洁、更快
2. **使用语义化属性**：优先使用 `data-testid`、`name`、`id` 等属性
3. **避免绝对路径**：使用相对路径定位元素
4. **避免使用索引**：除非列表顺序固定，否则不要使用 `nth-child`

### 7.2 等待策略

1. **使用 Playwright 的自动等待**：Playwright 会自动等待元素可见和可交互
2. **避免使用 `time.sleep()`**：除非必要，否则使用显式等待
3. **设置合理的超时时间**：根据页面加载情况调整超时时间

### 7.3 页面对象设计

1. **每个页面一个类**：保持代码组织结构清晰
2. **定位器私有**：使用 `_LOCATOR_` 前缀标识私有定位器
3. **方法封装业务逻辑**：将多个操作封装成一个业务方法
4. **避免测试逻辑**：页面对象只包含操作方法，不包含断言

### 7.4 测试用例设计

1. **一个测试用例一个场景**：确保测试用例职责单一
2. **使用 `setUp`/`tearDown`**：在 `setUp` 中准备环境，`tearDown` 中清理
3. **使用描述性名称**：测试方法名应描述测试场景
4. **添加日志**：在关键步骤添加日志，便于调试

### 7.5 性能优化

1. **无头模式运行**：在 CI/CD 环境中使用无头模式
2. **阻止不必要的资源加载**：使用 `block_images()` 等方法
3. **复用浏览器上下文**：使用 `SAVE_CONTEXT` 保存登录状态
4. **并行执行测试**：使用 `ENABLE_PARALLEL` 启用并行执行

---

## 附录

### A. 常用 XPath 表达式

| 表达式 | 说明 |
|--------|------|
| `//input[@name='username']` | 按 name 属性定位 |
| `//button[text()='登录']` | 按文本内容定位 |
| `//div[@class='container']//a` | 嵌套定位 |
| `//*[contains(@class, 'btn')]` | 包含属性值 |
| `//input[@type='text' and @required]` | 多条件组合 |

### B. 常用 CSS 选择器

| 选择器 | 说明 |
|--------|------|
| `input[name="username"]` | 按属性定位 |
| `button[type="submit"]` | 按属性定位 |
| `.class-name` | 按类名定位 |
| `#element-id` | 按 ID 定位 |
| `div > p` | 子元素定位 |
| `div + p` | 相邻兄弟元素 |
| `div ~ p` | 后续兄弟元素 |

### C. 快捷键操作

| 快捷键 | 说明 |
|--------|------|
| `Enter` | 回车键 |
| `Tab` | Tab 键 |
| `Escape` | 退出键 |
| `Backspace` | 删除键 |
| `Control+C` | 复制 |
| `Control+V` | 粘贴 |
| `ArrowUp/Down/Left/Right` | 方向键 |

---

**版本**：1.0.0  
**作者**：Playwright Framework  
**最后更新**：2026-07-09
