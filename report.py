#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试报告生成模块
功能描述: 生成HTML格式的测试报告
作者: Playwright Framework
版本: 1.0.0
"""

import os
import time
from typing import List, Dict, Any, Optional
from datetime import datetime

from config import report_config
from settings import DIRS
from utils.time_utils import get_current_time, format_duration


class TestResult:
    """
    测试结果类
    描述: 封装单个测试用例的执行结果
    """
    
    def __init__(self, test_name: str):
        """
        初始化测试结果
        参数:
            test_name: 测试用例名称
        """
        self.test_name: str = test_name
        self.status: str = "pending"
        self.start_time: float = 0.0
        self.end_time: float = 0.0
        self.duration: float = 0.0
        self.error_message: str = ""
        self.screenshot_path: str = ""
        self.test_class: str = ""
    
    def start(self) -> None:
        """
        标记测试开始
        """
        self.start_time = time.time()
        self.status = "running"
    
    def complete(self, status: str = "passed", error_message: str = "") -> None:
        """
        标记测试完成
        参数:
            status: 测试状态，可选值: passed, failed, skipped, error
            error_message: 错误消息（如果测试失败）
        """
        self.end_time = time.time()
        self.duration = self.end_time - self.start_time
        self.status = status
        self.error_message = error_message
    
    def set_screenshot(self, path: str) -> None:
        """
        设置截图路径
        参数:
            path: 截图文件路径
        """
        self.screenshot_path = path
    
    def set_test_class(self, class_name: str) -> None:
        """
        设置测试类名称
        参数:
            class_name: 测试类名称
        """
        self.test_class = class_name
    
    def to_dict(self) -> Dict[str, Any]:
        """
        转换为字典
        返回: 测试结果字典
        """
        return {
            "test_name": self.test_name,
            "test_class": self.test_class,
            "status": self.status,
            "duration": self.duration,
            "duration_formatted": format_duration(self.duration),
            "error_message": self.error_message,
            "screenshot_path": self.screenshot_path,
        }


class TestSuiteResult:
    """
    测试套件结果类
    描述: 封装整个测试套件的执行结果
    """
    
    def __init__(self, suite_name: str):
        """
        初始化测试套件结果
        参数:
            suite_name: 测试套件名称
        """
        self.suite_name: str = suite_name
        self.test_results: List[TestResult] = []
        self.start_time: float = 0.0
        self.end_time: float = 0.0
        self.total_duration: float = 0.0
    
    def start(self) -> None:
        """
        标记测试套件开始
        """
        self.start_time = time.time()
    
    def complete(self) -> None:
        """
        标记测试套件完成
        """
        self.end_time = time.time()
        self.total_duration = self.end_time - self.start_time
    
    def add_test_result(self, result: TestResult) -> None:
        """
        添加测试结果
        参数:
            result: 测试结果对象
        """
        self.test_results.append(result)
    
    @property
    def total_count(self) -> int:
        """
        获取测试用例总数
        返回: 测试用例总数
        """
        return len(self.test_results)
    
    @property
    def passed_count(self) -> int:
        """
        获取通过的测试用例数
        返回: 通过的测试用例数
        """
        return sum(1 for r in self.test_results if r.status == "passed")
    
    @property
    def failed_count(self) -> int:
        """
        获取失败的测试用例数
        返回: 失败的测试用例数
        """
        return sum(1 for r in self.test_results if r.status == "failed")
    
    @property
    def skipped_count(self) -> int:
        """
        获取跳过的测试用例数
        返回: 跳过的测试用例数
        """
        return sum(1 for r in self.test_results if r.status == "skipped")
    
    @property
    def error_count(self) -> int:
        """
        获取出错的测试用例数
        返回: 出错的测试用例数
        """
        return sum(1 for r in self.test_results if r.status == "error")
    
    @property
    def pass_rate(self) -> float:
        """
        获取通过率
        返回: 通过率（百分比）
        """
        if self.total_count == 0:
            return 0.0
        return (self.passed_count / self.total_count) * 100
    
    def to_dict(self) -> Dict[str, Any]:
        """
        转换为字典
        返回: 测试套件结果字典
        """
        return {
            "suite_name": self.suite_name,
            "total_count": self.total_count,
            "passed_count": self.passed_count,
            "failed_count": self.failed_count,
            "skipped_count": self.skipped_count,
            "error_count": self.error_count,
            "pass_rate": f"{self.pass_rate:.2f}%",
            "total_duration": self.total_duration,
            "total_duration_formatted": format_duration(self.total_duration),
            "test_results": [r.to_dict() for r in self.test_results],
        }


class HTMLReportGenerator:
    """
    HTML报告生成器类
    描述: 生成美观的HTML格式测试报告
    """
    
    def __init__(self):
        """
        初始化报告生成器
        """
        self._test_suites: List[TestSuiteResult] = []
        self._report_title: str = report_config.REPORT_TITLE
        self._report_description: str = report_config.REPORT_DESCRIPTION
    
    def add_test_suite(self, suite_result: TestSuiteResult) -> None:
        """
        添加测试套件结果
        参数:
            suite_result: 测试套件结果对象
        """
        self._test_suites.append(suite_result)
    
    @property
    def overall_total_count(self) -> int:
        """
        获取所有测试用例总数
        返回: 测试用例总数
        """
        return sum(s.total_count for s in self._test_suites)
    
    @property
    def overall_passed_count(self) -> int:
        """
        获取所有通过的测试用例数
        返回: 通过的测试用例数
        """
        return sum(s.passed_count for s in self._test_suites)
    
    @property
    def overall_failed_count(self) -> int:
        """
        获取所有失败的测试用例数
        返回: 失败的测试用例数
        """
        return sum(s.failed_count for s in self._test_suites)
    
    @property
    def overall_skipped_count(self) -> int:
        """
        获取所有跳过的测试用例数
        返回: 跳过的测试用例数
        """
        return sum(s.skipped_count for s in self._test_suites)
    
    @property
    def overall_error_count(self) -> int:
        """
        获取所有出错的测试用例数
        返回: 出错的测试用例数
        """
        return sum(s.error_count for s in self._test_suites)
    
    @property
    def overall_pass_rate(self) -> float:
        """
        获取总体通过率
        返回: 通过率（百分比）
        """
        if self.overall_total_count == 0:
            return 0.0
        return (self.overall_passed_count / self.overall_total_count) * 100
    
    @property
    def overall_duration(self) -> float:
        """
        获取总耗时
        返回: 总耗时（秒）
        """
        return sum(s.total_duration for s in self._test_suites)
    
    def _generate_summary_section(self) -> str:
        """
        生成摘要部分HTML
        返回: 摘要部分HTML字符串
        """
        pass_rate = self.overall_pass_rate
        status_color = "#28a745" if pass_rate == 100 else "#dc3545" if pass_rate == 0 else "#ffc107"
        
        summary_html = f"""
        <div class="summary-section">
            <h2>测试摘要</h2>
            <div class="summary-cards">
                <div class="summary-card total">
                    <div class="card-icon">📊</div>
                    <div class="card-value">{self.overall_total_count}</div>
                    <div class="card-label">总用例数</div>
                </div>
                <div class="summary-card passed">
                    <div class="card-icon">✅</div>
                    <div class="card-value">{self.overall_passed_count}</div>
                    <div class="card-label">通过</div>
                </div>
                <div class="summary-card failed">
                    <div class="card-icon">❌</div>
                    <div class="card-value">{self.overall_failed_count}</div>
                    <div class="card-label">失败</div>
                </div>
                <div class="summary-card skipped">
                    <div class="card-icon">⏭️</div>
                    <div class="card-value">{self.overall_skipped_count}</div>
                    <div class="card-label">跳过</div>
                </div>
                <div class="summary-card error">
                    <div class="card-icon">⚠️</div>
                    <div class="card-value">{self.overall_error_count}</div>
                    <div class="card-label">错误</div>
                </div>
                <div class="summary-card pass-rate" style="background: linear-gradient(135deg, {status_color}22, {status_color}44);">
                    <div class="card-icon">📈</div>
                    <div class="card-value" style="color: {status_color};">{pass_rate:.2f}%</div>
                    <div class="card-label">通过率</div>
                </div>
            </div>
            <div class="summary-info">
                <div class="info-item">
                    <span class="info-label">总耗时:</span>
                    <span class="info-value">{format_duration(self.overall_duration)}</span>
                </div>
                <div class="info-item">
                    <span class="info-label">执行时间:</span>
                    <span class="info-value">{get_current_time()}</span>
                </div>
            </div>
        </div>
        """
        return summary_html
    
    def _generate_test_suite_section(self, suite: TestSuiteResult) -> str:
        """
        生成测试套件部分HTML
        参数:
            suite: 测试套件结果对象
        返回: 测试套件部分HTML字符串
        """
        suite_html = f"""
        <div class="test-suite-section">
            <div class="suite-header">
                <h3>{suite.suite_name}</h3>
                <div class="suite-stats">
                    <span class="stat passed">{suite.passed_count} 通过</span>
                    <span class="stat failed">{suite.failed_count} 失败</span>
                    <span class="stat duration">耗时: {format_duration(suite.total_duration)}</span>
                </div>
            </div>
            <div class="test-cases">
        """
        
        for test in suite.test_results:
            status_class = f"status-{test.status}"
            status_icon = {
                "passed": "✅",
                "failed": "❌",
                "skipped": "⏭️",
                "error": "⚠️"
            }.get(test.status, "❓")
            
            screenshot_html = ""
            if test.screenshot_path and report_config.INCLUDE_SCREENSHOT_IN_REPORT:
                screenshot_name = os.path.basename(test.screenshot_path)
                screenshot_html = f"""
                <div class="screenshot-container">
                    <img src="../screenshots/{screenshot_name}" alt="截图" class="screenshot">
                </div>
                """
            
            error_html = ""
            if test.error_message:
                error_html = f"""
                <div class="error-message">
                    <pre>{test.error_message}</pre>
                </div>
                """
            
            suite_html += f"""
                <div class="test-case {status_class}">
                    <div class="test-header">
                        <span class="test-status">{status_icon}</span>
                        <span class="test-name">{test.test_name}</span>
                        <span class="test-duration">{format_duration(test.duration)}</span>
                    </div>
                    {error_html}
                    {screenshot_html}
                </div>
            """
        
        suite_html += """
            </div>
        </div>
        """
        
        return suite_html
    
    def _generate_styles(self) -> str:
        """
        生成CSS样式
        返回: CSS样式字符串
        """
        styles = """
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f5f7fa;
                color: #333;
                line-height: 1.6;
            }
            
            .report-container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
            }
            
            .report-header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 12px;
                margin-bottom: 20px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            }
            
            .report-header h1 {
                font-size: 28px;
                margin-bottom: 10px;
            }
            
            .report-header p {
                opacity: 0.9;
                font-size: 14px;
            }
            
            .summary-section {
                background: white;
                padding: 25px;
                border-radius: 12px;
                margin-bottom: 20px;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
            }
            
            .summary-section h2 {
                font-size: 20px;
                margin-bottom: 20px;
                color: #2c3e50;
            }
            
            .summary-cards {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
                gap: 15px;
                margin-bottom: 20px;
            }
            
            .summary-card {
                background: #f8f9fa;
                padding: 20px;
                border-radius: 8px;
                text-align: center;
                transition: transform 0.2s;
            }
            
            .summary-card:hover {
                transform: translateY(-2px);
            }
            
            .card-icon {
                font-size: 28px;
                margin-bottom: 8px;
            }
            
            .card-value {
                font-size: 24px;
                font-weight: bold;
                color: #2c3e50;
            }
            
            .card-label {
                font-size: 12px;
                color: #6c757d;
            }
            
            .summary-card.passed .card-value { color: #28a745; }
            .summary-card.failed .card-value { color: #dc3545; }
            .summary-card.skipped .card-value { color: #ffc107; }
            .summary-card.error .card-value { color: #fd7e14; }
            
            .summary-info {
                display: flex;
                gap: 30px;
                padding-top: 15px;
                border-top: 1px solid #eee;
            }
            
            .info-item {
                display: flex;
                gap: 10px;
            }
            
            .info-label {
                color: #6c757d;
                font-weight: 500;
            }
            
            .info-value {
                color: #2c3e50;
                font-weight: 600;
            }
            
            .test-suite-section {
                background: white;
                padding: 25px;
                border-radius: 12px;
                margin-bottom: 20px;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
            }
            
            .suite-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 20px;
                padding-bottom: 15px;
                border-bottom: 2px solid #eee;
            }
            
            .suite-header h3 {
                font-size: 18px;
                color: #2c3e50;
            }
            
            .suite-stats {
                display: flex;
                gap: 15px;
            }
            
            .stat {
                font-size: 14px;
                padding: 5px 12px;
                border-radius: 20px;
                font-weight: 500;
            }
            
            .stat.passed {
                background: #d4edda;
                color: #155724;
            }
            
            .stat.failed {
                background: #f8d7da;
                color: #721c24;
            }
            
            .stat.duration {
                background: #e2e3e5;
                color: #383d41;
            }
            
            .test-case {
                margin-bottom: 15px;
                padding: 15px;
                border-radius: 8px;
                background: #f8f9fa;
                border-left: 4px solid #6c757d;
            }
            
            .test-case.status-passed {
                border-left-color: #28a745;
                background: #f0fff4;
            }
            
            .test-case.status-failed {
                border-left-color: #dc3545;
                background: #fff5f5;
            }
            
            .test-case.status-skipped {
                border-left-color: #ffc107;
                background: #fffdf0;
            }
            
            .test-case.status-error {
                border-left-color: #fd7e14;
                background: #fffaf0;
            }
            
            .test-header {
                display: flex;
                align-items: center;
                gap: 10px;
            }
            
            .test-status {
                font-size: 16px;
            }
            
            .test-name {
                flex: 1;
                font-weight: 600;
                color: #2c3e50;
            }
            
            .test-duration {
                font-size: 12px;
                color: #6c757d;
                font-weight: 500;
            }
            
            .error-message {
                margin-top: 12px;
                padding: 12px;
                background: #fff;
                border-radius: 6px;
                border: 1px solid #f5c6cb;
                overflow-x: auto;
            }
            
            .error-message pre {
                font-size: 13px;
                color: #721c24;
                white-space: pre-wrap;
                word-break: break-all;
            }
            
            .screenshot-container {
                margin-top: 12px;
                border-radius: 6px;
                overflow: hidden;
                border: 1px solid #eee;
            }
            
            .screenshot {
                max-width: 100%;
                height: auto;
                display: block;
            }
            
            .report-footer {
                text-align: center;
                padding: 20px;
                color: #6c757d;
                font-size: 13px;
            }
            
            @media (max-width: 768px) {
                .summary-cards {
                    grid-template-columns: repeat(3, 1fr);
                }
                
                .suite-header {
                    flex-direction: column;
                    gap: 10px;
                    align-items: flex-start;
                }
                
                .summary-info {
                    flex-direction: column;
                    gap: 10px;
                }
            }
        </style>
        """
        return styles
    
    def generate(self) -> str:
        """
        生成完整的HTML报告
        返回: HTML报告字符串
        """
        html = f"""
        <!DOCTYPE html>
        <html lang="zh-CN">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{self._report_title}</title>
            {self._generate_styles()}
        </head>
        <body>
            <div class="report-container">
                <div class="report-header">
                    <h1>{self._report_title}</h1>
                    <p>{self._report_description}</p>
                </div>
                
                {self._generate_summary_section()}
                
                {''.join(self._generate_test_suite_section(s) for s in self._test_suites)}
                
                <div class="report-footer">
                    <p>报告生成时间: {get_current_time()}</p>
                    <p>Powered by Playwright Framework</p>
                </div>
            </div>
        </body>
        </html>
        """
        return html
    
    def save(self, file_path: Optional[str] = None) -> str:
        """
        保存报告到文件
        参数:
            file_path: 报告文件路径，如果为None则自动生成
        返回: 保存的文件路径
        """
        if not report_config.GENERATE_HTML_REPORT:
            return ""
        
        # 确保报告目录存在
        os.makedirs(DIRS["reports"], exist_ok=True)
        
        # 生成报告文件名
        if file_path is None:
            timestamp = get_current_time("%Y%m%d_%H%M%S")
            file_path = os.path.join(
                DIRS["reports"],
                f"{report_config.REPORT_FILE_PREFIX}_{timestamp}.html"
            )
        
        # 生成报告内容
        report_content = self.generate()
        
        # 保存报告
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(report_content)
        
        return file_path


# 创建全局报告生成器实例
report_generator = HTMLReportGenerator()
