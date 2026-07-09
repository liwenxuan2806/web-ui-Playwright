#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
浏览器引擎模块
功能描述: 封装Playwright浏览器操作，提供统一的浏览器管理接口
作者: Playwright Framework
版本: 1.0.0
"""

import os
import logging
from typing import Optional, Dict, Any
from playwright.sync_api import (
    Playwright,
    sync_playwright,
    Browser,
    BrowserContext,
    Page,
    ViewportSize,
)

from config import browser_config
from settings import DIRS


class BrowserEngine:
    """
    浏览器引擎类
    描述: 封装Playwright浏览器的初始化、配置和管理功能
    提供统一的浏览器操作接口，包括打开/关闭浏览器、创建页面、截图等
    """
    
    def __init__(self):
        """
        初始化浏览器引擎
        """
        # Playwright实例
        self._playwright: Optional[Playwright] = None
        
        # 浏览器实例
        self._browser: Optional[Browser] = None
        
        # 浏览器上下文实例
        self._context: Optional[BrowserContext] = None
        
        # 当前活动页面实例
        self._page: Optional[Page] = None
        
        # 页面栈（用于管理多个页面）
        self._page_stack: list = []
        
        # 截图计数（用于生成唯一的截图文件名）
        self._screenshot_count: int = 0
        
        # 日志记录器
        self._logger: logging.Logger = logging.getLogger(__name__)
    
    def start(self) -> None:
        """
        启动浏览器引擎
        描述: 初始化Playwright，创建浏览器和上下文
        """
        try:
            self._logger.info("正在启动浏览器引擎...")
            
            # 初始化Playwright
            self._playwright = sync_playwright().start()
            self._logger.debug("Playwright初始化成功")
            
            # 根据配置创建浏览器
            browser_type = browser_config.BROWSER_TYPE
            
            # 浏览器启动参数配置
            launch_options: Dict[str, Any] = {
                "headless": browser_config.HEADLESS,
                "timeout": browser_config.DEFAULT_TIMEOUT,
            }
            
            # 根据浏览器类型选择对应的启动方法
            if browser_type == "chromium":
                self._browser = self._playwright.chromium.launch(**launch_options)
            elif browser_type == "firefox":
                self._browser = self._playwright.firefox.launch(**launch_options)
            elif browser_type == "webkit":
                self._browser = self._playwright.webkit.launch(**launch_options)
            else:
                raise ValueError(f"不支持的浏览器类型: {browser_type}")
            
            self._logger.info(f"浏览器[{browser_type}]启动成功")
            
            # 创建浏览器上下文
            self._create_context()
            
        except Exception as e:
            self._logger.error(f"浏览器引擎启动失败: {str(e)}", exc_info=True)
            raise
    
    def _create_context(self) -> None:
        """
        创建浏览器上下文
        描述: 根据配置创建浏览器上下文，包括视口、截图、视频等设置
        """
        try:
            # 上下文配置参数
            context_options: Dict[str, Any] = {
                "timeout": browser_config.DEFAULT_TIMEOUT,
                "page_timeout": browser_config.PAGE_LOAD_TIMEOUT,
            }
            
            # 配置视口大小
            if not browser_config.MAXIMIZE_WINDOW:
                context_options["viewport"] = ViewportSize(
                    width=browser_config.VIEWPORT_WIDTH,
                    height=browser_config.VIEWPORT_HEIGHT,
                )
            
            # 配置截图路径（如果启用）
            if browser_config.ENABLE_SCREENSHOT:
                context_options["screenshot"] = {
                    "path": os.path.join(DIRS["screenshots"], "{name}.png"),
                    "full_page": True,
                }
            
            # 配置视频录制路径（如果启用）
            if browser_config.ENABLE_VIDEO:
                context_options["video"] = {
                    "path": os.path.join(DIRS["videos"], "{name}.webm"),
                }
            
            # 创建上下文
            self._context = self._browser.new_context(**context_options)
            self._logger.debug("浏览器上下文创建成功")
            
            # 如果配置了保存上下文，尝试加载之前保存的状态
            if browser_config.SAVE_CONTEXT:
                self._load_context_state()
            
        except Exception as e:
            self._logger.error(f"创建浏览器上下文失败: {str(e)}", exc_info=True)
            raise
    
    def _load_context_state(self) -> None:
        """
        加载上下文状态
        描述: 尝试从本地文件加载之前保存的浏览器上下文（包含cookies、localStorage等）
        """
        try:
            context_path = browser_config.CONTEXT_PATH
            storage_state_path = os.path.join(context_path, "storage_state.json")
            
            if os.path.exists(storage_state_path):
                self._context.storage_state(path=storage_state_path)
                self._logger.info(f"已加载上下文状态: {storage_state_path}")
            else:
                self._logger.debug(f"未找到上下文状态文件: {storage_state_path}")
                
        except Exception as e:
            self._logger.warning(f"加载上下文状态失败: {str(e)}")
    
    def save_context_state(self) -> None:
        """
        保存上下文状态
        描述: 将当前浏览器上下文的状态（cookies、localStorage等）保存到本地文件
        """
        try:
            if self._context and browser_config.SAVE_CONTEXT:
                context_path = browser_config.CONTEXT_PATH
                os.makedirs(context_path, exist_ok=True)
                storage_state_path = os.path.join(context_path, "storage_state.json")
                self._context.storage_state(path=storage_state_path)
                self._logger.info(f"上下文状态已保存: {storage_state_path}")
                
        except Exception as e:
            self._logger.error(f"保存上下文状态失败: {str(e)}", exc_info=True)
    
    def new_page(self) -> Page:
        """
        创建新页面
        返回: 新创建的Page对象
        """
        try:
            if not self._context:
                raise RuntimeError("浏览器上下文未创建，请先调用start()方法")
            
            page = self._context.new_page()
            
            # 设置页面超时时间
            page.set_default_timeout(browser_config.DEFAULT_TIMEOUT)
            page.set_default_navigation_timeout(browser_config.PAGE_LOAD_TIMEOUT)
            
            # 最大化窗口（如果配置）
            if browser_config.MAXIMIZE_WINDOW:
                page.maximize()
            
            # 将页面压入页面栈
            self._page_stack.append(page)
            self._page = page
            
            self._logger.debug(f"创建新页面，当前页面数量: {len(self._page_stack)}")
            
            return page
            
        except Exception as e:
            self._logger.error(f"创建新页面失败: {str(e)}", exc_info=True)
            raise
    
    def close_page(self, page: Optional[Page] = None) -> None:
        """
        关闭页面
        参数:
            page: 要关闭的页面对象，如果为None则关闭当前页面
        """
        try:
            target_page = page or self._page
            
            if target_page:
                target_page.close()
                
                # 从页面栈中移除
                if target_page in self._page_stack:
                    self._page_stack.remove(target_page)
                
                # 更新当前页面为栈顶页面
                self._page = self._page_stack[-1] if self._page_stack else None
                
                self._logger.debug(f"关闭页面，当前页面数量: {len(self._page_stack)}")
                
        except Exception as e:
            self._logger.error(f"关闭页面失败: {str(e)}", exc_info=True)
            raise
    
    def navigate(self, url: str, timeout: Optional[int] = None) -> None:
        """
        导航到指定URL
        参数:
            url: 目标URL
            timeout: 导航超时时间（毫秒），默认为配置中的页面加载超时时间
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面，请先调用new_page()方法")
            
            self._logger.info(f"正在导航到: {url}")
            
            navigation_timeout = timeout or browser_config.PAGE_LOAD_TIMEOUT
            self._page.goto(url, timeout=navigation_timeout)
            
            self._logger.info(f"导航成功: {url}")
            
        except Exception as e:
            self._logger.error(f"导航失败[{url}]: {str(e)}", exc_info=True)
            raise
    
    def wait_for_page_load(self, state: str = "load", timeout: Optional[int] = None) -> None:
        """
        等待页面加载完成
        参数:
            state: 等待的加载状态，可选值: load, domcontentloaded, networkidle
            timeout: 等待超时时间（毫秒）
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            if state not in ["load", "domcontentloaded", "networkidle"]:
                raise ValueError(f"无效的加载状态: {state}")
            
            self._logger.debug(f"等待页面加载状态: {state}")
            
            wait_timeout = timeout or browser_config.PAGE_LOAD_TIMEOUT
            self._page.wait_for_load_state(state=state, timeout=wait_timeout)
            
            self._logger.debug("页面加载完成")
            
        except Exception as e:
            self._logger.error(f"等待页面加载失败: {str(e)}", exc_info=True)
            raise
    
    def screenshot(self, name: Optional[str] = None, full_page: bool = True) -> str:
        """
        截取当前页面截图
        参数:
            name: 截图文件名（不含扩展名），如果为None则自动生成
            full_page: 是否截取完整页面
        返回: 截图文件的完整路径
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            if not browser_config.ENABLE_SCREENSHOT:
                self._logger.warning("截图功能未启用")
                return ""
            
            # 生成截图文件名
            self._screenshot_count += 1
            screenshot_name = name or f"screenshot_{self._screenshot_count:04d}"
            screenshot_path = os.path.join(DIRS["screenshots"], f"{screenshot_name}.png")
            
            # 确保目录存在
            os.makedirs(DIRS["screenshots"], exist_ok=True)
            
            # 截取截图
            self._page.screenshot(path=screenshot_path, full_page=full_page)
            
            self._logger.info(f"截图已保存: {screenshot_path}")
            
            return screenshot_path
            
        except Exception as e:
            self._logger.error(f"截图失败: {str(e)}", exc_info=True)
            raise
    
    def execute_script(self, script: str, *args) -> Any:
        """
        执行JavaScript脚本
        参数:
            script: JavaScript脚本字符串
            *args: 传递给脚本的参数
        返回: 脚本执行结果
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            self._logger.debug(f"执行JavaScript脚本: {script[:50]}...")
            
            result = self._page.evaluate(script, *args)
            
            self._logger.debug(f"脚本执行结果: {result}")
            
            return result
            
        except Exception as e:
            self._logger.error(f"执行JavaScript脚本失败: {str(e)}", exc_info=True)
            raise
    
    def go_back(self) -> None:
        """
        后退到上一页
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            self._logger.debug("执行后退操作")
            self._page.go_back()
            
        except Exception as e:
            self._logger.error(f"后退操作失败: {str(e)}", exc_info=True)
            raise
    
    def go_forward(self) -> None:
        """
        前进到下一页
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            self._logger.debug("执行前进操作")
            self._page.go_forward()
            
        except Exception as e:
            self._logger.error(f"前进操作失败: {str(e)}", exc_info=True)
            raise
    
    def refresh(self) -> None:
        """
        刷新当前页面
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            self._logger.debug("执行页面刷新")
            self._page.reload()
            
        except Exception as e:
            self._logger.error(f"刷新页面失败: {str(e)}", exc_info=True)
            raise
    
    def get_current_url(self) -> str:
        """
        获取当前页面URL
        返回: 当前页面的URL字符串
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            return self._page.url
            
        except Exception as e:
            self._logger.error(f"获取当前URL失败: {str(e)}", exc_info=True)
            raise
    
    def get_page_title(self) -> str:
        """
        获取当前页面标题
        返回: 当前页面的标题字符串
        """
        try:
            if not self._page:
                raise RuntimeError("当前没有活动页面")
            
            return self._page.title()
            
        except Exception as e:
            self._logger.error(f"获取页面标题失败: {str(e)}", exc_info=True)
            raise
    
    def stop(self) -> None:
        """
        停止浏览器引擎
        描述: 关闭所有页面、上下文和浏览器，释放资源
        """
        try:
            self._logger.info("正在停止浏览器引擎...")
            
            # 保存上下文状态
            self.save_context_state()
            
            # 关闭所有页面
            for page in self._page_stack:
                try:
                    page.close()
                except Exception as e:
                    self._logger.warning(f"关闭页面时出错: {str(e)}")
            
            self._page_stack.clear()
            self._page = None
            
            # 关闭上下文
            if self._context:
                self._context.close()
                self._context = None
                self._logger.debug("浏览器上下文已关闭")
            
            # 关闭浏览器
            if self._browser:
                self._browser.close()
                self._browser = None
                self._logger.debug("浏览器已关闭")
            
            # 停止Playwright
            if self._playwright:
                self._playwright.stop()
                self._playwright = None
                self._logger.debug("Playwright已停止")
            
            self._logger.info("浏览器引擎停止完成")
            
        except Exception as e:
            self._logger.error(f"停止浏览器引擎失败: {str(e)}", exc_info=True)
            raise
    
    @property
    def page(self) -> Page:
        """
        获取当前活动页面
        返回: 当前Page对象
        """
        if not self._page:
            raise RuntimeError("当前没有活动页面，请先调用new_page()方法")
        return self._page
    
    @property
    def context(self) -> BrowserContext:
        """
        获取浏览器上下文
        返回: 当前BrowserContext对象
        """
        if not self._context:
            raise RuntimeError("浏览器上下文未创建")
        return self._context
    
    @property
    def browser(self) -> Browser:
        """
        获取浏览器实例
        返回: 当前Browser对象
        """
        if not self._browser:
            raise RuntimeError("浏览器未启动")
        return self._browser


# 创建全局浏览器引擎实例
browser_engine = BrowserEngine()
