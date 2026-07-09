#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
页面基类模块
功能描述: 定义所有页面类的基类，封装通用的页面操作方法
作者: Playwright Framework
版本: 1.0.0
"""

import logging
from typing import Optional, Union, List, Any
from playwright.sync_api import Page, Locator, ElementHandle

from config import browser_config, test_config
from browser_engine import browser_engine


class BasePage:
    """
    页面基类
    描述: 所有页面类的父类，封装通用的页面操作方法
    包括元素定位、点击、输入、等待等核心操作
    """
    
    def __init__(self, page: Optional[Page] = None):
        """
        初始化页面基类
        参数:
            page: Playwright Page对象，如果为None则使用全局browser_engine的当前页面
        """
        # 当前页面对象
        self._page: Page = page or browser_engine.page
        
        # 日志记录器
        self._logger: logging.Logger = logging.getLogger(__name__)
    
    def _locator(self, selector: str) -> Locator:
        """
        获取元素定位器
        参数:
            selector: CSS选择器或XPath表达式
        返回: Playwright Locator对象
        """
        return self._page.locator(selector)
    
    def _wait_for_selector(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        等待元素出现
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待超时时间（毫秒）
        """
        try:
            wait_timeout = timeout or browser_config.LOCATOR_TIMEOUT
            self._page.wait_for_selector(selector, timeout=wait_timeout)
            self._logger.debug(f"元素[{selector}]已出现")
            
        except Exception as e:
            self._logger.error(f"等待元素[{selector}]出现失败: {str(e)}", exc_info=True)
            raise
    
    def _wait_for_locator(self, locator: Locator, timeout: Optional[int] = None) -> None:
        """
        等待定位器对应的元素出现
        参数:
            locator: Playwright Locator对象
            timeout: 等待超时时间（毫秒）
        """
        try:
            wait_timeout = timeout or browser_config.LOCATOR_TIMEOUT
            locator.wait_for(timeout=wait_timeout)
            self._logger.debug("定位器对应的元素已出现")
            
        except Exception as e:
            self._logger.error(f"等待定位器对应的元素出现失败: {str(e)}", exc_info=True)
            raise
    
    def wait_for_element_visible(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        等待元素可见
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待超时时间（毫秒）
        """
        try:
            wait_timeout = timeout or test_config.WAIT_FOR_VISIBLE_TIMEOUT * 1000
            self._locator(selector).wait_for(state="visible", timeout=wait_timeout)
            self._logger.debug(f"元素[{selector}]已可见")
            
        except Exception as e:
            self._logger.error(f"等待元素[{selector}]可见失败: {str(e)}", exc_info=True)
            raise
    
    def wait_for_element_hidden(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        等待元素隐藏
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待超时时间（毫秒）
        """
        try:
            wait_timeout = timeout or test_config.WAIT_FOR_VISIBLE_TIMEOUT * 1000
            self._locator(selector).wait_for(state="hidden", timeout=wait_timeout)
            self._logger.debug(f"元素[{selector}]已隐藏")
            
        except Exception as e:
            self._logger.error(f"等待元素[{selector}]隐藏失败: {str(e)}", exc_info=True)
            raise
    
    def wait_for_element_clickable(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        等待元素可点击
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待超时时间（毫秒）
        """
        try:
            wait_timeout = timeout or test_config.WAIT_FOR_CLICKABLE_TIMEOUT * 1000
            self._locator(selector).wait_for(state="visible", timeout=wait_timeout)
            self._logger.debug(f"元素[{selector}]已可点击")
            
        except Exception as e:
            self._logger.error(f"等待元素[{selector}]可点击失败: {str(e)}", exc_info=True)
            raise
    
    def click(self, selector: str, timeout: Optional[int] = None, force: bool = False) -> None:
        """
        点击元素
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可点击的超时时间（毫秒）
            force: 是否强制点击（不等待元素状态）
        """
        try:
            self._logger.info(f"点击元素: {selector}")
            
            locator = self._locator(selector)
            
            if not force:
                self.wait_for_element_clickable(selector, timeout)
            
            locator.click(force=force)
            
            self._logger.debug(f"成功点击元素: {selector}")
            
        except Exception as e:
            self._logger.error(f"点击元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def double_click(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        双击元素
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可点击的超时时间（毫秒）
        """
        try:
            self._logger.info(f"双击元素: {selector}")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_clickable(selector, timeout)
            
            locator.dblclick()
            
            self._logger.debug(f"成功双击元素: {selector}")
            
        except Exception as e:
            self._logger.error(f"双击元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def fill(self, selector: str, value: str, timeout: Optional[int] = None) -> None:
        """
        填写表单输入框
        参数:
            selector: CSS选择器或XPath表达式
            value: 要填写的值
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"填写元素[{selector}]: {value}")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.fill(value)
            
            self._logger.debug(f"成功填写元素[{selector}]")
            
        except Exception as e:
            self._logger.error(f"填写元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def type(self, selector: str, text: str, delay: int = 0, timeout: Optional[int] = None) -> None:
        """
        模拟键盘输入文本（逐字符输入）
        参数:
            selector: CSS选择器或XPath表达式
            text: 要输入的文本
            delay: 每个字符输入的延迟时间（毫秒）
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"输入文本到元素[{selector}]: {text}")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.type(text, delay=delay)
            
            self._logger.debug(f"成功输入文本到元素[{selector}]")
            
        except Exception as e:
            self._logger.error(f"输入文本到元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def clear(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        清空输入框内容
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"清空元素[{selector}]")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.clear()
            
            self._logger.debug(f"成功清空元素[{selector}]")
            
        except Exception as e:
            self._logger.error(f"清空元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def select_option(self, selector: str, value: Optional[str] = None, label: Optional[str] = None, index: Optional[int] = None) -> None:
        """
        选择下拉框选项
        参数:
            selector: CSS选择器或XPath表达式
            value: 选项的值（value属性）
            label: 选项的显示文本
            index: 选项的索引（从0开始）
        """
        try:
            self._logger.info(f"选择下拉框[{selector}]选项: value={value}, label={label}, index={index}")
            
            locator = self._locator(selector)
            
            select_options = {}
            if value:
                select_options["value"] = value
            if label:
                select_options["label"] = label
            if index is not None:
                select_options["index"] = index
            
            locator.select_option(**select_options)
            
            self._logger.debug(f"成功选择下拉框[{selector}]选项")
            
        except Exception as e:
            self._logger.error(f"选择下拉框[{selector}]选项失败: {str(e)}", exc_info=True)
            raise
    
    def check(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        勾选复选框或单选框
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"勾选元素[{selector}]")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.check()
            
            self._logger.debug(f"成功勾选元素[{selector}]")
            
        except Exception as e:
            self._logger.error(f"勾选元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def uncheck(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        取消勾选复选框
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"取消勾选元素[{selector}]")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.uncheck()
            
            self._logger.debug(f"成功取消勾选元素[{selector}]")
            
        except Exception as e:
            self._logger.error(f"取消勾选元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def hover(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        鼠标悬停在元素上
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"悬停在元素[{selector}]上")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.hover()
            
            self._logger.debug(f"成功悬停在元素[{selector}]上")
            
        except Exception as e:
            self._logger.error(f"悬停在元素[{selector}]上失败: {str(e)}", exc_info=True)
            raise
    
    def focus(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        聚焦到元素
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"聚焦到元素[{selector}]")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.focus()
            
            self._logger.debug(f"成功聚焦到元素[{selector}]")
            
        except Exception as e:
            self._logger.error(f"聚焦到元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def press_key(self, key: str, delay: int = 0) -> None:
        """
        按下键盘按键
        参数:
            key: 按键名称，如 'Enter', 'Tab', 'Escape', 'Control+C' 等
            delay: 按键后的延迟时间（毫秒）
        """
        try:
            self._logger.info(f"按下按键: {key}")
            
            self._page.keyboard.press(key, delay=delay)
            
            self._logger.debug(f"成功按下按键: {key}")
            
        except Exception as e:
            self._logger.error(f"按下按键[{key}]失败: {str(e)}", exc_info=True)
            raise
    
    def get_text(self, selector: str, timeout: Optional[int] = None) -> str:
        """
        获取元素的文本内容
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可见的超时时间（毫秒）
        返回: 元素的文本内容
        """
        try:
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            text = locator.text_content() or ""
            
            self._logger.debug(f"获取元素[{selector}]文本: {text}")
            
            return text
            
        except Exception as e:
            self._logger.error(f"获取元素[{selector}]文本失败: {str(e)}", exc_info=True)
            raise
    
    def get_attribute(self, selector: str, attribute: str, timeout: Optional[int] = None) -> Optional[str]:
        """
        获取元素的属性值
        参数:
            selector: CSS选择器或XPath表达式
            attribute: 属性名称
            timeout: 等待元素可见的超时时间（毫秒）
        返回: 属性值，如果属性不存在则返回None
        """
        try:
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            value = locator.get_attribute(attribute)
            
            self._logger.debug(f"获取元素[{selector}]属性[{attribute}]: {value}")
            
            return value
            
        except Exception as e:
            self._logger.error(f"获取元素[{selector}]属性[{attribute}]失败: {str(e)}", exc_info=True)
            raise
    
    def is_visible(self, selector: str) -> bool:
        """
        检查元素是否可见
        参数:
            selector: CSS选择器或XPath表达式
        返回: 如果元素可见返回True，否则返回False
        """
        try:
            result = self._locator(selector).is_visible()
            
            self._logger.debug(f"元素[{selector}]可见性: {result}")
            
            return result
            
        except Exception as e:
            self._logger.error(f"检查元素[{selector}]可见性失败: {str(e)}", exc_info=True)
            return False
    
    def is_enabled(self, selector: str) -> bool:
        """
        检查元素是否可用（可交互）
        参数:
            selector: CSS选择器或XPath表达式
        返回: 如果元素可用返回True，否则返回False
        """
        try:
            result = self._locator(selector).is_enabled()
            
            self._logger.debug(f"元素[{selector}]可用性: {result}")
            
            return result
            
        except Exception as e:
            self._logger.error(f"检查元素[{selector}]可用性失败: {str(e)}", exc_info=True)
            return False
    
    def is_checked(self, selector: str) -> bool:
        """
        检查复选框或单选框是否被选中
        参数:
            selector: CSS选择器或XPath表达式
        返回: 如果被选中返回True，否则返回False
        """
        try:
            result = self._locator(selector).is_checked()
            
            self._logger.debug(f"元素[{selector}]选中状态: {result}")
            
            return result
            
        except Exception as e:
            self._logger.error(f"检查元素[{selector}]选中状态失败: {str(e)}", exc_info=True)
            return False
    
    def wait_for_navigation(self, timeout: Optional[int] = None) -> None:
        """
        等待页面导航完成
        参数:
            timeout: 等待超时时间（毫秒）
        """
        try:
            self._logger.debug("等待页面导航完成")
            
            wait_timeout = timeout or browser_config.PAGE_LOAD_TIMEOUT
            self._page.wait_for_navigation(timeout=wait_timeout)
            
            self._logger.debug("页面导航完成")
            
        except Exception as e:
            self._logger.error(f"等待页面导航失败: {str(e)}", exc_info=True)
            raise
    
    def wait_for_network_idle(self, timeout: Optional[int] = None) -> None:
        """
        等待网络请求空闲（没有新的网络请求）
        参数:
            timeout: 等待超时时间（毫秒）
        """
        try:
            self._logger.debug("等待网络请求空闲")
            
            wait_timeout = timeout or test_config.WAIT_FOR_LOAD_STATE_TIMEOUT * 1000
            self._page.wait_for_load_state("networkidle", timeout=wait_timeout)
            
            self._logger.debug("网络请求已空闲")
            
        except Exception as e:
            self._logger.error(f"等待网络请求空闲失败: {str(e)}", exc_info=True)
            raise
    
    def scroll_to_element(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        滚动到指定元素位置
        参数:
            selector: CSS选择器或XPath表达式
            timeout: 等待元素可见的超时时间（毫秒）
        """
        try:
            self._logger.info(f"滚动到元素[{selector}]")
            
            locator = self._locator(selector)
            
            if timeout:
                self.wait_for_element_visible(selector, timeout)
            
            locator.scroll_into_view_if_needed()
            
            self._logger.debug(f"成功滚动到元素[{selector}]")
            
        except Exception as e:
            self._logger.error(f"滚动到元素[{selector}]失败: {str(e)}", exc_info=True)
            raise
    
    def switch_to_frame(self, selector: Optional[str] = None, index: Optional[int] = None) -> None:
        """
        切换到iframe
        参数:
            selector: iframe的CSS选择器或XPath表达式
            index: iframe的索引（从0开始）
        """
        try:
            if selector:
                self._logger.info(f"切换到iframe: {selector}")
                frame_locator = self._locator(selector).frame_locator("")
                self._page = frame_locator.page
            elif index is not None:
                self._logger.info(f"切换到iframe索引: {index}")
                frames = self._page.frames
                if index < len(frames):
                    self._page = frames[index]
                else:
                    raise IndexError(f"iframe索引[{index}]超出范围")
            else:
                raise ValueError("必须提供selector或index参数")
            
            self._logger.debug("成功切换到iframe")
            
        except Exception as e:
            self._logger.error(f"切换到iframe失败: {str(e)}", exc_info=True)
            raise
    
    def switch_to_default_content(self) -> None:
        """
        切换回主文档（从iframe中退出）
        """
        try:
            self._logger.info("切换回主文档")
            self._page = self._page.main_frame.page
            self._logger.debug("成功切换回主文档")
            
        except Exception as e:
            self._logger.error(f"切换回主文档失败: {str(e)}", exc_info=True)
            raise
    
    def accept_alert(self, timeout: Optional[int] = None) -> str:
        """
        接受（确定）弹窗
        参数:
            timeout: 等待弹窗出现的超时时间（毫秒）
        返回: 弹窗的文本内容
        """
        try:
            self._logger.info("接受弹窗")
            
            wait_timeout = timeout or browser_config.DEFAULT_TIMEOUT
            with self._page.expect_popup(timeout=wait_timeout) as popup_info:
                # 弹窗出现后自动接受
                pass
            
            popup = popup_info.value
            alert_text = popup.text_content() or ""
            popup.accept()
            
            self._logger.debug(f"成功接受弹窗，弹窗内容: {alert_text}")
            
            return alert_text
            
        except Exception as e:
            self._logger.error(f"接受弹窗失败: {str(e)}", exc_info=True)
            raise
    
    def dismiss_alert(self, timeout: Optional[int] = None) -> str:
        """
        拒绝（取消）弹窗
        参数:
            timeout: 等待弹窗出现的超时时间（毫秒）
        返回: 弹窗的文本内容
        """
        try:
            self._logger.info("拒绝弹窗")
            
            wait_timeout = timeout or browser_config.DEFAULT_TIMEOUT
            with self._page.expect_popup(timeout=wait_timeout) as popup_info:
                pass
            
            popup = popup_info.value
            alert_text = popup.text_content() or ""
            popup.dismiss()
            
            self._logger.debug(f"成功拒绝弹窗，弹窗内容: {alert_text}")
            
            return alert_text
            
        except Exception as e:
            self._logger.error(f"拒绝弹窗失败: {str(e)}", exc_info=True)
            raise
    
    def get_element_count(self, selector: str) -> int:
        """
        获取匹配选择器的元素数量
        参数:
            selector: CSS选择器或XPath表达式
        返回: 元素数量
        """
        try:
            count = self._locator(selector).count()
            
            self._logger.debug(f"匹配选择器[{selector}]的元素数量: {count}")
            
            return count
            
        except Exception as e:
            self._logger.error(f"获取元素数量失败[{selector}]: {str(e)}", exc_info=True)
            raise
    
    def get_elements(self, selector: str) -> List[Locator]:
        """
        获取所有匹配选择器的元素定位器列表
        参数:
            selector: CSS选择器或XPath表达式
        返回: Locator对象列表
        """
        try:
            locator = self._locator(selector)
            count = locator.count()
            
            elements = []
            for i in range(count):
                elements.append(locator.nth(i))
            
            self._logger.debug(f"获取到[{count}]个匹配选择器[{selector}]的元素")
            
            return elements
            
        except Exception as e:
            self._logger.error(f"获取元素列表失败[{selector}]: {str(e)}", exc_info=True)
            raise
    
    @property
    def page(self) -> Page:
        """
        获取当前页面对象
        返回: Playwright Page对象
        """
        return self._page
    
    @page.setter
    def page(self, page: Page) -> None:
        """
        设置当前页面对象
        参数:
            page: Playwright Page对象
        """
        self._page = page
