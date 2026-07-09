#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主运行入口模块
功能描述: 框架的主执行入口，提供命令行接口运行测试用例
作者: Playwright Framework
版本: 1.0.0
"""

import os
import sys
import argparse
import unittest
import time
from typing import List, Optional

from settings import PROJECT_ROOT, DIRS
from config import test_config
from utils.logger import logger
from utils.time_utils import get_current_time, format_duration
from report import HTMLReportGenerator, TestSuiteResult, TestResult


def run_tests(test_names: Optional[List[str]] = None, report_path: Optional[str] = None) -> int:
    """
    运行测试用例
    参数:
        test_names: 要运行的测试用例名称列表，如果为None则运行所有测试
        report_path: 报告保存路径，如果为None则自动生成
    返回: 失败的测试用例数量
    """
    logger.info("========== 开始执行测试 ==========")
    start_time = time.time()
    
    # 创建测试加载器
    loader = unittest.TestLoader()
    
    # 创建测试运行器（使用自定义运行器收集结果）
    suite = unittest.TestSuite()
    
    # 收集测试用例
    if test_names:
        # 运行指定的测试用例
        for test_name in test_names:
            try:
                # 尝试按测试类名加载
                test_class = loader.loadTestsFromName(test_name)
                suite.addTests(test_class)
                logger.info(f"已添加测试用例: {test_name}")
            except Exception as e:
                logger.warning(f"未能加载测试用例[{test_name}]: {str(e)}")
    else:
        # 运行所有测试用例
        test_dir = DIRS["tests"]
        
        # 发现所有测试文件
        discover = loader.discover(test_dir, pattern="test_*.py")
        suite.addTests(discover)
        
        logger.info(f"已发现 {suite.countTestCases()} 个测试用例")
    
    # 执行测试并收集结果
    results = []
    total_tests = suite.countTestCases()
    passed_count = 0
    failed_count = 0
    skipped_count = 0
    
    # 创建报告生成器
    report_generator = HTMLReportGenerator()
    
    # 按测试类分组执行
    for test_class in suite:
        class_name = test_class.__class__.__name__
        if hasattr(test_class, '__iter__'):
            # 这是一个测试套件（TestSuite）
            for test_method in test_class:
                test_case_name = f"{test_method.__class__.__name__}.{test_method._testMethodName}"
                result = run_single_test(test_method)
                results.append(result)
                
                if result.status == "passed":
                    passed_count += 1
                elif result.status == "failed":
                    failed_count += 1
                elif result.status == "skipped":
                    skipped_count += 1
    
    # 整理测试结果到报告
    suite_result = TestSuiteResult("自动化测试套件")
    suite_result.start_time = start_time
    suite_result.end_time = time.time()
    suite_result.total_duration = suite_result.end_time - suite_result.start_time
    
    for result in results:
        suite_result.add_test_result(result)
    
    report_generator.add_test_suite(suite_result)
    
    # 生成并保存报告
    report_file = report_generator.save(report_path)
    if report_file:
        logger.info(f"测试报告已生成: {report_file}")
    
    # 输出测试摘要
    end_time = time.time()
    duration = end_time - start_time
    
    logger.info("========== 测试执行完成 ==========")
    logger.info(f"总用例数: {total_tests}")
    logger.info(f"通过: {passed_count}")
    logger.info(f"失败: {failed_count}")
    logger.info(f"跳过: {skipped_count}")
    logger.info(f"总耗时: {format_duration(duration)}")
    
    if failed_count > 0:
        logger.error(f"测试失败，共有 {failed_count} 个测试用例未通过")
    
    return failed_count


def run_single_test(test_case: unittest.TestCase) -> TestResult:
    """
    运行单个测试用例
    参数:
        test_case: 测试用例对象
    返回: 测试结果对象
    """
    test_name = f"{test_case.__class__.__name__}.{test_case._testMethodName}"
    result = TestResult(test_name)
    result.set_test_class(test_case.__class__.__name__)
    
    logger.info(f"正在执行测试: {test_name}")
    
    result.start()
    
    try:
        # 执行测试用例的setUp
        if hasattr(test_case, 'setUp'):
            test_case.setUp()
        
        # 执行测试方法
        test_case.run()
        
        # 执行测试用例的tearDown
        if hasattr(test_case, 'tearDown'):
            test_case.tearDown()
        
        result.complete("passed")
        logger.info(f"测试通过: {test_name}")
        
    except unittest.SkipTest as e:
        result.complete("skipped", str(e))
        logger.info(f"测试跳过: {test_name} - {str(e)}")
        
    except AssertionError as e:
        result.complete("failed", str(e))
        logger.error(f"测试失败: {test_name} - {str(e)}")
        
    except Exception as e:
        result.complete("error", str(e))
        logger.error(f"测试出错: {test_name} - {str(e)}", exc_info=True)
    
    return result


def main():
    """
    主函数
    描述: 解析命令行参数并执行测试
    """
    # 创建参数解析器
    parser = argparse.ArgumentParser(
        description="Playwright自动化测试框架运行入口",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python run.py                          # 运行所有测试用例
  python run.py test_login               # 运行指定测试类
  python run.py test_login.TestLogin     # 运行指定测试类
  python run.py test_login.TestLogin.test_login_success  # 运行指定测试用例
  python run.py -r ./reports/my_report.html  # 生成指定路径的报告
  python run.py -v                       # 启用详细日志
        """
    )
    
    # 添加命令行参数
    parser.add_argument(
        "test_names",
        nargs="*",
        help="要运行的测试用例名称（可选）"
    )
    
    parser.add_argument(
        "-r", "--report",
        dest="report_path",
        default=None,
        help="测试报告保存路径"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="启用详细日志输出"
    )
    
    parser.add_argument(
        "--env",
        dest="environment",
        default="test",
        choices=["dev", "test", "prod"],
        help="设置测试环境"
    )
    
    parser.add_argument(
        "--browser",
        dest="browser",
        default="chromium",
        choices=["chromium", "firefox", "webkit"],
        help="设置浏览器类型"
    )
    
    parser.add_argument(
        "--headless",
        action="store_true",
        help="以无头模式运行浏览器"
    )
    
    # 解析参数
    args = parser.parse_args()
    
    # 设置日志级别
    if args.verbose:
        import logging
        logger.setLevel(logging.DEBUG)
        for handler in logger.handlers:
            handler.setLevel(logging.DEBUG)
    
    # 设置测试环境
    from config import environment_config, browser_config
    environment_config.ENV_TYPE = args.environment
    logger.info(f"测试环境: {environment_config.ENV_TYPE}")
    
    # 设置浏览器类型
    browser_config.BROWSER_TYPE = args.browser
    logger.info(f"浏览器类型: {browser_config.BROWSER_TYPE}")
    
    # 设置无头模式
    browser_config.HEADLESS = args.headless
    logger.info(f"无头模式: {'开启' if browser_config.HEADLESS else '关闭'}")
    
    # 运行测试
    try:
        failed_count = run_tests(args.test_names, args.report_path)
        
        # 根据测试结果设置退出码
        if failed_count > 0:
            sys.exit(1)
        else:
            sys.exit(0)
            
    except KeyboardInterrupt:
        logger.info("测试被用户中断")
        sys.exit(1)
        
    except Exception as e:
        logger.error(f"运行测试时发生错误: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    # 确保当前工作目录为项目根目录
    os.chdir(PROJECT_ROOT)
    
    # 执行主函数
    main()
