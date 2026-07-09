#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
时间工具模块
功能描述: 提供时间相关的工具函数
作者: Playwright Framework
版本: 1.0.0
"""

import time
import datetime
from typing import Optional


def get_current_time(format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    获取当前时间字符串
    参数:
        format: 时间格式，默认为 "%Y-%m-%d %H:%M:%S"
    返回: 格式化的当前时间字符串
    """
    return datetime.datetime.now().strftime(format)


def get_timestamp() -> int:
    """
    获取当前时间戳（秒级）
    返回: 当前时间戳（整数）
    """
    return int(time.time())


def get_timestamp_ms() -> int:
    """
    获取当前时间戳（毫秒级）
    返回: 当前时间戳（整数，毫秒）
    """
    return int(time.time() * 1000)


def generate_unique_id(prefix: str = "") -> str:
    """
    生成唯一ID
    参数:
        prefix: ID前缀
    返回: 唯一ID字符串
    """
    timestamp = get_timestamp_ms()
    unique_id = f"{prefix}{timestamp}"
    return unique_id


def wait(seconds: float) -> None:
    """
    等待指定时间（秒）
    参数:
        seconds: 等待时间（秒）
    """
    time.sleep(seconds)


def wait_ms(milliseconds: int) -> None:
    """
    等待指定时间（毫秒）
    参数:
        milliseconds: 等待时间（毫秒）
    """
    time.sleep(milliseconds / 1000.0)


def format_duration(seconds: float) -> str:
    """
    格式化持续时间
    参数:
        seconds: 持续时间（秒）
    返回: 格式化的持续时间字符串，如 "01:23:45" 或 "45.67秒"
    """
    if seconds < 60:
        return f"{seconds:.2f}秒"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        remaining_seconds = seconds % 60
        return f"{minutes:02d}:{remaining_seconds:05.2f}"
    else:
        hours = int(seconds // 3600)
        remaining_seconds = seconds % 3600
        minutes = int(remaining_seconds // 60)
        remaining_seconds = remaining_seconds % 60
        return f"{hours:02d}:{minutes:02d}:{remaining_seconds:05.2f}"


def is_timeout(start_time: float, timeout_seconds: float) -> bool:
    """
    检查是否超时
    参数:
        start_time: 开始时间（通过 time.time() 获取）
        timeout_seconds: 超时时间（秒）
    返回: 如果超时返回True，否则返回False
    """
    return (time.time() - start_time) >= timeout_seconds


def get_date_diff(start_date: str, end_date: str, date_format: str = "%Y-%m-%d") -> int:
    """
    计算两个日期之间的天数差
    参数:
        start_date: 开始日期字符串
        end_date: 结束日期字符串
        date_format: 日期格式，默认为 "%Y-%m-%d"
    返回: 天数差（整数）
    """
    start = datetime.datetime.strptime(start_date, date_format)
    end = datetime.datetime.strptime(end_date, date_format)
    return (end - start).days


def get_next_day(date_str: str, date_format: str = "%Y-%m-%d") -> str:
    """
    获取下一天的日期
    参数:
        date_str: 当前日期字符串
        date_format: 日期格式，默认为 "%Y-%m-%d"
    返回: 下一天的日期字符串
    """
    current_date = datetime.datetime.strptime(date_str, date_format)
    next_date = current_date + datetime.timedelta(days=1)
    return next_date.strftime(date_format)


def get_prev_day(date_str: str, date_format: str = "%Y-%m-%d") -> str:
    """
    获取前一天的日期
    参数:
        date_str: 当前日期字符串
        date_format: 日期格式，默认为 "%Y-%m-%d"
    返回: 前一天的日期字符串
    """
    current_date = datetime.datetime.strptime(date_str, date_format)
    prev_date = current_date - datetime.timedelta(days=1)
    return prev_date.strftime(date_format)


def get_current_date(date_format: str = "%Y-%m-%d") -> str:
    """
    获取当前日期字符串
    参数:
        date_format: 日期格式，默认为 "%Y-%m-%d"
    返回: 当前日期字符串
    """
    return datetime.datetime.now().strftime(date_format)


def get_current_month(date_format: str = "%Y-%m") -> str:
    """
    获取当前月份字符串
    参数:
        date_format: 月份格式，默认为 "%Y-%m"
    返回: 当前月份字符串
    """
    return datetime.datetime.now().strftime(date_format)


def get_first_day_of_month(date_str: str = None, date_format: str = "%Y-%m-%d") -> str:
    """
    获取指定日期所在月份的第一天
    参数:
        date_str: 日期字符串，如果为None则使用当前日期
        date_format: 日期格式，默认为 "%Y-%m-%d"
    返回: 当月第一天的日期字符串
    """
    if date_str is None:
        date = datetime.datetime.now()
    else:
        date = datetime.datetime.strptime(date_str, date_format)
    
    first_day = date.replace(day=1)
    return first_day.strftime(date_format)


def get_last_day_of_month(date_str: str = None, date_format: str = "%Y-%m-%d") -> str:
    """
    获取指定日期所在月份的最后一天
    参数:
        date_str: 日期字符串，如果为None则使用当前日期
        date_format: 日期格式，默认为 "%Y-%m-%d"
    返回: 当月最后一天的日期字符串
    """
    if date_str is None:
        date = datetime.datetime.now()
    else:
        date = datetime.datetime.strptime(date_str, date_format)
    
    # 获取下个月的第一天，然后减一天
    if date.month == 12:
        next_month_first_day = date.replace(year=date.year + 1, month=1, day=1)
    else:
        next_month_first_day = date.replace(month=date.month + 1, day=1)
    
    last_day = next_month_first_day - datetime.timedelta(days=1)
    return last_day.strftime(date_format)
