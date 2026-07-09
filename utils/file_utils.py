#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件工具模块
功能描述: 提供文件读写相关的工具函数
作者: Playwright Framework
版本: 1.0.0
"""

import os
import json
from typing import Any, Optional

try:
    import yaml
except ImportError:
    yaml = None


def read_file(file_path: str, encoding: str = "utf-8") -> str:
    """
    读取文本文件内容
    参数:
        file_path: 文件路径
        encoding: 文件编码，默认为 "utf-8"
    返回: 文件内容字符串
    """
    with open(file_path, "r", encoding=encoding) as f:
        return f.read()


def write_file(file_path: str, content: str, encoding: str = "utf-8") -> None:
    """
    写入文本文件内容
    参数:
        file_path: 文件路径
        content: 要写入的内容
        encoding: 文件编码，默认为 "utf-8"
    """
    # 确保目录存在
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    with open(file_path, "w", encoding=encoding) as f:
        f.write(content)


def read_json_file(file_path: str, encoding: str = "utf-8") -> Any:
    """
    读取JSON文件内容
    参数:
        file_path: JSON文件路径
        encoding: 文件编码，默认为 "utf-8"
    返回: JSON数据（字典或列表）
    """
    with open(file_path, "r", encoding=encoding) as f:
        return json.load(f)


def write_json_file(file_path: str, data: Any, encoding: str = "utf-8", indent: int = 4) -> None:
    """
    写入JSON文件内容
    参数:
        file_path: JSON文件路径
        data: 要写入的数据（字典或列表）
        encoding: 文件编码，默认为 "utf-8"
        indent: JSON缩进空格数，默认为4
    """
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    with open(file_path, "w", encoding=encoding) as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_yaml_file(file_path: str, encoding: str = "utf-8") -> Any:
    """
    读取YAML文件内容
    参数:
        file_path: YAML文件路径
        encoding: 文件编码，默认为 "utf-8"
    返回: YAML数据（字典或列表）
    """
    if yaml is None:
        raise ImportError("需要安装 PyYAML 库，请执行: pip install pyyaml")
    
    with open(file_path, "r", encoding=encoding) as f:
        return yaml.safe_load(f)


def write_yaml_file(file_path: str, data: Any, encoding: str = "utf-8") -> None:
    """
    写入YAML文件内容
    参数:
        file_path: YAML文件路径
        data: 要写入的数据（字典或列表）
        encoding: 文件编码，默认为 "utf-8"
    """
    if yaml is None:
        raise ImportError("需要安装 PyYAML 库，请执行: pip install pyyaml")
    
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    with open(file_path, "w", encoding=encoding) as f:
        yaml.safe_dump(data, f, allow_unicode=True, default_flow_style=False)


def read_csv_file(file_path: str, delimiter: str = ",", encoding: str = "utf-8") -> list:
    """
    读取CSV文件内容
    参数:
        file_path: CSV文件路径
        delimiter: 分隔符，默认为逗号 ","
        encoding: 文件编码，默认为 "utf-8"
    返回: CSV数据列表，每行一个子列表
    """
    import csv
    
    with open(file_path, "r", encoding=encoding) as f:
        reader = csv.reader(f, delimiter=delimiter)
        return list(reader)


def write_csv_file(file_path: str, data: list, delimiter: str = ",", encoding: str = "utf-8") -> None:
    """
    写入CSV文件内容
    参数:
        file_path: CSV文件路径
        data: 要写入的数据（列表的列表）
        delimiter: 分隔符，默认为逗号 ","
        encoding: 文件编码，默认为 "utf-8"
    """
    import csv
    
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    with open(file_path, "w", encoding=encoding, newline="") as f:
        writer = csv.writer(f, delimiter=delimiter)
        writer.writerows(data)


def file_exists(file_path: str) -> bool:
    """
    检查文件是否存在
    参数:
        file_path: 文件路径
    返回: 如果文件存在返回True，否则返回False
    """
    return os.path.exists(file_path)


def directory_exists(dir_path: str) -> bool:
    """
    检查目录是否存在
    参数:
        dir_path: 目录路径
    返回: 如果目录存在返回True，否则返回False
    """
    return os.path.isdir(dir_path)


def create_directory(dir_path: str) -> None:
    """
    创建目录（如果不存在）
    参数:
        dir_path: 目录路径
    """
    os.makedirs(dir_path, exist_ok=True)


def delete_file(file_path: str) -> None:
    """
    删除文件
    参数:
        file_path: 文件路径
    """
    if os.path.exists(file_path):
        os.remove(file_path)


def delete_directory(dir_path: str) -> None:
    """
    删除目录（递归删除所有内容）
    参数:
        dir_path: 目录路径
    """
    import shutil
    
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)


def get_file_size(file_path: str) -> int:
    """
    获取文件大小（字节）
    参数:
        file_path: 文件路径
    返回: 文件大小（字节）
    """
    return os.path.getsize(file_path)


def get_file_size_formatted(file_path: str) -> str:
    """
    获取文件大小（格式化显示）
    参数:
        file_path: 文件路径
    返回: 格式化的文件大小字符串，如 "10.5 KB"
    """
    size = get_file_size(file_path)
    
    if size < 1024:
        return f"{size} B"
    elif size < 1024 * 1024:
        return f"{size / 1024:.2f} KB"
    elif size < 1024 * 1024 * 1024:
        return f"{size / (1024 * 1024):.2f} MB"
    else:
        return f"{size / (1024 * 1024 * 1024):.2f} GB"


def get_file_modified_time(file_path: str) -> str:
    """
    获取文件修改时间
    参数:
        file_path: 文件路径
    返回: 格式化的修改时间字符串
    """
    import time
    
    modified_time = os.path.getmtime(file_path)
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(modified_time))


def list_files(dir_path: str, pattern: Optional[str] = None) -> list:
    """
    列出目录中的文件
    参数:
        dir_path: 目录路径
        pattern: 文件名称匹配模式（可选）
    返回: 文件路径列表
    """
    files = []
    
    for entry in os.listdir(dir_path):
        entry_path = os.path.join(dir_path, entry)
        
        if os.path.isfile(entry_path):
            if pattern is None or pattern in entry:
                files.append(entry_path)
    
    return sorted(files)


def list_directories(dir_path: str) -> list:
    """
    列出目录中的子目录
    参数:
        dir_path: 目录路径
    返回: 子目录路径列表
    """
    dirs = []
    
    for entry in os.listdir(dir_path):
        entry_path = os.path.join(dir_path, entry)
        
        if os.path.isdir(entry_path):
            dirs.append(entry_path)
    
    return sorted(dirs)
