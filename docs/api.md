# API文档

## 搜索API

### 搜索端点

- **URL**: `/search`
- **方法**: `GET`
- **描述**: 根据查询词搜索免费API

#### 参数

| 参数名 | 类型 | 必需 | 描述 |
|--------|------|------|------|
| q | string | 是 | 搜索查询词 |
| category | string | 否 | 按类别过滤 |
| limit | integer | 否 | 最大返回结果数 (默认: 20, 最大: 100) |

#### 响应

```json
[
  {
    "id": 1,
    "name": "API名称",
    "description": "API描述",
    "url": "https://api.example.com",
    "category": "类别",
    "added_date": "2023-01-01T00:00:00",
    "last_checked": "2023-01-01T00:00:00"
  }
]
```

## 类别API

### 获取所有类别

- **URL**: `/categories`
- **方法**: `GET`
- **描述**: 获取所有API类别

#### 响应

```json
[
  "类别1",
  "类别2",
  "类别3"
]
```

## 随机API

### 获取随机API

- **URL**: `/random`
- **方法**: `GET`
- **描述**: 获取一个随机的API

#### 响应

```json
{
  "id": 1,
  "name": "API名称",
  "description": "API描述",
  "url": "https://api.example.com",
  "category": "类别",
  "added_date": "2023-01-01T00:00:00",
  "last_checked": "2023-01-01T00:00:00"
}
```