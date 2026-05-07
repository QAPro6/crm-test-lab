# CRM 全栈测试工程化实战

基于 Twenty CRM 开源系统，独立搭建完整的测试工程化环境。

## 技术栈

| 类别 | 工具 |
|:---|:---|
| 被测系统 | Twenty CRM (Docker Compose 部署) |
| 接口自动化 | pytest + requests + 并发执行 |
| CI/CD | GitHub Actions (push 触发冒烟, 可迁移到 Jenkins) |
| 报告 | Allure |
| 环境 | Ubuntu 24.04 + Nginx 反向代理 + PostgreSQL + Redis |

## 项目结构

crm-test-lab/
├── tests/
│   ├── api/
│   │   ├── conftest.py          # fixture 全局配置
│   │   ├── test_company_smoke.py    # 冒烟用例
│   │   └── test_company_regression.py  # 回归用例
│   └── common/
│       └── request_client.py    # HTTP 请求封装
├── .github/workflows/
│   └── api-smoke.yml            # CI 流水线配置
├── .gitignore
├── requirements.txt
└── pytest.ini

## 快速开始

### 1. 创建虚拟环境
python -m venv .venv
.venv\Scripts\activate

### 2. 安装依赖
pip install -r requirements.txt

### 3. 配置环境变量
创建 `.env.test` 文件：
BASE_URL=http://121.4.127.27:3000
API_KEY=从管理员处获取

### 4. 运行测试
# 冒烟测试
pytest tests/api/ -m smoke -v

# 回归测试
pytest tests/api/ -m regression -v

# 并发执行
pytest tests/api/ -v -n 2

## 面试准备
详见模拟面试 20 问（文档第 7 章）