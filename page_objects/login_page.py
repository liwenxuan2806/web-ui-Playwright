#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
登录页面模块
功能描述: 封装登录页面的元素定位和操作方法
作者: Playwright Framework
版本: 1.0.0
"""

import logging
from typing import Optional

from base_page import BasePage
from config import environment_config


class LoginPage(BasePage):
    """
    登录页面类
    描述: 封装登录页面的所有元素定位器和操作方法
    包括用户名输入、密码输入、登录按钮点击等
    """
    
    # ==================== 页面URL ====================
    
    # 登录页面相对路径
    _PAGE_PATH: str = "/login"
    
    # ==================== 元素定位器 ====================
    
    # 用户名输入框
    _LOCATOR_USERNAME_INPUT: str = 'input[name="username"]'
    
    # 密码输入框
    _LOCATOR_PASSWORD_INPUT: str = 'input[name="password"]'
    
    # 登录按钮
    _LOCATOR_LOGIN_BUTTON: str = 'button[type="submit"]'
    
    # 记住我复选框
    _LOCATOR_REMEMBER_ME_CHECKBOX: str = 'input[name="rememberMe"]'
    
    # 忘记密码链接
    _LOCATOR_FORGOT_PASSWORD_LINK: str = 'a[href="/forgot-password"]'
    
    # 注册链接
    _LOCATOR_REGISTER_LINK: str = 'a[href="/register"]'
    
    # 错误提示消息
    _LOCATOR_ERROR_MESSAGE: str = '.error-message'
    
    # 成功提示消息
    _LOCATOR_SUCCESS_MESSAGE: str = '.success-message'
    
    def __init__(self):
        """
        初始化登录页面
        """
        super().__init__()
        self._logger: logging.Logger = logging.getLogger(__name__)
    
    @property
    def url(self) -> str:
        """
        获取登录页面完整URL
        返回: 登录页面的完整URL
        """
        return f"{environment_config.base_url}{self._PAGE_PATH}"
    
    def navigate(self) -> None:
        """
        导航到登录页面
        """
        self._logger.info(f"导航到登录页面: {self.url}")
        self._page.goto(self.url)
        self.wait_for_page_load()
    
    def wait_for_page_load(self) -> None:
        """
        等待登录页面加载完成
        描述: 等待用户名输入框可见，表示页面加载完成
        """
        self._logger.debug("等待登录页面加载完成")
        self.wait_for_element_visible(self._LOCATOR_USERNAME_INPUT)
        self._logger.debug("登录页面加载完成")
    
    def enter_username(self, username: str) -> None:
        """
        输入用户名
        参数:
            username: 用户名
        """
        self._logger.info(f"输入用户名: {username}")
        self.fill(self._LOCATOR_USERNAME_INPUT, username)
    
    def enter_password(self, password: str) -> None:
        """
        输入密码
        参数:
            password: 密码
        """
        self._logger.info("输入密码: ****")
        self.fill(self._LOCATOR_PASSWORD_INPUT, password)
    
    def click_login_button(self) -> None:
        """
        点击登录按钮
        """
        self._logger.info("点击登录按钮")
        self.click(self._LOCATOR_LOGIN_BUTTON)
    
    def check_remember_me(self) -> None:
        """
        勾选"记住我"复选框
        """
        self._logger.info("勾选'记住我'")
        self.check(self._LOCATOR_REMEMBER_ME_CHECKBOX)
    
    def uncheck_remember_me(self) -> None:
        """
        取消勾选"记住我"复选框
        """
        self._logger.info("取消勾选'记住我'")
        self.uncheck(self._LOCATOR_REMEMBER_ME_CHECKBOX)
    
    def is_remember_me_checked(self) -> bool:
        """
        检查"记住我"复选框是否被选中
        返回: 如果被选中返回True，否则返回False
        """
        result = self.is_checked(self._LOCATOR_REMEMBER_ME_CHECKBOX)
        self._logger.debug(f"'记住我'复选框状态: {result}")
        return result
    
    def click_forgot_password(self) -> None:
        """
        点击"忘记密码"链接
        """
        self._logger.info("点击'忘记密码'链接")
        self.click(self._LOCATOR_FORGOT_PASSWORD_LINK)
    
    def click_register(self) -> None:
        """
        点击"注册"链接
        """
        self._logger.info("点击'注册'链接")
        self.click(self._LOCATOR_REGISTER_LINK)
    
    def get_error_message(self) -> str:
        """
        获取错误提示消息
        返回: 错误提示消息文本
        """
        message = self.get_text(self._LOCATOR_ERROR_MESSAGE)
        self._logger.debug(f"错误提示消息: {message}")
        return message
    
    def get_success_message(self) -> str:
        """
        获取成功提示消息
        返回: 成功提示消息文本
        """
        message = self.get_text(self._LOCATOR_SUCCESS_MESSAGE)
        self._logger.debug(f"成功提示消息: {message}")
        return message
    
    def is_error_message_displayed(self) -> bool:
        """
        检查错误提示消息是否显示
        返回: 如果显示返回True，否则返回False
        """
        return self.is_visible(self._LOCATOR_ERROR_MESSAGE)
    
    def is_success_message_displayed(self) -> bool:
        """
        检查成功提示消息是否显示
        返回: 如果显示返回True，否则返回False
        """
        return self.is_visible(self._LOCATOR_SUCCESS_MESSAGE)
    
    def login(self, username: str, password: str, remember_me: bool = False) -> None:
        """
        执行完整的登录流程
        参数:
            username: 用户名
            password: 密码
            remember_me: 是否记住登录状态
        """
        self._logger.info(f"执行登录操作: username={username}, remember_me={remember_me}")
        
        # 输入用户名
        self.enter_username(username)
        
        # 输入密码
        self.enter_password(password)
        
        # 根据参数决定是否勾选记住我
        if remember_me:
            self.check_remember_me()
        else:
            self.uncheck_remember_me()
        
        # 点击登录按钮
        self.click_login_button()
        
        # 等待页面导航完成
        self.wait_for_navigation()
        
        self._logger.info("登录操作完成")
