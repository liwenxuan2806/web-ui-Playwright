#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
首页测试模块
功能描述: 封装首页相关的测试用例
作者: Playwright Framework
版本: 1.0.0
"""

import unittest
import logging

from browser_engine import browser_engine
from page_objects.home_page import HomePage
from utils.logger import logger


class TestHomePage(unittest.TestCase):
    """
    首页测试类
    描述: 包含首页功能的所有测试用例
    测试场景包括：页面加载、导航链接、搜索功能、用户信息等
    """
    
    # 测试搜索关键词
    TEST_SEARCH_KEYWORD: str = "test"
    
    @classmethod
    def setUpClass(cls) -> None:
        """
        在所有测试用例执行前执行
        描述: 初始化浏览器引擎，创建页面对象
        """
        logger.info("========== 开始执行首页测试套件 ==========")
        
        # 启动浏览器引擎
        browser_engine.start()
        
        # 创建首页对象
        cls.home_page = HomePage()
    
    @classmethod
    def tearDownClass(cls) -> None:
        """
        在所有测试用例执行后执行
        描述: 停止浏览器引擎，释放资源
        """
        logger.info("========== 首页测试套件执行完成 ==========")
        
        # 停止浏览器引擎
        browser_engine.stop()
    
    def setUp(self) -> None:
        """
        在每个测试用例执行前执行
        描述: 导航到首页，确保测试环境干净
        """
        logger.info(f"------ 开始执行测试用例: {self._testMethodName} ------")
        
        # 导航到首页
        self.home_page.navigate()
    
    def tearDown(self) -> None:
        """
        在每个测试用例执行后执行
        描述: 截图保存，清理测试环境
        """
        # 截图保存
        browser_engine.screenshot(name=f"{self._testMethodName}")
        
        logger.info(f"------ 测试用例[{self._testMethodName}]执行完成 ------")
    
    def test_page_title(self) -> None:
        """
        测试用例: 验证页面标题
        描述: 检查首页的页面标题是否正确显示
        预期结果: 页面标题不为空且正确显示
        """
        logger.info("测试场景: 验证页面标题")
        
        # 获取页面标题
        title = self.home_page.get_page_title()
        
        # 验证标题不为空
        self.assertIsNotNone(title, "页面标题为空")
        self.assertTrue(len(title) > 0, "页面标题长度为0")
        
        logger.debug(f"页面标题: {title}")
        logger.info("测试通过: 验证页面标题")
    
    def test_navigation_links(self) -> None:
        """
        测试用例: 验证导航链接
        描述: 检查导航栏中的各个链接是否存在
        预期结果: 所有导航链接都存在且可点击
        """
        logger.info("测试场景: 验证导航链接")
        
        # 验证导航链接存在
        self.assertTrue(
            self.home_page.is_visible(self.home_page._LOCATOR_NAV_HOME),
            "导航栏'首页'链接不存在"
        )
        
        self.assertTrue(
            self.home_page.is_visible(self.home_page._LOCATOR_NAV_PRODUCTS),
            "导航栏'产品'链接不存在"
        )
        
        self.assertTrue(
            self.home_page.is_visible(self.home_page._LOCATOR_NAV_SERVICES),
            "导航栏'服务'链接不存在"
        )
        
        self.assertTrue(
            self.home_page.is_visible(self.home_page._LOCATOR_NAV_ABOUT),
            "导航栏'关于我们'链接不存在"
        )
        
        self.assertTrue(
            self.home_page.is_visible(self.home_page._LOCATOR_NAV_CONTACT),
            "导航栏'联系我们'链接不存在"
        )
        
        logger.info("测试通过: 验证导航链接")
    
    def test_click_nav_home(self) -> None:
        """
        测试用例: 点击导航栏"首页"链接
        描述: 点击导航栏中的"首页"链接
        预期结果: 页面保持在首页或重新加载首页
        """
        logger.info("测试场景: 点击导航栏'首页'链接")
        
        # 点击首页链接
        self.home_page.click_nav_home()
        
        # 等待页面导航完成
        self.home_page.wait_for_navigation()
        
        # 验证页面URL
        current_url = browser_engine.get_current_url()
        self.assertIn(
            "/",
            current_url,
            f"页面未跳转到首页，当前URL: {current_url}"
        )
        
        logger.info("测试通过: 点击导航栏'首页'链接")
    
    def test_click_nav_products(self) -> None:
        """
        测试用例: 点击导航栏"产品"链接
        描述: 点击导航栏中的"产品"链接
        预期结果: 页面跳转到产品页面
        """
        logger.info("测试场景: 点击导航栏'产品'链接")
        
        # 点击产品链接
        self.home_page.click_nav_products()
        
        # 等待页面导航完成
        self.home_page.wait_for_navigation()
        
        # 验证页面URL
        current_url = browser_engine.get_current_url()
        self.assertIn(
            "/products",
            current_url,
            f"页面未跳转到产品页面，当前URL: {current_url}"
        )
        
        logger.info("测试通过: 点击导航栏'产品'链接")
    
    def test_click_nav_services(self) -> None:
        """
        测试用例: 点击导航栏"服务"链接
        描述: 点击导航栏中的"服务"链接
        预期结果: 页面跳转到服务页面
        """
        logger.info("测试场景: 点击导航栏'服务'链接")
        
        # 点击服务链接
        self.home_page.click_nav_services()
        
        # 等待页面导航完成
        self.home_page.wait_for_navigation()
        
        # 验证页面URL
        current_url = browser_engine.get_current_url()
        self.assertIn(
            "/services",
            current_url,
            f"页面未跳转到服务页面，当前URL: {current_url}"
        )
        
        logger.info("测试通过: 点击导航栏'服务'链接")
    
    def test_search_functionality(self) -> None:
        """
        测试用例: 搜索功能
        描述: 在首页搜索框中输入关键词并执行搜索
        预期结果: 搜索成功，显示搜索结果
        """
        logger.info("测试场景: 搜索功能")
        
        # 执行搜索
        self.home_page.search(self.TEST_SEARCH_KEYWORD)
        
        # 验证搜索后页面URL包含搜索关键词
        current_url = browser_engine.get_current_url()
        self.assertIn(
            "search",
            current_url,
            f"搜索后页面URL不正确，当前URL: {current_url}"
        )
        
        logger.info("测试通过: 搜索功能")
    
    def test_feature_cards(self) -> None:
        """
        测试用例: 验证功能卡片
        描述: 检查首页的功能卡片是否正确显示
        预期结果: 功能卡片数量大于0
        """
        logger.info("测试场景: 验证功能卡片")
        
        # 获取功能卡片数量
        card_count = self.home_page.get_feature_card_count()
        
        # 验证卡片数量大于0
        self.assertGreater(
            card_count,
            0,
            "功能卡片数量应为大于0"
        )
        
        # 获取功能卡片标题
        card_titles = self.home_page.get_feature_card_titles()
        logger.debug(f"功能卡片标题: {card_titles}")
        
        # 验证每个标题不为空
        for title in card_titles:
            self.assertTrue(
                len(title) > 0,
                "功能卡片标题为空"
            )
        
        logger.info("测试通过: 验证功能卡片")
    
    def test_carousel_displayed(self) -> None:
        """
        测试用例: 验证轮播图显示
        描述: 检查首页的轮播图是否正确显示
        预期结果: 轮播图可见
        """
        logger.info("测试场景: 验证轮播图显示")
        
        # 验证轮播图可见
        self.assertTrue(
            self.home_page.is_carousel_displayed(),
            "轮播图未显示"
        )
        
        logger.info("测试通过: 验证轮播图显示")
    
    def test_footer_displayed(self) -> None:
        """
        测试用例: 验证页脚显示
        描述: 检查首页的页脚是否正确显示
        预期结果: 页脚可见
        """
        logger.info("测试场景: 验证页脚显示")
        
        # 验证页脚可见
        self.assertTrue(
            self.home_page.is_footer_displayed(),
            "页脚未显示"
        )
        
        logger.info("测试通过: 验证页脚显示")
    
    def test_logo_displayed(self) -> None:
        """
        测试用例: 验证Logo显示
        描述: 检查导航栏中的Logo是否正确显示
        预期结果: Logo可见
        """
        logger.info("测试场景: 验证Logo显示")
        
        # 验证Logo可见
        self.assertTrue(
            self.home_page.is_visible(self.home_page._LOCATOR_NAV_LOGO),
            "Logo未显示"
        )
        
        logger.info("测试通过: 验证Logo显示")
    
    def test_click_logo(self) -> None:
        """
        测试用例: 点击Logo
        描述: 点击导航栏中的Logo
        预期结果: 页面跳转到首页
        """
        logger.info("测试场景: 点击Logo")
        
        # 先导航到其他页面
        self.home_page.click_nav_products()
        self.home_page.wait_for_navigation()
        
        # 点击Logo
        self.home_page.click_logo()
        
        # 等待页面导航完成
        self.home_page.wait_for_navigation()
        
        # 验证页面URL
        current_url = browser_engine.get_current_url()
        self.assertIn(
            "/",
            current_url,
            f"页面未跳转到首页，当前URL: {current_url}"
        )
        
        logger.info("测试通过: 点击Logo")


if __name__ == "__main__":
    # 运行测试用例
    unittest.main(verbosity=2)
