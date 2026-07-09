#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
装饰器模块
功能描述: 提供各种常用的装饰器函数
作者: Playwright Framework
版本: 1.0.0
"""

import time
import functools
from typing import Callable, Any, Optional

from utils.logger import logger


def retry(max_retries: int = 3, delay: float = 1.0, backoff: float = 2.0, exceptions: tuple = (Exception,)):
    """
    重试装饰器
    描述: 当函数抛出指定异常时，自动重试指定次数
    参数:
        max_retries: 最大重试次数，默认为3
        delay: 初始延迟时间（秒），默认为1.0
        backoff: 延迟增长倍数，默认为2.0
        exceptions: 需要重试的异常类型元组，默认为所有Exception
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            retry_count = 0
            current_delay = delay
            
            while retry_count <= max_retries:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    retry_count += 1
                    
                    if retry_count > max_retries:
                        logger.error(f"函数[{func.__name__}]重试{max_retries}次后仍失败: {str(e)}")
                        raise
                    
                    logger.warning(f"函数[{func.__name__}]第{retry_count}次执行失败，{current_delay}秒后重试: {str(e)}")
                    time.sleep(current_delay)
                    current_delay *= backoff
        
        return wrapper
    
    return decorator


def timeout(seconds: float = 60.0):
    """
    超时装饰器
    描述: 设置函数执行的最大时间，超时则抛出TimeoutError
    参数:
        seconds: 最大执行时间（秒），默认为60.0
    """
    import signal
    
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            def timeout_handler(signum, frame):
                raise TimeoutError(f"函数[{func.__name__}]执行超时，超过{seconds}秒")
            
            # 设置信号处理
            signal.signal(signal.SIGALRM, timeout_handler)
            signal.alarm(int(seconds))
            
            try:
                return func(*args, **kwargs)
            finally:
                signal.alarm(0)
        
        return wrapper
    
    return decorator


def log_function_call(log_level: str = "info"):
    """
    日志装饰器
    描述: 在函数调用前后记录日志
    参数:
        log_level: 日志级别，可选值: debug, info, warning, error
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            log_func = getattr(logger, log_level, logger.info)
            
            # 记录函数开始调用
            log_func(f"开始执行函数[{func.__name__}]")
            
            # 记录参数
            if args:
                log_func(f"位置参数: {args}")
            if kwargs:
                log_func(f"关键字参数: {kwargs}")
            
            try:
                # 执行函数
                result = func(*args, **kwargs)
                
                # 记录执行成功
                log_func(f"函数[{func.__name__}]执行成功")
                
                # 记录返回值（如果有）
                if result is not None:
                    result_str = str(result)
                    if len(result_str) > 100:
                        result_str = result_str[:100] + "..."
                    log_func(f"返回值: {result_str}")
                
                return result
            
            except Exception as e:
                # 记录执行失败
                logger.error(f"函数[{func.__name__}]执行失败: {str(e)}", exc_info=True)
                raise
        
        return wrapper
    
    return decorator


def measure_time(func: Callable) -> Callable:
    """
    耗时统计装饰器
    描述: 统计函数执行的耗时并记录日志
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start_time = time.time()
        
        try:
            result = func(*args, **kwargs)
            return result
        finally:
            end_time = time.time()
            duration = end_time - start_time
            logger.info(f"函数[{func.__name__}]执行耗时: {duration:.2f}秒")
    
    return wrapper


def singleton(cls):
    """
    单例装饰器
    描述: 确保类只有一个实例
    """
    instances = {}
    
    @functools.wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    
    return get_instance


def memoize(func: Callable) -> Callable:
    """
    记忆化装饰器
    描述: 缓存函数的返回值，避免重复计算
    """
    cache = {}
    
    @functools.wraps(func)
    def wrapper(*args):
        # 只处理位置参数，不处理关键字参数
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    
    return wrapper


def suppress_exceptions(default_value: Any = None, log_errors: bool = True):
    """
    异常抑制装饰器
    描述: 捕获函数执行过程中的异常，返回默认值
    参数:
        default_value: 异常发生时返回的默认值
        log_errors: 是否记录错误日志，默认为True
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if log_errors:
                    logger.error(f"函数[{func.__name__}]执行异常，返回默认值: {str(e)}")
                return default_value
        
        return wrapper
    
    return decorator


def validate_parameters(**validators):
    """
    参数验证装饰器
    描述: 在函数执行前验证参数是否符合指定条件
    参数:
        validators: 验证规则字典，键为参数名，值为验证函数
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 获取函数签名
            import inspect
            sig = inspect.signature(func)
            bound_args = sig.bind(*args, **kwargs)
            bound_args.apply_defaults()
            
            # 验证每个参数
            for param_name, validator in validators.items():
                if param_name in bound_args.arguments:
                    value = bound_args.arguments[param_name]
                    if not validator(value):
                        raise ValueError(f"参数[{param_name}]验证失败，值: {value}")
            
            return func(*args, **kwargs)
        
        return wrapper
    
    return decorator
