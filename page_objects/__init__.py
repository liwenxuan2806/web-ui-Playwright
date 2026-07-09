#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
页面对象包初始化模块
功能描述: 定义页面对象的导入接口，方便其他模块使用
作者: Playwright Framework
版本: 1.0.0
"""

# 导出页面对象类
__all__ = [
    "LoginPage",
    "HomePage",
]

# 延迟导入，避免循环依赖
def __getattr__(name):
    if name == "LoginPage":
        from .login_page import LoginPage
        return LoginPage
    elif name == "HomePage":
        from .home_page import HomePage
        return HomePage
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
