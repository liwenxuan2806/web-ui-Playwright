#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
浏览器工具模块
功能描述: 提供浏览器相关的辅助工具函数
作者: Playwright Framework
版本: 1.0.0
"""

import os
from typing import Optional

from browser_engine import browser_engine
from settings import DIRS
from utils.time_utils import get_current_time, generate_unique_id


def take_screenshot(name: Optional[str] = None, full_page: bool = True) -> str:
    """
    截取当前页面截图
    参数:
        name: 截图文件名（不含扩展名），如果为None则自动生成
        full_page: 是否截取完整页面
    返回: 截图文件的完整路径
    """
    return browser_engine.screenshot(name=name, full_page=full_page)


def take_element_screenshot(selector: str, name: Optional[str] = None) -> str:
    """
    截取指定元素的截图
    参数:
        selector: 元素的CSS选择器或XPath表达式
        name: 截图文件名（不含扩展名），如果为None则自动生成
    返回: 截图文件的完整路径
    """
    try:
        # 生成截图文件名
        screenshot_name = name or f"element_{generate_unique_id()}"
        screenshot_path = os.path.join(DIRS["screenshots"], f"{screenshot_name}.png")
        
        # 确保目录存在
        os.makedirs(DIRS["screenshots"], exist_ok=True)
        
        # 获取元素定位器并截图
        locator = browser_engine.page.locator(selector)
        locator.screenshot(path=screenshot_path)
        
        return screenshot_path
        
    except Exception as e:
        from utils.logger import logger
        logger.error(f"截取元素[{selector}]截图失败: {str(e)}", exc_info=True)
        raise


def get_cookies() -> list:
    """
    获取当前页面的所有Cookies
    返回: Cookie字典列表
    """
    return browser_engine.context.cookies()


def set_cookies(cookies: list) -> None:
    """
    设置Cookies
    参数:
        cookies: Cookie字典列表
    """
    browser_engine.context.add_cookies(cookies)


def clear_cookies() -> None:
    """
    清除所有Cookies
    """
    browser_engine.context.clear_cookies()


def get_local_storage() -> dict:
    """
    获取当前页面的LocalStorage
    返回: LocalStorage字典
    """
    return browser_engine.page.evaluate("() => window.localStorage")


def set_local_storage(key: str, value: str) -> None:
    """
    设置LocalStorage项
    参数:
        key: 键名
        value: 键值
    """
    browser_engine.page.evaluate(f'(key, value) => window.localStorage.setItem(key, value)', key, value)


def clear_local_storage() -> None:
    """
    清除LocalStorage
    """
    browser_engine.page.evaluate("() => window.localStorage.clear()")


def execute_click(selector: str) -> None:
    """
    使用JavaScript执行点击操作
    参数:
        selector: 元素的CSS选择器
    """
    browser_engine.page.evaluate(f'(selector) => document.querySelector(selector).click()', selector)


def execute_scroll_to(selector: str) -> None:
    """
    使用JavaScript滚动到指定元素
    参数:
        selector: 元素的CSS选择器
    """
    browser_engine.page.evaluate(f'(selector) => document.querySelector(selector).scrollIntoView()', selector)


def get_page_source() -> str:
    """
    获取当前页面的HTML源代码
    返回: HTML源代码字符串
    """
    return browser_engine.page.content()


def save_page_source(file_path: Optional[str] = None) -> str:
    """
    保存当前页面的HTML源代码到文件
    参数:
        file_path: 保存路径，如果为None则自动生成
    返回: 保存的文件路径
    """
    try:
        if file_path is None:
            file_path = os.path.join(
                DIRS["data"],
                f"page_source_{get_current_time('%Y%m%d_%H%M%S')}.html"
            )
        
        # 确保目录存在
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        # 获取页面源码并保存
        page_source = get_page_source()
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(page_source)
        
        return file_path
        
    except Exception as e:
        from utils.logger import logger
        logger.error(f"保存页面源码失败: {str(e)}", exc_info=True)
        raise


def block_images() -> None:
    """
    阻止页面加载图片（用于加快页面加载速度）
    """
    browser_engine.context.route("**/*.{png,jpg,jpeg,gif,svg,webp}", lambda route: route.abort())


def block_media() -> None:
    """
    阻止页面加载媒体文件（视频、音频等）
    """
    browser_engine.context.route("**/*.{mp4,webm,ogg,mp3,wav}", lambda route: route.abort())


def set_user_agent(user_agent: str) -> None:
    """
    设置浏览器User-Agent
    参数:
        user_agent: User-Agent字符串
    """
    browser_engine.context.set_extra_http_headers({"User-Agent": user_agent})


def get_user_agent() -> str:
    """
    获取当前浏览器的User-Agent
    返回: User-Agent字符串
    """
    return browser_engine.page.evaluate("() => navigator.userAgent")


def wait_for_network_request(url_pattern: str, timeout: int = 30000) -> dict:
    """
    等待指定的网络请求完成
    参数:
        url_pattern: URL匹配模式（支持通配符）
        timeout: 等待超时时间（毫秒）
    返回: 请求响应信息字典
    """
    try:
        with browser_engine.page.expect_request(url_pattern, timeout=timeout) as request_info:
            request = request_info.value
        
        # 等待响应
        response = request.response()
        
        if response:
            return {
                "url": request.url,
                "method": request.method,
                "status": response.status,
                "headers": response.headers,
                "body": response.text()
            }
        else:
            return {
                "url": request.url,
                "method": request.method,
                "status": None,
                "headers": None,
                "body": None
            }
            
    except Exception as e:
        from utils.logger import logger
        logger.error(f"等待网络请求[{url_pattern}]失败: {str(e)}", exc_info=True)
        raise


def intercept_request(url_pattern: str, mock_response: dict = None) -> None:
    """
    拦截指定的网络请求并返回模拟响应
    参数:
        url_pattern: URL匹配模式（支持通配符）
        mock_response: 模拟响应数据，包含status、headers、body等
    """
    def handle_route(route):
        if mock_response:
            route.fulfill(
                status=mock_response.get("status", 200),
                headers=mock_response.get("headers", {}),
                body=mock_response.get("body", "")
            )
        else:
            route.continue_()
    
    browser_engine.context.route(url_pattern, handle_route)


def stop_intercepting(url_pattern: str) -> None:
    """
    停止拦截指定的网络请求
    参数:
        url_pattern: URL匹配模式
    """
    browser_engine.context.unroute(url_pattern)


def simulate_network_conditions(latency: int = 0, download_throughput: int = 0, upload_throughput: int = 0) -> None:
    """
    模拟网络条件
    参数:
        latency: 网络延迟（毫秒）
        download_throughput: 下载速度（字节/秒），0表示不限速
        upload_throughput: 上传速度（字节/秒），0表示不限速
    """
    browser_engine.context.set_default_navigation_timeout(60000)
    
    conditions = {}
    if latency > 0:
        conditions["latency"] = latency
    if download_throughput > 0:
        conditions["download"] = download_throughput
    if upload_throughput > 0:
        conditions["upload"] = upload_throughput
    
    if conditions:
        browser_engine.page.set_network_conditions(**conditions)
