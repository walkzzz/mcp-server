根据你提供的项目计划书和开发文档，我将任务进一步细化为可分配给 AI 编程助手（如 Cursor、GitHub Copilot、Claude Code 等）执行的具体任务清单。任务按照模块划分，适合让 AI 助手独立完成或协作完成。

---

## ✅ AI 编程任务分解清单（可直接投喂给 AI）

### 📦 1. 项目初始化与配置
| 子任务 | AI 任务描述                                        | 输出文件                                             |
| ------ | -------------------------------------------------- | ---------------------------------------------------- |
| 1.1    | 生成 FastAPI 项目骨架                              | `app/main.py`, `app/__init__.py`, `requirements.txt` |
| 1.2    | 配置日志系统（支持日志级别、文件输出、保留30天）   | `app/utils/logger.py`, `logging.yaml`                |
| 1.3    | 创建配置管理模块（支持 `.env` 和 `settings.yaml`） | `app/config.py`, `configs/settings.yaml`             |
| 1.4    | 初始化 SQLite 数据库连接与 Session 管理            | `app/db/database.py`                                 |

---

### 🧱 2. 数据模型与数据库初始化
| 子任务 | AI 任务描述                              | 输出文件                           |
| ------ | ---------------------------------------- | ---------------------------------- |
| 2.1    | 定义 SQLAlchemy 数据模型（含 CORS 枚举） | `app/db/models.py`                 |
| 2.2    | 生成 Alembic 初始化配置与迁移脚本        | `alembic.ini`, `alembic/versions/` |
| 2.3    | 创建数据库初始化脚本                     | `scripts/init_db.py`               |
| 2.4    | 创建数据库备份脚本（每日自动备份）       | `scripts/backup_db.py`             |

---

### 🕷️ 3. 数据采集模块（爬虫）
| 子任务 | AI 任务描述                      | 输出文件                                           |
| ------ | -------------------------------- | -------------------------------------------------- |
| 3.1    | 实现 `aiohttp` 异步采集基类      | `app/crawler/base.py`                              |
| 3.2    | 编写 PublicAPIs 爬虫（含解析器） | `app/crawler/spiders.py`, `app/crawler/parsers.py` |
| 3.3    | 实现 APScheduler 定时任务调度器  | `app/crawler/scheduler.py`                         |
| 3.4    | 配置数据源 YAML 文件（支持扩展） | `configs/sources.yaml`                             |

---

### 🔍 4. 检索服务与缓存
| 子任务 | AI 任务描述                                            | 输出文件                         |
| ------ | ------------------------------------------------------ | -------------------------------- |
| 4.1    | 实现 `/apis/search` 接口（支持关键词、分类、布尔筛选） | `app/api/endpoints/search.py`    |
| 4.2    | 实现 `/apis/categories` 接口                           | `app/api/endpoints/search.py`    |
| 4.3    | 实现 Redis 缓存服务（缓存键策略 + TTL）                | `app/services/cache_service.py`  |
| 4.4    | 实现缓存命中逻辑集成到检索接口                         | `app/services/search_service.py` |

---

### 🧪 5. 测试与验证
| 子任务 | AI 任务描述                                  | 输出文件                                      |
| ------ | -------------------------------------------- | --------------------------------------------- |
| 5.1    | 编写单元测试（覆盖率 ≥ 80%）                 | `tests/unit/test_search.py`, `test_models.py` |
| 5.2    | 编写 API 接口测试（使用 FastAPI TestClient） | `tests/api/test_search.py`                    |
| 5.3    | 编写 Locust 性能测试脚本（100 RPS）          | `tests/performance/locustfile.py`             |
| 5.4    | 创建 pytest 配置文件                         | `pytest.ini`, `tests/conftest.py`             |

---

### 🧰 6. 状态检测与监控
| 子任务 | AI 任务描述                                               | 输出文件                         |
| ------ | --------------------------------------------------------- | -------------------------------- |
| 6.1    | 实现 API 可用性检测脚本（模拟 GET 请求）                  | `app/services/status_service.py` |
| 6.2    | 实现 `/health` 健康检查接口                               | `app/api/endpoints/health.py`    |
| 6.3    | 实现 Prometheus metrics 接口 `/metrics`                   | `app/api/endpoints/metrics.py`   |
| 6.4    | 实现日志切割与保留策略（使用 `TimedRotatingFileHandler`） | `app/utils/logger.py`            |

---

### 🧰 7. MCP 封装与部署
| 子任务 | AI 任务描述                                      | 输出文件                                                     |
| ------ | ------------------------------------------------ | ------------------------------------------------------------ |
| 7.1    | 使用 `fastapi-mcp` 封装 MCP 元数据               | `mcp/metadata.py`, `mcp/mcp_config.yaml`                     |
| 7.2    | 编写 Dockerfile（多阶段构建）                    | `Dockerfile`                                                 |
| 7.3    | 编写 docker-compose.yml（含 Redis）              | `docker-compose.yml`                                         |
| 7.4    | 编写 GitHub Actions CI 流水线（测试 + 构建镜像） | `.github/workflows/ci.yml`                                   |
| 7.5    | 编写 Kubernetes 部署 YAML                        | `k8s/deployment.yaml`, `k8s/service.yaml`, `k8s/configmap.yaml` |

---

### 📚 8. 文档与交付
| 子任务 | AI 任务描述                            | 输出文件         |
| ------ | -------------------------------------- | ---------------- |
| 8.1    | 自动生成 Swagger/OpenAPI 文档          | 访问 `/docs`     |
| 8.2    | 编写 README.md（含快速启动、部署说明） | `README.md`      |
| 8.3    | 编写 CHANGELOG.md（模板）              | `CHANGELOG.md`   |
| 8.4    | 编写部署手册（K8s 部署说明）           | `docs/DEPLOY.md` |

---

## 🧠 AI 编程提示模板（可复制给 AI 助手）

> 你可以将以下提示直接投喂给 AI 编程助手：

```text
你是一名高级 Python 后端工程师，熟悉 FastAPI、SQLAlchemy、aiohttp、Redis、Docker。

任务：请根据以下任务描述生成完整代码，并确保：
- 使用异步编程（async/await）
- 遵循 PEP8 规范
- 包含类型注解
- 添加必要的错误处理与日志
- 输出完整文件路径与内容

任务描述：<粘贴上述子任务描述>
```

---

## ✅ 示例：如何投喂 AI 完成子任务 4.1

```text
你是一名高级 Python 后端工程师，熟悉 FastAPI、SQLAlchemy、Redis。

任务：请实现 `/apis/search` 接口，支持以下查询参数：
- keyword（可选，模糊匹配 name 和 description）
- category（可选，精确匹配）
- needs_key（可选，布尔值）
- is_available（可选，布尔值）

要求：
- 使用 FastAPI
- 支持分页（page, limit）
- 使用 SQLAlchemy 查询
- 支持 Redis 缓存（缓存 key 为 search:{params_hash}，TTL 1小时）
- 返回格式为 JSON，字段包括 total, items, page, limit

输出文件：app/api/endpoints/search.py
```

---

如需我帮你生成其中任意任务的完整代码或模板，请直接告诉我任务编号（如“3.2”或“4.1”），我可以立即为你生成。