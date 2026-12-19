# LanLink v2.3.4 发布公告

LanLink v2.3.4 已发布：**图标换新（浅蓝底 + 双设备双向箭头）**。

> ⚠️ **更新方式提示**：**如果下载此安装包，无法安全地取得更新，建议使用 F-Droid 安装。**
> F-Droid 客户端可校验仓库签名并自动提示更新；直接下载的 APK 虽保留应用内更新（HTTPS + Ed25519 清单签名 + APK 校验），
> 但仍建议优先添加本项目的自建 F-Droid 仓库，由 F-Droid 客户端负责安装与更新。
>
> 自建仓库地址：`https://likebe1-1.github.io/lan-transfer-android/fdroid/repo`
> 仓库签名指纹（SHA-256）：`B8:A8:84:B9:A4:36:2F:89:31:80:3D:AA:66:51:63:8E:CD:F4:4C:5F:46:0F:3B:9F:AF:14:A2:A6:7D:3B:72:93`
> 添加步骤见：https://likebe1-1.github.io/lan-transfer-android/fdroid/index.html

## 下载

| 平台 | 链接 |
| --- | --- |
| **自建 F-Droid 仓库（推荐）** | https://likebe1-1.github.io/lan-transfer-android/fdroid/index.html |
| GitHub Releases | https://github.com/likebe1-1/lan-transfer-android/releases/tag/v2.3.4 |
| Gitee Releases（国内） | https://gitee.com/likebe1-1/lanlink-android/releases/tag/v2.3.4 |
| 官网下载页 | https://likebe1-1.github.io/lan-transfer-android/downloads.html |

分 ABI 下载：arm64-v8a / armeabi-v7a / universal（不确定就选 universal）。
**F-Droid 用户**：在 F-Droid 客户端「设置 → 仓库 → +」添加上面的自建仓库地址（首次添加请核对仓库签名指纹），即可搜索安装与自动更新。

## 本次更新

**图标换新**
- 浅蓝渐变背景 + 左深蓝 / 右亮蓝两台设备 + 双向箭头；
- 启动器自适应图标（含单色）、商店 512 图标、fastlane 图标、自建 F-Droid 仓库图标、官网 logo 与宣传图全部同步；

**其它**
- 功能与 v2.3.3 一致（Kotlin 2.4.21 / SSHD 2.20.1 / BouncyCastle 1.87 / Commons Net 3.13.0 依赖升级、自建 F-Droid 仓库）；
- 直接覆盖安装，无需卸载，配置与历史记录保留。

## 关于 F-Droid 官方主库

- 本项目**尚未进入 F-Droid 官方主库**（审核周期通常数周且存在不确定性，且主库会用其自有密钥重签，与官网版不能互相覆盖）；
- 在这之前，F-Droid 用户请使用**自建 F-Droid 仓库**（保留开发者签名、可覆盖官网版安装）；
- 再次提醒：**如果直接下载此安装包，无法安全地取得更新，建议使用 F-Droid 安装。**

## 校验

- 签名证书 SHA-256：928480fb42f4962e27c0ad691b205f3cc4492ffee1199420211829dee8d56564；
- 更新清单 Ed25519 签名，下载后校验 size / SHA-256 / 签名 / versionCode。
