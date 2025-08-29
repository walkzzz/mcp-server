# 开发指南

## 环境设置

1. 克隆仓库
2. 创建虚拟环境: `python -m venv venv`
3. 激活虚拟环境:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`
4. 安装依赖: `pip install -r requirements.txt`

## 数据库迁移

使用Alembic进行数据库迁移:

1. 生成迁移脚本: `alembic revision --autogenerate -m "描述"`
2. 应用迁移: `alembic upgrade head`

## 运行测试

执行测试:

1. 运行所有测试: `pytest`
2. 运行特定测试: `pytest tests/test_file.py`

## 代码风格

遵循PEP 8代码风格指南。

## API文档

API文档可通过访问 `/docs` 端点获取。

## 部署

1. 构建Docker镜像
2. 运行Docker容器
3. 配置环境变量