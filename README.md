# Lilishop 管理端登录自动化测试

**管理端采用 Page Object（PO）模式。

## 项目结构

```text
lilishop/
├── config.py                 # 登录网址、账号、密码
├── tools.py                  # Chrome 浏览器驱动管理
├── lx/
│   ├── __init__.py
│   └── page_login.py         # 登录页面元素及操作
├── script/
│   ├── __init__.py
│   └── test_01_login.py      # 唯一登录测试用例
└── pytest.ini                # pytest 配置
```

## 环境要求

- Python 3.10+
- Google Chrome
- selenium
- pytest

安装依赖：

```powershell
pip install selenium pytest
```

## 运行测试

在项目根目录执行：

```powershell
pytest .\script\test_01_login.py -v -s
```

首次运行时 Selenium Manager 会自动匹配并管理 ChromeDriver，需保持网络可用。

## 修改测试账号

默认使用配置文件中的测试账号。也可以通过环境变量覆盖：

```powershell
$env:LILISHOP_USERNAME="你的账号"
$env:LILISHOP_PASSWORD="你的密码"
$env:LILISHOP_LOGIN_URL="https://admin-b2b2c.pickmall.cn"
pytest .\script\test_01_login.py -v -s
```

