# Lilishop 后台 UI 自动化测试框架

技术栈：Python + Selenium 4 + Pytest + Page Object。

## 项目结构

```text
lilishop/
├── config.py
├── tools.py
├── base_page.py
├── conftest.py
├── pytest.ini
├── page/                 # 页面对象层
│   ├── page_login.py
│   ├── page_home.py
│   ├── page_member.py
│   ├── page_product.py
│   ├── page_order.py
│   ├── page_operation.py
│   ├── page_statistics.py
│   ├── page_setting.py
│   └── page_log.py
└── script/               # 测试用例层
    ├── test_login.py
    ├── test_login_fail.py
    └── test_*.py
```

## 安装

```bash
pip install -r requirements.txt
```

## PowerShell 配置账号

```powershell
$env:LILISHOP_USERNAME="你的测试账号"
$env:LILISHOP_PASSWORD="你的测试密码"
$env:LILISHOP_BASE_URL="https://admin-b2b2c.pickmall.cn"
```

## 运行

```bash
# 登录成功 + 退出登录
pytest -v -s script/test_login.py

# 登录失败场景
pytest -v -s script/test_login_fail.py

# 全部用例
pytest -v -s
```

点击登录后如出现滑块，程序等待人工拖动；验证层消失后继续断言，不会自动绕过验证码。

业务模块文件目前为待开发占位文件，需要根据 Excel 用例逐条补充页面定位器、操作步骤和断言。
