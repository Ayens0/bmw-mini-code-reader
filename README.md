# VO-配置查询

[简体中文](README.md) | [English](README.en.md)

一款 Windows 64 位离线车辆配置代码查询 APP。支持在程序内切换简体中文和英文，无需安装 Python、无需登录。

## 下载与使用

[下载 Windows 桌面版 ZIP](https://github.com/Ayens0/bmw-mini-code-reader/raw/refs/heads/main/VO-CodeLookup-Windows-x64.zip)

1. 下载并解压 ZIP。
2. 双击 `VO-配置查询.exe`；英文默认入口为 `VO-配置查询_English.exe`。
3. 使用底部“简体中文 / English”下拉框切换语言。
4. 输入三位代码、完整 VO 代码或说明关键词；同一代码的不同解释直接列在结果中。单击记录可查看完整说明，支持复制。
5. APP 内的“GitHub 项目”按钮可打开本仓库。只有主动点击此按钮才会打开浏览器；代码查询本身完全离线。

本项目为 Windows 桌面程序，不能在手机上直接运行。两个 EXE 仅默认语言不同，任意一个都可以切换语言，也可以单独发送给朋友使用。

## 功能与资料

- 不区分品牌的统一代码查询，3,736 个不同三位代码，6,388 条中文说明。
- 同码不同说明保留；搜索 `S205A` 和 `205` 均定位至三位代码。
- 简体中文 / English 界面及说明切换；切换时保留搜索词。
- 分页、完整说明预览、多选复制、Ctrl+F 搜索、Esc 清空。
- 所有条目的资料标记统一显示为“参考资料 / Reference”。该标记不代表全部条目已经原厂认证或人工核验。

资料来源于公开网站收录的英文代码，经过翻译和校准，可能存在翻译偏差。英文优先使用对应原文，63 条补充说明采用机器翻译；内部数据保留来源和翻译记录。同一代码的说明可能涉及不同车型或年份，请结合原始资料核对。

## Windows 安全提示

当前 EXE **没有数字签名**。从互联网下载后，Windows SmartScreen 可能提示“Windows 已保护你的电脑”或“无法识别的应用”；Windows 11 的 Smart App Control 或单位设备策略也可能阻止运行。上传 GitHub、打包为 ZIP 或提供校验值均不能保证消除这些提示。

请核对项目地址和 `SHA256.txt` 中的文件哈希。校验值只用于核对文件完整性，不是数字签名，也不是安全认证。不建议关闭 Windows 安全防护。本程序不请求管理员权限，不需要访问车辆或修改车辆配置。

[Microsoft：SmartScreen 与应用信誉](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)

## 源码与构建

`app.py` 为界面与查询逻辑；`library.json` 为中英文资料库。安装 Python 3 和 `requirements-build.txt` 中的构建依赖后，在 Windows 项目目录运行 `python build.py`。生成文件位于 `dist/`。

`python app.py --self-test` 检查数据与查询逻辑；`python app.py --ui-self-test` 检查标题、资料标记、语言切换和搜索词保留。程序源码运行可用 `python app.py --english` 默认英文。

## 免责声明

本项目只提供查询和阅览服务，因使用本项目造成的设备损坏、数据丢失、保修损坏或其他损失，作者不承担任何责任。BMW、MINI 为各自权利人的商标，本项目与 BMW AG 无任何关联。
