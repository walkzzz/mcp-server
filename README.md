# Free API Finder MCP

这个项目是一个多能力提供者（MCP），用于聚合来自多个来源的免费API并提供智能搜索功能。

## 项目结构

- `app/`: 主应用程序代码
  - `api/`: API端点
  - `db/`: 数据库模型和连接
  - `crawler/`: 数据收集模块
  - `services/`: 业务逻辑
  - `utils/`: 工具函数
  - `middleware/`: 中间件
  - `exceptions/`: 异常处理
  - `scheduler/`: 定时任务
  - `cache/`: 缓存模块
  - `clients/`: API客户端
  - `cli/`: 命令行接口
- `mcp/`: MCP特定实现
- `configs/`: 配置文件
- `tests/`: 测试用例
- `scripts/`: 部署和工具脚本
- `logs/`: 日志文件
- `data/`: 数据存储
- `docs/`: 文档

## 开始使用

1. 安装依赖: `pip install -r requirements.txt`
2. 初始化数据库: `python -m scripts.init_db`
3. 运行应用程序: `python -m scripts.start_server`

## Docker部署

1. 构建镜像: `docker build -t free-api-finder .`
2. 运行容器: `docker run -p 8000:8000 free-api-finder`

## 命令行工具

项目包含一个命令行工具，可用于手动触发爬虫和查看统计信息:

- 爬取API: `make crawl`
- 查看统计: `make stats`

你也可以直接运行:

- `python -m app.cli crawl`
- `python -m app.cli stats`

## 许可证

本项目采用MIT许可证。