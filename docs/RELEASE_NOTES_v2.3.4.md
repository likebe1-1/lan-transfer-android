# LanLink v2.3.4 发布说明

> 版本：v2.3.4（versionCode 15）
> 包名：com.manst.lantransfer（覆盖安装可直接保留数据）
> 发布日期：2026-12-19

> ⚠️ **更新方式提示**：**如果下载此安装包，无法安全地取得更新，建议使用 F-Droid 安装。**
> F-Droid 客户端可校验仓库签名并自动提示更新；直接下载的 APK 虽保留应用内更新（HTTPS + Ed25519 清单签名 + APK 校验），
> 但仍建议优先添加本项目的自建 F-Droid 仓库，由 F-Droid 客户端负责安装与更新。
>
> 自建仓库地址：`https://likebe1-1.github.io/lan-transfer-android/fdroid/repo`
> 仓库签名指纹（SHA-256）：`B8:A8:84:B9:A4:36:2F:89:31:80:3D:AA:66:51:63:8E:CD:F4:4C:5F:46:0F:3B:9F:AF:14:A2:A6:7D:3B:72:93`
> 添加步骤见：https://likebe1-1.github.io/lan-transfer-android/fdroid/index.html

## 本次更新

### 图标换新：浅蓝底 + 双设备双向箭头

- 背景改为**浅蓝渐变**（清爽、在文件传输分类里辨识度更高）；
- 图形：左侧深蓝设备、右侧亮蓝设备，中间双向箭头，表达「局域网两台设备直传」；
- 同步更新：启动器自适应图标（含单色图标）、商店 512 图标、fastlane 图标、自建 F-Droid 仓库图标、官网 logo 与宣传图。

### 其它

- 功能与 v2.3.3 一致（依赖升级、自建 F-Droid 仓库），无破坏性变更；
- 直接覆盖安装即可，无需卸载。

## 校验

- 签名证书：CN=LanTransfer（SHA-256 928480fb…d56564）；
- 更新清单 Ed25519 签名；APK 下载后校验 size / SHA-256 / 签名 / versionCode。
