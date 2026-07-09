#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试用例包初始化模块
功能描述: 定义测试用例的导入接口，方便其他模块使用
作者: Playwright Framework
版本: 1.0.0
"""

__all__ = [
    "test_login",
    "test_home_page",
]

def __getattr__(name):
    if name == "test_login":
        from .test_login import test_login
        return test_login
    elif name == "test_home_page":
        from .test_home_page import test_home_page
        return test_home_page
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
