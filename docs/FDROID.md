## 分发渠道总览

| 渠道 | 状态 | 签名 | 更新方式 | 材料 |
| --- | --- | --- | --- | --- |
| GitHub Releases | ✅ 已发 v2.3.1 | 自己 | 应用内更新 | — |
| Gitee Releases | ✅ 已同步 | 自己 | 应用内更新 / 站内下载 | `docs/gitee/` |
| 官网 + 下载页（GitHub Pages） | ✅ 在线 | 自己 | 镜像自动回落 | `docs/index.html`、`docs/downloads.html` |
| 蓝奏云 | ✅ 已配密码 | 自己 | 手动 | 官网 FAQ |
| **IzzyOnDroid** | ❌ **已拒（#939，AI 政策）** | 自己 | — | `docs/fdroid/izzy-issue-form.md`（记录） |
| **自建 F-Droid 仓库** | ✅ **已上线** | 自己 | F-Droid 客户端 | `docs/fdroid/repo/`、`scripts/fdroid_repo.py` |
| **F-Droid 主库** | 📝 材料已备，待提交 MR（可选） | F-Droid 密钥（或 RB） | F-Droid 客户端 | `docs/fdroid/com.manst.lantransfer.yml` |
| **酷安** | 📝 材料已备，待发布 | 自己 | 应用内更新（用 github flavor） | `docs/distribution/coolapk.md` |
| **Aptoide** | 📝 材料已备，待上传 | 自己 | Aptoide Uploader / 应用内更新 | `docs/distribution/aptoide.md` |
| 自建 F-Droid 仓库 | 可选，未做 | 自己 | fdroidserver index | — |
| Google Play / 国内五大商店 | 未做（需实名/备案/审核） | 平台重签 | 平台内更新 | — |

**通用素材**

- 图标 512：`build/icons/render/store_512.png`（同时复制到 `fastlane/.../images/icon.png`）
- 截图：`docs/screenshots/01..16`
- 宣传图 1280×720：`docs/distribution/feature_graphic.png`（中文）、`feature_graphic_en.png`（英文）
- 商店描述文案：F-Droid 见本文档；酷安见 `docs/distribution/coolapk.md`；Aptoide 见 `docs/distribution/aptoide.md`

# 上架 F-Droid / IzzyOnDroid

## 更新方式说明（重要）

| 安装来源 | 更新方式 |
| --- | --- |
| F-Droid / IzzyOnDroid | **由 F-Droid 客户端更新**（fdroid flavor 已关闭应用内更新） |
| GitHub / Gitee / 官网 / 蓝奏云 | **应用内更新**（github flavor 保留）+ 也可手动下载 |
| 从商店版切到官网版（或反向） | 两者同签名（izzy/官网）可直接覆盖安装；**F-Droid 主库版为其密钥重签，需卸载重装** |

> F-Droid 元数据描述与 Fastlane 描述均已写明：“本版本通过 F-Droid 客户端更新；如需应用内更新，请从 GitHub/Gitee 下载。”

## 渠道与更新方式

| 渠道 | flavor | 应用内更新 | 签名 | 覆盖安装 |
| --- | --- | --- | --- | --- |
| 官网 / GitHub Release / 蓝奏云 | `github` | 保留 | 自己的 keystore | 基准 |
| IzzyOnDroid | `fdroid` | 关闭（商店负责） | **自己的 keystore** | 可与官网版互相覆盖 |
| F-Droid 主库 | `fdroid` | 关闭（商店负责） | F-Droid 密钥 | **不能**与官网版互相覆盖 |

已实测的兼容性事实：

- 两个 flavor 的 `applicationId`（`com.manst.lantransfer`）、`versionCode`、`versionName` **完全一致**；
- 两 flavor 的 release 包均由同一 keystore 签名（证书 SHA-256 `928480fb…`），因此 github 版与 fdroid 版可互相覆盖安装；
- `fdroid` flavor 移除了 `REQUEST_INSTALL_PACKAGES`，并设置 `BuildConfig.IN_APP_UPDATES=false`。

## 构建

```bash
./gradlew :app:assembleGithubRelease   # 官网 / GitHub Release，保留应用内更新
./gradlew :app:assembleFdroidRelease   # 商店分发，关闭自更新、无安装权限
```

产物：`app/build/outputs/apk/<flavor>/release/`。发布脚本 `scripts/release.py` 已指向 github flavor。

## IzzyOnDroid 提交材料（v2.3.1，已构建）

| 项 | 值 |
| --- | --- |
| 提交入口 | https://codeberg.org/IzzyOnDroid/repodata/issues （New issue，标题 `[App Inclusion] LanLink`） |
| 商店分发 APK | `build/izzy-assets/LanLink-v2.3.1-fdroid-universal.apk`（fdroid flavor，universal） |
| 大小 | 11,169,966 字节（约 10.7 MiB，< izzy 的 30 MB 上限） |
| SHA-256 | `7a54f2d6cc9332a62c8f2362e96b1eeca16a3cc23a20e4e6794c3d02a2c9583c` |
| package / 版本 | `com.manst.lantransfer` / versionCode 12 / 2.3.1 |
| 签名 | `CN=LanTransfer`，证书 SHA-256 `928480fb…d56564`（与官网版同一密钥 → 可互相覆盖安装） |
| 权限 | **不含** `REQUEST_INSTALL_PACKAGES`（已移除），无自更新 |

> 该 APK 需要上传到某个公开位置供 izzy 审核附加/下载（izzy 通常要求开发者把 APK 挂在 Release 上）。
> 方案：在 v2.3.1 Release 里**追加**一个资产 `LanLink-v2.3.1-fdroid-universal.apk`（不影响现有 github 版资产与 update.json）。

## 自建 F-Droid 仓库（已上线）

**仓库地址**：`https://likebe1-1.github.io/lan-transfer-android/fdroid/repo`
**仓库签名指纹（SHA-256）**：`B8:A8:84:B9:A4:36:2F:89:31:80:3D:AA:66:51:63:8E:CD:F4:4C:5F:46:0F:3B:9F:AF:14:A2:A6:7D:3B:72:93`

### 工作原理

- 使用官方 `fdroidserver` 生成标准 F-Droid 索引（`index-v1.jar` / `index-v2.json` / `entry.json`），索引由**独立的仓库签名密钥**签名；
- 索引中的 APK 是 **fdroid flavor**（关闭应用内更新、移除 `REQUEST_INSTALL_PACKAGES`），仍由开发者发布密钥（CN=LanTransfer）签名；
- 站点文件托管在 GitHub Pages 的 `docs/fdroid/repo/`，用户添加仓库地址后由 F-Droid 客户端拉取索引与 APK；
- 仓库只保留最新版本 APK；旧版本用户不受影响。

### 用户添加步骤

1. F-Droid 客户端 → 设置 → 仓库 → +；
2. 粘贴仓库地址；首次会显示仓库签名指纹，核对与上方一致；
3. 返回首页下拉刷新，搜索 LanLink 安装；之后客户端提示更新。

页面：`docs/fdroid/index.html`（线上 https://likebe1-1.github.io/lan-transfer-android/fdroid/index.html）。

### 发版后刷新仓库

```bash
# 1) 构建 fdroid flavor（若已有最新 release 产物可跳过）
cmd /c "scripts\\gw.cmd" :app:assembleFdroidRelease --console=plain
# 2) 刷新索引并同步到 docs/fdroid/repo
python scripts/fdroid_repo.py
# 3) 提交推送
git add docs/fdroid/repo && git commit -m "chore(fdroid): 刷新仓库到 vX.Y.Z" && git push
```

也可 `python scripts/fdroid_repo.py --build` 一步完成构建 + 刷新。

### 密钥与备份（重要）

| 文件 | 位置 | 说明 |
| --- | --- | --- |
| 仓库签名密钥 | `~/.lanlink/fdroid-repo-keystore.p12`（别名 `repokey`，PKCS12） | **丢失后已添加仓库的用户将无法再收到更新**，请与发布密钥一起离线备份 |
| 密钥口令 | `~/.lanlink/fdroid-repo-keystore.pass` | 不入库；`config.yml` 由脚本在本地生成 |
| 工作目录 | `fdroid-work/`（已 gitignore） | `config.yml`、metadata、repo 输出；可随时由脚本重建 |

> 注意：该仓库是**自建仓库**，与 F-Droid 主库无关；添加仓库时会显示仓库签名指纹，用户应核对后再信任。

## 提交 IzzyOnDroid（已于 2026-11-22 被拒）

> **结果**：issue #939 被关闭，理由：LLM 辅助开发程度超出 IzzyOnDroid 的 AI 政策（"Vibe-coded apps will be rejected"）。不再重复提交；替代方案见上方「自建 F-Droid 仓库」。
## 历史记录：IzzyOnDroid 提交材料

**提交入口**：https://codeberg.org/IzzyOnDroid/repodata/issues （新建 issue，标题建议 `[App Inclusion] LanLink`）

**已满足的前置条件（izzy 审核会逐条核对）**

| 检查项 | 状态 |
| --- | --- |
| FOSS 许可证 | ✅ GPL-3.0-or-later（仓库根 `LICENSE`） |
| Fastlane 已配置 | ✅ `fastlane/metadata/android/{en-US,zh-CN}`（title / short_description ≤80 字符 / full_description / changelogs / icon / phoneScreenshots） |
| 有 tag 且与 versionName 对应 | ✅ `v2.3.1` = versionName 2.3.1 |
| Release 附带 APK 且 < 30 MB | ✅ v2.3.1 三个资产各约 11.2 MB |
| 无 proprietary / ads / tracking | ✅ 无 Play Services、无统计 SDK |
| `usesCleartextTraffic` | ✅ 未设置（默认禁止明文） |
| 权限说明 | ✅ 见下方 issue 正文模板 |

**issue 正文模板（可直接粘贴）**

```markdown
### App
- Name: LanLink
- Package: com.manst.lantransfer
- Source: https://github.com/likebe1-1/lan-transfer-android
- License: GPL-3.0-or-later
- Releases: https://github.com/likebe1-1/lan-transfer-android/releases (latest v2.3.1, APKs ~11.2 MB)
- Fastlane metadata: present (en-US, zh-CN)

### What it does
LAN-only file transfer for Android. Two devices on the same Wi-Fi/hotspot can move files and folders
directly (no cloud, no account) using FTP/FTPS/SFTP/SCP — either as client, or by turning the phone
into a server. Includes quick transfer with a short code/QR, transfer queue with resume, LAN tools.

### Notes for reviewers
- Distribution flavor used for stores: fdroid (in-app updater disabled, REQUEST_INSTALL_PACKAGES removed).
- Permissions: INTERNET/network state (local transfer), CAMERA (QR scanning only),
  NEARBY_WIFI_DEVICES (Android 13+, hotspot join), ACCESS_FINE/COARSE_LOCATION (maxSdkVersion 32, older
  hotspot detection), Foreground service types dataSync + specialUse (transfer & long-running local server),
  POST_NOTIFICATIONS. No storage permissions (SAF/MediaStore).
- No ads, no analytics, no crash reporting; only outbound requests are GitHub/Gitee release metadata for
  the optional updater (disabled in the store flavor).
```

**流程**：开 issue → izzy 机器人做 APK 扫描/人工测试（可能要求 you attach APK，我们的 Release 已有）→ 审核通过后自动纳入仓库，并跟随 GitHub Release 自动更新。

## 提交 F-Droid 主库（可选）

1. 把 `docs/fdroid/com.manst.lantransfer.yml` 内容作为 `metadata/com.manst.lantransfer.yml` 提交到 fdroiddata（MR）；
2. buildserver 用 fdroid flavor 从源码构建（`gradle: - fdroid`）；
3. 默认 F-Droid 密钥重签：与官网版签名不同，切换渠道需卸载重装；
4. 想保留自己签名需走 Reproducible Builds，建议 izzy 稳定后再做。

## 前置检查

- [x] `LICENSE` GPL-3.0-or-later
- [x] `gradle.properties` 无本机绝对路径
- [x] Gradle 8.9 + AGP 8.7.3（官方兼容基线）
- [x] 无广告/统计/Play Services
- [x] Fastlane 元数据（en-US / zh-CN）
- [x] fdroid flavor 关闭自更新并移除安装权限
- [ ] 提交 IzzyOnDroid（需人工填表）
- [ ] 提交 fdroiddata MR（可选）
