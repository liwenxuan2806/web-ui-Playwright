#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全局设置模块
功能描述: 定义项目的全局常量、路径配置和初始化设置
作者: Playwright Framework
版本: 1.0.0
"""

import os
import sys


# ==================== 项目路径配置 ====================

# 获取项目根目录（当前文件所在目录的父目录）
PROJECT_ROOT: str = os.path.dirname(os.path.abspath(__file__))

# 将项目根目录添加到Python路径，确保模块可以被正确导入
sys.path.insert(0, PROJECT_ROOT)

# 目录结构定义
DIRS: dict = {
    # 页面对象目录
    "page_objects": os.path.join(PROJECT_ROOT, "page_objects"),
    # 测试用例目录
    "tests": os.path.join(PROJECT_ROOT, "tests"),
    # 配置文件目录
    "config": PROJECT_ROOT,
    # 工具函数目录
    "utils": os.path.join(PROJECT_ROOT, "utils"),
    # 日志目录
    "logs": os.path.join(PROJECT_ROOT, "logs"),
    # 报告目录
    "reports": os.path.join(PROJECT_ROOT, "reports"),
    # 截图目录
    "screenshots": os.path.join(PROJECT_ROOT, "screenshots"),
    # 视频目录
    "videos": os.path.join(PROJECT_ROOT, "videos"),
    # 浏览器上下文目录
    "context": os.path.join(PROJECT_ROOT, "context"),
    # 数据目录（存放测试数据）
    "data": os.path.join(PROJECT_ROOT, "data"),
    # 驱动目录（存放浏览器驱动）
    "drivers": os.path.join(PROJECT_ROOT, "drivers"),
}


# ==================== 全局常量 ====================

# 框架版本
FRAMEWORK_VERSION: str = "1.0.0"

# 支持的浏览器列表
SUPPORTED_BROWSERS: list = ["chromium", "firefox", "webkit"]

# 页面加载状态
PAGE_LOAD_STATES: list = ["load", "domcontentloaded", "networkidle"]

# 元素操作类型
ELEMENT_ACTIONS: dict = {
    "click": "点击",
    "fill": "填写",
    "clear": "清空",
    "select": "选择",
    "hover": "悬停",
    "focus": "聚焦",
    "blur": "失焦",
    "press": "按键",
    "type": "输入文本",
    "check": "勾选",
    "uncheck": "取消勾选",
}

# HTTP状态码
HTTP_STATUS_CODES: dict = {
    200: "OK",
    301: "Moved Permanently",
    302: "Found",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    500: "Internal Server Error",
}


# ==================== 初始化设置 ====================

def init_directories() -> None:
    """
    初始化项目目录结构
    描述: 创建所有必要的目录，如果目录已存在则跳过
    """
    for dir_path in DIRS.values():
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
            print(f"创建目录: {dir_path}")


# 自动初始化目录结构
init_directories()
