#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
登录测试模块
功能描述: 封装登录相关的测试用例
作者: Playwright Framework
版本: 1.0.0
"""

import unittest
import logging

from browser_engine import browser_engine
from page_objects.login_page import LoginPage
from page_objects.home_page import HomePage
from utils.logger import logger


class TestLogin(unittest.TestCase):
    """
    登录测试类
    描述: 包含登录功能的所有测试用例
    测试场景包括：成功登录、失败登录、记住我功能等
    """
    
    # 测试用户名和密码（示例数据）
    TEST_USERNAME: str = "test_user"
    TEST_PASSWORD: str = "test_password"
    WRONG_PASSWORD: str = "wrong_password"
    
    @classmethod
    def setUpClass(cls) -> None:
        """
        在所有测试用例执行前执行
        描述: 初始化浏览器引擎，创建页面对象
        """
        logger.info("========== 开始执行登录测试套件 ==========")
        
        # 启动浏览器引擎
        browser_engine.start()
        
        # 创建登录页面对象
        cls.login_page = LoginPage()
        
        # 创建首页对象
        cls.home_page = HomePage()
    
    @classmethod
    def tearDownClass(cls) -> None:
        """
        在所有测试用例执行后执行
        描述: 停止浏览器引擎，释放资源
        """
        logger.info("========== 登录测试套件执行完成 ==========")
        
        # 停止浏览器引擎
        browser_engine.stop()
    
    def setUp(self) -> None:
        """
        在每个测试用例执行前执行
        描述: 导航到登录页面，确保测试环境干净
        """
        logger.info(f"------ 开始执行测试用例: {self._testMethodName} ------")
        
        # 导航到登录页面
        self.login_page.navigate()
    
    def tearDown(self) -> None:
        """
        在每个测试用例执行后执行
        描述: 截图保存，清理测试环境
        """
        # 截图保存
        browser_engine.screenshot(name=f"{self._testMethodName}")
        
        logger.info(f"------ 测试用例[{self._testMethodName}]执行完成 ------")
    
    def test_login_success(self) -> None:
        """
        测试用例: 成功登录
        描述: 使用正确的用户名和密码登录系统
        预期结果: 登录成功，跳转到首页，显示用户信息
        """
        logger.info("测试场景: 成功登录")
        
        # 执行登录操作
        self.login_page.login(self.TEST_USERNAME, self.TEST_PASSWORD)
        
        # 验证登录成功
        self.assertTrue(
            self.home_page.is_user_logged_in(),
            "用户未成功登录"
        )
        
        # 验证用户名正确显示
        user_info = self.home_page.get_user_info()
        self.assertIn(
            self.TEST_USERNAME,
            user_info,
            f"用户信息显示不正确，期望包含[{self.TEST_USERNAME}]，实际为[{user_info}]"
        )
        
        logger.info("测试通过: 成功登录")
    
    def test_login_with_wrong_password(self) -> None:
        """
        测试用例: 使用错误密码登录
        描述: 使用正确的用户名和错误的密码登录系统
        预期结果: 登录失败，显示错误提示消息
        """
        logger.info("测试场景: 使用错误密码登录")
        
        # 执行登录操作（使用错误密码）
        self.login_page.login(self.TEST_USERNAME, self.WRONG_PASSWORD)
        
        # 验证错误提示显示
        self.assertTrue(
            self.login_page.is_error_message_displayed(),
            "错误提示消息未显示"
        )
        
        # 获取错误消息
        error_message = self.login_page.get_error_message()
        logger.debug(f"错误提示消息: {error_message}")
        
        # 验证用户未登录
        self.assertFalse(
            self.home_page.is_user_logged_in(),
            "用户不应登录成功"
        )
        
        logger.info("测试通过: 使用错误密码登录")
    
    def test_login_with_empty_username(self) -> None:
        """
        测试用例: 使用空用户名登录
        描述: 使用空用户名和正确密码登录系统
        预期结果: 登录失败，显示错误提示消息
        """
        logger.info("测试场景: 使用空用户名登录")
        
        # 执行登录操作（使用空用户名）
        self.login_page.login("", self.TEST_PASSWORD)
        
        # 验证错误提示显示
        self.assertTrue(
            self.login_page.is_error_message_displayed(),
            "错误提示消息未显示"
        )
        
        logger.info("测试通过: 使用空用户名登录")
    
    def test_login_with_empty_password(self) -> None:
        """
        测试用例: 使用空密码登录
        描述: 使用正确用户名和空密码登录系统
        预期结果: 登录失败，显示错误提示消息
        """
        logger.info("测试场景: 使用空密码登录")
        
        # 执行登录操作（使用空密码）
        self.login_page.login(self.TEST_USERNAME, "")
        
        # 验证错误提示显示
        self.assertTrue(
            self.login_page.is_error_message_displayed(),
            "错误提示消息未显示"
        )
        
        logger.info("测试通过: 使用空密码登录")
    
    def test_login_with_remember_me(self) -> None:
        """
        测试用例: 登录时勾选"记住我"
        描述: 登录时勾选"记住我"复选框
        预期结果: "记住我"复选框被正确勾选
        """
        logger.info("测试场景: 登录时勾选'记住我'")
        
        # 执行登录操作（勾选记住我）
        self.login_page.login(self.TEST_USERNAME, self.TEST_PASSWORD, remember_me=True)
        
        # 返回登录页面验证记住我状态
        self.login_page.navigate()
        
        # 验证记住我复选框被勾选
        self.assertTrue(
            self.login_page.is_remember_me_checked(),
            "'记住我'复选框未被勾选"
        )
        
        logger.info("测试通过: 登录时勾选'记住我'")
    
    def test_login_without_remember_me(self) -> None:
        """
        测试用例: 登录时不勾选"记住我"
        描述: 登录时不勾选"记住我"复选框
        预期结果: "记住我"复选框未被勾选
        """
        logger.info("测试场景: 登录时不勾选'记住我'")
        
        # 先勾选记住我
        self.login_page.check_remember_me()
        
        # 执行登录操作（不勾选记住我）
        self.login_page.login(self.TEST_USERNAME, self.TEST_PASSWORD, remember_me=False)
        
        # 返回登录页面验证记住我状态
        self.login_page.navigate()
        
        # 验证记住我复选框未被勾选
        self.assertFalse(
            self.login_page.is_remember_me_checked(),
            "'记住我'复选框不应被勾选"
        )
        
        logger.info("测试通过: 登录时不勾选'记住我'")
    
    def test_forgot_password_link(self) -> None:
        """
        测试用例: 点击"忘记密码"链接
        描述: 在登录页面点击"忘记密码"链接
        预期结果: 页面跳转到忘记密码页面
        """
        logger.info("测试场景: 点击'忘记密码'链接")
        
        # 点击忘记密码链接
        self.login_page.click_forgot_password()
        
        # 等待页面导航完成
        self.login_page.wait_for_navigation()
        
        # 验证页面URL包含忘记密码路径
        current_url = browser_engine.get_current_url()
        self.assertIn(
            "/forgot-password",
            current_url,
            f"页面未跳转到忘记密码页面，当前URL: {current_url}"
        )
        
        logger.info("测试通过: 点击'忘记密码'链接")
    
    def test_register_link(self) -> None:
        """
        测试用例: 点击"注册"链接
        描述: 在登录页面点击"注册"链接
        预期结果: 页面跳转到注册页面
        """
        logger.info("测试场景: 点击'注册'链接")
        
        # 点击注册链接
        self.login_page.click_register()
        
        # 等待页面导航完成
        self.login_page.wait_for_navigation()
        
        # 验证页面URL包含注册路径
        current_url = browser_engine.get_current_url()
        self.assertIn(
            "/register",
            current_url,
            f"页面未跳转到注册页面，当前URL: {current_url}"
        )
        
        logger.info("测试通过: 点击'注册'链接")


if __name__ == "__main__":
    # 运行测试用例
    unittest.main(verbosity=2)
