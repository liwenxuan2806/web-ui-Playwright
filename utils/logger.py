#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日志工具模块
功能描述: 封装日志配置和日志记录功能
作者: Playwright Framework
版本: 1.0.0
"""

import os
import logging
from logging.handlers import RotatingFileHandler

from config import log_config
from settings import DIRS


def setup_logger() -> logging.Logger:
    """
    设置日志记录器
    描述: 配置日志级别、格式、输出方式等
    返回: 配置好的日志记录器对象
    """
    # 创建日志目录
    os.makedirs(DIRS["logs"], exist_ok=True)
    
    # 创建日志记录器
    logger = logging.getLogger("playwright_framework")
    logger.setLevel(log_config.LOG_LEVEL)
    
    # 避免重复添加处理器
    if logger.handlers:
        return logger
    
    # 日志格式
    log_format = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    
    # 控制台处理器
    if log_config.LOG_TO_CONSOLE:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(log_config.LOG_LEVEL)
        console_handler.setFormatter(log_format)
        logger.addHandler(console_handler)
    
    # 文件处理器（带轮转）
    if log_config.LOG_TO_FILE:
        log_file_path = os.path.join(
            DIRS["logs"],
            f"{log_config.LOG_FILE_PREFIX}.log"
        )
        
        file_handler = RotatingFileHandler(
            log_file_path,
            maxBytes=log_config.LOG_FILE_MAX_SIZE,
            backupCount=log_config.LOG_FILE_BACKUP_COUNT,
            encoding="utf-8"
        )
        file_handler.setLevel(log_config.LOG_LEVEL)
        file_handler.setFormatter(log_format)
        logger.addHandler(file_handler)
    
    return logger


# 创建全局日志记录器实例
logger = setup_logger()
