# LanLink v2.3.3 发布说明

> 版本：v2.3.3（versionCode 14）
> 包名：com.manst.lantransfer（覆盖安装可直接保留数据）
> 发布日期：2026-12-18

## 本次重点

v2.3.3 是**依赖升级 + 分发渠道补强**版本，功能与 v2.3.2 一致，无破坏性变更。

## 一、依赖升级

- **Kotlin 2.4.21**（原 2.0.21）、**kotlinx-coroutines 1.11.0**（原 1.9.0）；
- **Apache MINA SSHD 2.20.1**（原 2.14.0）、**BouncyCastle 1.87**（原 1.78.1）、**slf4j 2.0.20**（原 2.0.16）；
- **Apache Commons Net 3.13.0**（原 3.11.1）、**MockFtpServer 3.2.0**（原 3.1.0，仅测试）；
- 兼容处理：排除 BouncyCastle 1.87 重名 META-INF 元数据；FTP SIZE 测试兼容 MockFtpServer 3.2 的新实现。

## 二、新增：自建 F-Droid 仓库（保留开发者签名）

在 GitHub Pages 上提供可直接添加到 F-Droid 客户端的仓库：

```
https://likebe1-1.github.io/lan-transfer-android/fdroid/repo
```

- 仓库中分发的是 **fdroid flavor**（关闭应用内更新、无安装权限），由 F-Droid 客户端负责更新；
- 仓库签名指纹将在仓库页面与 README 公布，添加时请核对；
- 应用 APK 仍由开发者密钥（CN=LanTransfer）签名，与官网/GitHub/Gitee 版本可直接互相覆盖安装；
- 无需第三方审核，后续版本随 GitHub Release 同步更新仓库。

## 三、全新应用图标

- 更换为全新图标：**两台设备轮廓 + 双向箭头**（局域网直传），蓝白配色，适配自适应图标（含单色图标）；
- 同步更新：启动器图标、应用内图标、商店图标（fastlane）、自建 F-Droid 仓库图标、官网 logo 与宣传图。

## 四、升级说明

- 直接覆盖安装，无需卸载，配置与历史记录保留；
- 应用内更新：App 右上角「检查更新」；
- F-Droid 用户：在客户端添加上述仓库地址后即可安装/更新。

## 校验

- 签名证书：CN=LanTransfer（SHA-256 928480fb…d56564）；
- 更新清单 Ed25519 签名；APK 下载后校验 size / SHA-256 / 签名 / versionCode。
