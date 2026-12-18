#!/usr/bin/env python3
"""更新 LanLink 自建 F-Droid 仓库，并同步到 docs/fdroid/repo（GitHub Pages）。

用法：
    python scripts/fdroid_repo.py                     # 使用当前构建产物/最新版本
    python scripts/fdroid_repo.py --apk path/to.apk   # 指定 fdroid flavor universal APK
    python scripts/fdroid_repo.py --build             # 先构建 :app:assembleFdroidRelease

前置与约定：
- 仓库签名密钥：~/.lanlink/fdroid-repo-keystore.p12（PKCS12，别名 repokey），
  密码：~/.lanlink/fdroid-repo-keystore.pass；两者都不入库，请离线备份；
- 需要 fdroidserver：python -m pip install --user fdroidserver；
- 本脚本不 git commit/push，只更新工作区 docs/fdroid/repo；
- 每次发版后运行一次，仓库中只保留最新 APK（旧版本由用户已安装的 APK 保留）。
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "fdroid-work"
DOCS_REPO = ROOT / "docs" / "fdroid" / "repo"
METADATA_SRC = ROOT / "docs" / "fdroid" / "com.manst.lantransfer.yml"
APP_GRADLE = ROOT / "app" / "build.gradle.kts"
ICON_SRC = ROOT / "build" / "icons" / "render" / "store_512.png"

REPO_URL = "https://likebe1-1.github.io/lan-transfer-android/fdroid/repo"
REPO_NAME = "LanLink（自建 F-Droid 仓库）"
REPO_DESC = "LanLink 的开发者签名版本：局域网文件传输（FTP/FTPS/SFTP/SCP），由 F-Droid 客户端负责更新。"
REPO_KEY_DNAME = "CN=LanLink F-Droid Repo, O=Manst, C=CN"
APT_SIGNER_REL = os.path.join("build-tools", "36.0.0", "apksigner.bat")


def home_dir() -> Path:
    return Path.home()


def keystore_paths() -> tuple[Path, Path]:
    base = home_dir() / ".lanlink"
    return base / "fdroid-repo-keystore.p12", base / "fdroid-repo-keystore.pass"


def read_version() -> tuple[int, str]:
    text = APP_GRADLE.read_text(encoding="utf-8")
    code = re.search(r"versionCode\s*=\s*(\d+)", text)
    name = re.search(r'versionName\s*=\s*"([^"]+)"', text)
    if not code or not name:
        raise SystemExit("无法从 app/build.gradle.kts 读取 versionCode/versionName")
    return int(code.group(1)), name.group(1)


def find_apk(explicit: str | None) -> Path:
    if explicit:
        p = Path(explicit)
        if not p.is_file():
            raise SystemExit(f"APK 不存在：{p}")
        return p.resolve()
    candidates = [
        ROOT / "app" / "build" / "outputs" / "apk" / "fdroid" / "release" / "app-fdroid-universal-release.apk",
        ROOT / "app" / "build" / "outputs" / "apk" / "fdroid" / "release" / "app-fdroid-arm64-v8a-release.apk",
    ]
    for c in candidates:
        if c.is_file():
            return c.resolve()
    for c in sorted((ROOT / "build").glob("release-assets/fdroid*/LanLink-*-fdroid*.apk")):
        return c.resolve()
    raise SystemExit("未找到 fdroid flavor 的 release APK，请先运行 :app:assembleFdroidRelease 或传 --apk")


def android_home() -> Path:
    for env in ("ANDROID_HOME", "ANDROID_SDK_ROOT"):
        v = os.environ.get(env)
        if v and Path(v).is_dir():
            return Path(v)
    for c in (
        Path(os.environ.get("LOCALAPPDATA", "")) / "Android" / "Sdk",
        Path(r"D:\SDK\Android\Sdk"),
        Path("/opt/android-sdk"),
    ):
        if c.is_dir():
            return c
    raise SystemExit("找不到 Android SDK，请设置 ANDROID_HOME")


def java_home() -> Path:
    for env in ("JAVA_HOME",):
        v = os.environ.get(env)
        if v and Path(v).is_dir():
            return Path(v)
    for c in (Path(r"D:\SDK\JDK21"), Path(r"C:\Program Files\Java\jdk-21")):
        if c.is_dir():
            return c
    raise SystemExit("找不到 JDK，请设置 JAVA_HOME")


def write_config() -> None:
    ks, pw_file = keystore_paths()
    if not ks.is_file() or not pw_file.is_file():
        raise SystemExit(
            "缺少仓库签名密钥：请先把 fdroid-repo-keystore.p12 与 fdroid-repo-keystore.pass 放到 ~/.lanlink/"
        )
    password = pw_file.read_text(encoding="utf-8").strip()
    sdk = android_home()
    apksigner = sdk / APT_SIGNER_REL
    if not apksigner.is_file():
        found = sorted((sdk / "build-tools").glob("*/apksigner.bat"))
        if found:
            apksigner = found[-1]
        else:
            raise SystemExit(f"找不到 apksigner（预期 {apksigner}）")
    lines = [
        "# 由 scripts/fdroid_repo.py 生成，请勿入库；密钥与密码来自 ~/.lanlink/",
        f"sdk_path: '{str(sdk).replace(chr(92), '/')}'",
        f"apksigner: '{str(apksigner).replace(chr(92), '/')}'",
        f"keystore: '{str(ks).replace(chr(92), '/')}'",
        f"keystorepass: '{password}'",
        f"keypass: '{password}'",
        "repo_keyalias: 'repokey'",
        f"keydname: '{REPO_KEY_DNAME}'",
        "repo_icon: 'icon.png'",
        f"repo_url: '{REPO_URL}'",
        f"repo_name: '{REPO_NAME}'",
        f"repo_description: '{REPO_DESC}'",
        "archive_older: 0",
        "make_current_version_link: false",
        "",
    ]
    (WORK / "config.yml").write_text("\n".join(lines), encoding="utf-8")
    if ICON_SRC.is_file():
        shutil.copyfile(ICON_SRC, WORK / "icon.png")


def write_metadata(version_code: int, version_name: str) -> None:
    text = METADATA_SRC.read_text(encoding="utf-8")
    # 去掉 Builds 段（本仓库托管开发者自己构建并签名的 APK，不需要 fdroid build）
    text = re.sub(r"Builds:[\s\S]*?(?=AutoUpdateMode:)", "", text)
    text = re.sub(r"CurrentVersion: .*", f"CurrentVersion: {version_name}", text)
    text = re.sub(r"CurrentVersionCode: .*", f"CurrentVersionCode: {version_code}", text)
    if "AutoUpdateMode:" in text:
        text = re.sub(r"AutoUpdateMode: .*", "AutoUpdateMode: None", text)
        text = re.sub(r"UpdateCheckMode: .*", "UpdateCheckMode: None", text)
    else:
        text += f"\nAutoUpdateMode: None\nUpdateCheckMode: None\nCurrentVersion: {version_name}\nCurrentVersionCode: {version_code}\n"
    (WORK / "metadata").mkdir(parents=True, exist_ok=True)
    (WORK / "metadata" / "com.manst.lantransfer.yml").write_text(text, encoding="utf-8")


def prepare_repo(apk: Path, version_code: int) -> Path:
    repo = WORK / "repo"
    repo.mkdir(parents=True, exist_ok=True)
    # 只保留最新 APK，避免仓库随版本无限增长
    for old in repo.glob("com.manst.lantransfer_*.apk"):
        if old.name != f"com.manst.lantransfer_{version_code}.apk":
            old.unlink()
    target = repo / f"com.manst.lantransfer_{version_code}.apk"
    shutil.copyfile(apk, target)
    return target


def run_update() -> None:
    env = dict(os.environ)
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    env["JAVA_HOME"] = str(java_home())
    env["PATH"] = str(java_home() / "bin") + os.pathsep + env.get("PATH", "")
    result = subprocess.run(
        [sys.executable, "-m", "fdroidserver", "update"],
        cwd=str(WORK),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        sys.stderr.write((result.stdout or "")[-2000:] + "\n" + (result.stderr or "")[-3000:] + "\n")
        raise SystemExit(f"fdroid update 失败（exit {result.returncode}）")


def copy_to_docs() -> None:
    if DOCS_REPO.exists():
        shutil.rmtree(DOCS_REPO)
    DOCS_REPO.mkdir(parents=True, exist_ok=True)
    shutil.copytree(WORK / "repo", DOCS_REPO, dirs_exist_ok=True)
    # 清掉 fdroidserver 的临时 diff/status 目录（客户端不需要，减少站点体积）
    for name in ("diff", "status"):
        p = DOCS_REPO / name
        if p.exists():
            shutil.rmtree(p)


def repo_fingerprint() -> str:
    keytool = java_home() / "bin" / ("keytool.exe" if os.name == "nt" else "keytool")
    jar = WORK / "repo" / "index-v1.jar"
    result = subprocess.run(
        [str(keytool), "-printcert", "-jarfile", str(jar)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    m = re.search(r"SHA256:\s*([0-9A-F:]+)", result.stdout or "")
    return m.group(1) if m else "(未知)"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 256), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="更新 LanLink 自建 F-Droid 仓库")
    parser.add_argument("--apk", default=None, help="fdroid flavor 的 release APK（默认自动查找）")
    parser.add_argument("--build", action="store_true", help="先运行 :app:assembleFdroidRelease")
    parser.add_argument("--no-copy", action="store_true", help="只生成 fdroid-work/repo，不复制到 docs")
    args = parser.parse_args()

    if args.build:
        cmd = [str(ROOT / "scripts" / "gw.cmd"), ":app:assembleFdroidRelease", "--console=plain"]
        result = subprocess.run(["cmd", "/c", *cmd], cwd=str(ROOT))
        if result.returncode != 0:
            raise SystemExit("构建失败")

    version_code, version_name = read_version()
    apk = find_apk(args.apk)
    WORK.mkdir(parents=True, exist_ok=True)
    write_config()
    write_metadata(version_code, version_name)
    target = prepare_repo(apk, version_code)
    print(f"APK: {target.name}（{target.stat().st_size} B）versionCode={version_code} versionName={version_name}")
    run_update()
    if not args.no_copy:
        copy_to_docs()
    print(f"仓库指纹（SHA-256）：{repo_fingerprint()}")
    print(f"仓库 URL：{REPO_URL}")
    print(f"APK sha256：{sha256_of(target)}")
    if not args.no_copy:
        print(f"已同步到：{DOCS_REPO}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
