# Phone Shop - Django手机售卖商店

一个基于Django的手机在线销售系统，包含产品管理、订单处理、用户认证和权限控制功能。

## 技术栈

- **后端框架**: Django 6.0
- **REST API**: Django REST Framework 3.16
- **数据库**: SQLite (Django默认)
- **前端**: Django Templates + CSS
- **认证**: Django Auth System

## 系统功能

### 用户角色
- **游客**: 浏览产品列表和详情
- **普通用户 (Customers)**: 注册、登录、下单、查看/取消自己的订单
- **员工 (Staff)**: 查看所有订单、编辑订单状态
- **管理员 (Managers/Admin)**: 完全权限，管理产品、客户、订单

### 核心功能
1. **产品管理 (Товар/Tovar)**: 添加、编辑、删除、查看手机产品
2. **客户管理 (Покупатель/Pokupatel)**: 客户信息管理
3. **订单管理 (Заказ/Zakaz)**: 下单、取消、状态更新、删除

## 安装和运行

### 1. 克隆项目
```bash
git clone <repository-url>
cd PhoneShop
```

### 2. 创建虚拟环境
```bash
python -m venv myenv

# Windows
myenv\Scripts\activate

# Linux/Mac
source myenv/bin/activate
```

### 3. 安装依赖
```bash
pip install django djangorestframework
```

### 4. 进入项目目录
```bash
cd phoneshop
```

### 5. 数据库迁移
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. 创建超级用户
```bash
python manage.py createsuperuser
```

### 7. 运行服务器
```bash
python manage.py runserver
```

### 8. 访问应用
- 主页: http://127.0.0.1:8000/
- 管理后台: http://127.0.0.1:8000/admin/
- REST API: http://127.0.0.1:8000/api/

## 测试账号

| 用户名 | 密码 | 角色 |
|--------|------|------|
| admin | admin123 | 超级管理员 |
| manager1 | manager123 | 管理员 |
| staff1 | staff123 | 员工 |
| customer1 | customer123 | 普通用户 |

## API端点

| 端点 | 描述 |
|------|------|
| `/api/products/` | 产品CRUD |
| `/api/customers/` | 客户CRUD |
| `/api/orders/` | 订单CRUD |
| `/api/order-items/` | 订单项CRUD |

## 项目结构

```
phoneshop/
├── manage.py
├── phoneshop/          # 项目配置
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── shop/               # 主应用
│   ├── models.py       # 数据模型
│   ├── views.py        # 视图逻辑
│   ├── api_views.py    # REST API视图
│   ├── serializers.py  # API序列化器
│   ├── forms.py        # 表单定义
│   ├── admin.py        # 管理后台配置
│   └── urls.py         # URL路由
├── templates/          # HTML模板
│   ├── base.html
│   ├── registration/
│   └── shop/
└── static/             # 静态文件
    └── css/style.css
```

## 许可证

MIT License




