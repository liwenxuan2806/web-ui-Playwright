#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
首页模块
功能描述: 封装首页的元素定位和操作方法
作者: Playwright Framework
版本: 1.0.0
"""

import logging
from typing import Optional

from base_page import BasePage
from config import environment_config


class HomePage(BasePage):
    """
    首页类
    描述: 封装首页的所有元素定位器和操作方法
    包括导航栏、搜索框、用户信息等元素的操作
    """
    
    # ==================== 页面URL ====================
    
    # 首页相对路径
    _PAGE_PATH: str = "/"
    
    # ==================== 元素定位器 ====================
    
    # 页面标题
    _LOCATOR_PAGE_TITLE: str = "h1.page-title"
    
    # 导航栏 - Logo
    _LOCATOR_NAV_LOGO: str = '.navbar .logo'
    
    # 导航栏 - 首页链接
    _LOCATOR_NAV_HOME: str = '.navbar a[href="/"]'
    
    # 导航栏 - 产品链接
    _LOCATOR_NAV_PRODUCTS: str = '.navbar a[href="/products"]'
    
    # 导航栏 - 服务链接
    _LOCATOR_NAV_SERVICES: str = '.navbar a[href="/services"]'
    
    # 导航栏 - 关于我们链接
    _LOCATOR_NAV_ABOUT: str = '.navbar a[href="/about"]'
    
    # 导航栏 - 联系我们链接
    _LOCATOR_NAV_CONTACT: str = '.navbar a[href="/contact"]'
    
    # 导航栏 - 用户头像/名称
    _LOCATOR_NAV_USER: str = '.navbar .user-info'
    
    # 导航栏 - 退出登录按钮
    _LOCATOR_NAV_LOGOUT: str = '.navbar .logout-btn'
    
    # 搜索框
    _LOCATOR_SEARCH_INPUT: str = 'input[name="search"]'
    
    # 搜索按钮
    _LOCATOR_SEARCH_BUTTON: str = 'button.search-btn'
    
    # 主要内容区域
    _LOCATOR_MAIN_CONTENT: str = 'main.content'
    
    # 页脚
    _LOCATOR_FOOTER: str = 'footer'
    
    # 轮播图
    _LOCATOR_CAROUSEL: str = '.carousel'
    
    # 功能卡片列表
    _LOCATOR_FEATURE_CARDS: str = '.feature-cards .card'
    
    # 用户菜单下拉列表
    _LOCATOR_USER_MENU: str = '.user-menu'
    
    def __init__(self):
        """
        初始化首页
        """
        super().__init__()
        self._logger: logging.Logger = logging.getLogger(__name__)
    
    @property
    def url(self) -> str:
        """
        获取首页完整URL
        返回: 首页的完整URL
        """
        return f"{environment_config.base_url}{self._PAGE_PATH}"
    
    def navigate(self) -> None:
        """
        导航到首页
        """
        self._logger.info(f"导航到首页: {self.url}")
        self._page.goto(self.url)
        self.wait_for_page_load()
    
    def wait_for_page_load(self) -> None:
        """
        等待首页加载完成
        描述: 等待页面标题和主要内容区域可见，表示页面加载完成
        """
        self._logger.debug("等待首页加载完成")
        self.wait_for_element_visible(self._LOCATOR_PAGE_TITLE)
        self.wait_for_element_visible(self._LOCATOR_MAIN_CONTENT)
        self._logger.debug("首页加载完成")
    
    def get_page_title(self) -> str:
        """
        获取页面标题文本
        返回: 页面标题文本
        """
        title = self.get_text(self._LOCATOR_PAGE_TITLE)
        self._logger.debug(f"页面标题: {title}")
        return title
    
    def click_logo(self) -> None:
        """
        点击Logo
        """
        self._logger.info("点击Logo")
        self.click(self._LOCATOR_NAV_LOGO)
    
    def click_nav_home(self) -> None:
        """
        点击导航栏"首页"链接
        """
        self._logger.info("点击导航栏'首页'链接")
        self.click(self._LOCATOR_NAV_HOME)
    
    def click_nav_products(self) -> None:
        """
        点击导航栏"产品"链接
        """
        self._logger.info("点击导航栏'产品'链接")
        self.click(self._LOCATOR_NAV_PRODUCTS)
    
    def click_nav_services(self) -> None:
        """
        点击导航栏"服务"链接
        """
        self._logger.info("点击导航栏'服务'链接")
        self.click(self._LOCATOR_NAV_SERVICES)
    
    def click_nav_about(self) -> None:
        """
        点击导航栏"关于我们"链接
        """
        self._logger.info("点击导航栏'关于我们'链接")
        self.click(self._LOCATOR_NAV_ABOUT)
    
    def click_nav_contact(self) -> None:
        """
        点击导航栏"联系我们"链接
        """
        self._logger.info("点击导航栏'联系我们'链接")
        self.click(self._LOCATOR_NAV_CONTACT)
    
    def get_user_info(self) -> str:
        """
        获取用户信息（头像旁的用户名或昵称）
        返回: 用户信息文本
        """
        user_info = self.get_text(self._LOCATOR_NAV_USER)
        self._logger.debug(f"当前用户信息: {user_info}")
        return user_info
    
    def click_user_info(self) -> None:
        """
        点击用户信息区域（展开用户菜单）
        """
        self._logger.info("点击用户信息区域")
        self.click(self._LOCATOR_NAV_USER)
    
    def click_logout(self) -> None:
        """
        点击退出登录按钮
        """
        self._logger.info("点击退出登录按钮")
        self.click(self._LOCATOR_NAV_LOGOUT)
    
    def is_user_logged_in(self) -> bool:
        """
        检查用户是否已登录
        返回: 如果用户已登录返回True，否则返回False
        """
        result = self.is_visible(self._LOCATOR_NAV_USER)
        self._logger.debug(f"用户登录状态: {result}")
        return result
    
    def search(self, keyword: str) -> None:
        """
        执行搜索操作
        参数:
            keyword: 搜索关键词
        """
        self._logger.info(f"执行搜索: {keyword}")
        
        # 输入搜索关键词
        self.fill(self._LOCATOR_SEARCH_INPUT, keyword)
        
        # 点击搜索按钮
        self.click(self._LOCATOR_SEARCH_BUTTON)
        
        # 等待搜索结果加载
        self.wait_for_network_idle()
        
        self._logger.info("搜索操作完成")
    
    def get_feature_card_count(self) -> int:
        """
        获取功能卡片数量
        返回: 功能卡片数量
        """
        count = self.get_element_count(self._LOCATOR_FEATURE_CARDS)
        self._logger.debug(f"功能卡片数量: {count}")
        return count
    
    def get_feature_card_titles(self) -> list:
        """
        获取所有功能卡片的标题列表
        返回: 标题列表
        """
        cards = self.get_elements(self._LOCATOR_FEATURE_CARDS)
        titles = []
        
        for card in cards:
            title_locator = card.locator('h3')
            title = title_locator.text_content() or ""
            titles.append(title)
        
        self._logger.debug(f"功能卡片标题列表: {titles}")
        return titles
    
    def click_feature_card(self, index: int) -> None:
        """
        点击指定索引的功能卡片
        参数:
            index: 卡片索引（从0开始）
        """
        self._logger.info(f"点击第[{index}]个功能卡片")
        
        cards = self.get_elements(self._LOCATOR_FEATURE_CARDS)
        if index < len(cards):
            cards[index].click()
            self._logger.debug(f"成功点击第[{index}]个功能卡片")
        else:
            raise IndexError(f"功能卡片索引[{index}]超出范围")
    
    def is_carousel_displayed(self) -> bool:
        """
        检查轮播图是否显示
        返回: 如果显示返回True，否则返回False
        """
        result = self.is_visible(self._LOCATOR_CAROUSEL)
        self._logger.debug(f"轮播图显示状态: {result}")
        return result
    
    def is_footer_displayed(self) -> bool:
        """
        检查页脚是否显示
        返回: 如果显示返回True，否则返回False
        """
        result = self.is_visible(self._LOCATOR_FOOTER)
        self._logger.debug(f"页脚显示状态: {result}")
        return result
    
    def logout(self) -> None:
        """
        执行完整的退出登录流程
        """
        self._logger.info("执行退出登录操作")
        
        # 点击用户信息区域展开菜单
        self.click_user_info()
        
        # 等待用户菜单出现
        self.wait_for_element_visible(self._LOCATOR_USER_MENU)
        
        # 点击退出登录按钮
        self.click_logout()
        
        # 等待页面导航完成
        self.wait_for_navigation()
        
        self._logger.info("退出登录操作完成")
