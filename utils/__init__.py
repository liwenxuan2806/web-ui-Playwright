#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工具函数包初始化模块
功能描述: 定义工具函数的导入接口，方便其他模块使用
作者: Playwright Framework
版本: 1.0.0
"""

__all__ = [
    "logger",
    "get_current_time",
    "get_timestamp",
    "generate_unique_id",
    "read_json_file",
    "write_json_file",
    "read_yaml_file",
    "write_yaml_file",
    "take_screenshot",
    "retry",
]

def __getattr__(name):
    if name == "logger":
        from .logger import logger
        return logger
    elif name == "get_current_time":
        from .time_utils import get_current_time
        return get_current_time
    elif name == "get_timestamp":
        from .time_utils import get_timestamp
        return get_timestamp
    elif name == "generate_unique_id":
        from .time_utils import generate_unique_id
        return generate_unique_id
    elif name == "read_json_file":
        from .file_utils import read_json_file
        return read_json_file
    elif name == "write_json_file":
        from .file_utils import write_json_file
        return write_json_file
    elif name == "read_yaml_file":
        from .file_utils import read_yaml_file
        return read_yaml_file
    elif name == "write_yaml_file":
        from .file_utils import write_yaml_file
        return write_yaml_file
    elif name == "take_screenshot":
        from .browser_utils import take_screenshot
        return take_screenshot
    elif name == "retry":
        from .decorators import retry
        return retry
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
