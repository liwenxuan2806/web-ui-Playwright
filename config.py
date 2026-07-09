#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置文件模块
功能描述: 定义自动化框架的所有配置参数，包括浏览器设置、超时设置、环境配置等
作者: Playwright Framework
版本: 1.0.0
"""

import os
from typing import Optional


class BrowserConfig:
    """
    浏览器配置类
    描述: 定义浏览器相关的所有配置参数
    """
    
    # 浏览器类型: chromium, firefox, webkit
    BROWSER_TYPE: str = "chromium"
    
    # 是否以无头模式运行（不显示浏览器窗口）
    HEADLESS: bool = False
    
    # 是否启用页面截图
    ENABLE_SCREENSHOT: bool = True
    
    # 是否启用视频录制
    ENABLE_VIDEO: bool = False
    
    # 浏览器窗口宽度
    VIEWPORT_WIDTH: int = 1920
    
    # 浏览器窗口高度
    VIEWPORT_HEIGHT: int = 1080
    
    # 是否最大化窗口（优先级高于viewport设置）
    MAXIMIZE_WINDOW: bool = True
    
    # 是否启用网络拦截
    ENABLE_NETWORK_INTERCEPT: bool = False
    
    # 是否保存浏览器上下文（用于保持登录状态）
    SAVE_CONTEXT: bool = True
    
    # 上下文保存路径
    CONTEXT_PATH: str = os.path.join(os.path.dirname(__file__), "context")
    
    # 默认超时时间（单位：毫秒）
    DEFAULT_TIMEOUT: int = 30000
    
    # 页面加载超时时间（单位：毫秒）
    PAGE_LOAD_TIMEOUT: int = 60000
    
    # 元素定位超时时间（单位：毫秒）
    LOCATOR_TIMEOUT: int = 10000


class EnvironmentConfig:
    """
    环境配置类
    描述: 定义测试环境相关的配置参数
    """
    
    # 环境类型: dev(开发), test(测试), prod(生产)
    ENV_TYPE: str = "test"
    
    # 各环境的基础URL配置
    BASE_URLS: dict = {
        "dev": "https://dev.example.com",
        "test": "https://test.example.com",
        "prod": "https://www.example.com"
    }
    
    # 当前环境的基础URL
    @property
    def base_url(self) -> str:
        return self.BASE_URLS.get(self.ENV_TYPE, self.BASE_URLS["test"])


class ReportConfig:
    """
    报告配置类
    描述: 定义测试报告相关的配置参数
    """
    
    # 是否生成HTML报告
    GENERATE_HTML_REPORT: bool = True
    
    # 报告保存目录
    REPORT_DIR: str = os.path.join(os.path.dirname(__file__), "reports")
    
    # 报告文件名前缀
    REPORT_FILE_PREFIX: str = "test_report"
    
    # 是否在报告中包含截图
    INCLUDE_SCREENSHOT_IN_REPORT: bool = True
    
    # 是否在报告中包含视频
    INCLUDE_VIDEO_IN_REPORT: bool = False
    
    # 报告标题
    REPORT_TITLE: str = "Playwright自动化测试报告"
    
    # 报告描述
    REPORT_DESCRIPTION: str = "基于Python Playwright框架的自动化测试报告"


class LogConfig:
    """
    日志配置类
    描述: 定义日志相关的配置参数
    """
    
    # 日志级别: DEBUG, INFO, WARNING, ERROR, CRITICAL
    LOG_LEVEL: str = "INFO"
    
    # 是否将日志输出到控制台
    LOG_TO_CONSOLE: bool = True
    
    # 是否将日志输出到文件
    LOG_TO_FILE: bool = True
    
    # 日志文件保存目录
    LOG_DIR: str = os.path.join(os.path.dirname(__file__), "logs")
    
    # 日志文件名前缀
    LOG_FILE_PREFIX: str = "automation"
    
    # 日志文件最大大小（单位：字节，10MB）
    LOG_FILE_MAX_SIZE: int = 10 * 1024 * 1024
    
    # 保留的日志文件数量
    LOG_FILE_BACKUP_COUNT: int = 5


class TestConfig:
    """
    测试配置类
    描述: 定义测试执行相关的配置参数
    """
    
    # 是否在测试失败时重试
    ENABLE_RETRY_ON_FAILURE: bool = True
    
    # 失败后重试次数
    RETRY_COUNT: int = 2
    
    # 是否并行执行测试
    ENABLE_PARALLEL: bool = False
    
    # 并行执行的进程数
    PARALLEL_WORKERS: int = 4
    
    # 是否跳过已通过的测试
    SKIP_PASSED_TESTS: bool = False
    
    # 默认等待元素可见的时间（单位：秒）
    WAIT_FOR_VISIBLE_TIMEOUT: int = 10
    
    # 默认等待元素可点击的时间（单位：秒）
    WAIT_FOR_CLICKABLE_TIMEOUT: int = 10
    
    # 默认等待页面加载完成的时间（单位：秒）
    WAIT_FOR_LOAD_STATE_TIMEOUT: int = 30


# 创建配置实例，供其他模块使用
browser_config = BrowserConfig()
environment_config = EnvironmentConfig()
report_config = ReportConfig()
log_config = LogConfig()
test_config = TestConfig()
