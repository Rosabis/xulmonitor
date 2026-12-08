# UXP 语言包词条每周核对（加密分发版）

仓库里**不保存明文脚本和模板**，只有加密归档 `uxp-l10n-enc.7z`。
每次运行先从环境变量读取密码、解压到临时目录，再执行核对脚本。

## 归档内容

- 脚本：`build_langpack.py`、`check_updates.py`、`ci_check_updates.py`、
  `add_compat.py`、`rebuild_langpack.py`、`repair_langpack.py`、
  `build_basilisk.py`、`fill_basilisk_gaps.py`、`verify_*.py` 等
- `langpack_template/` 全部模板（`strings.csv`、`zh-CN/`、`.xpi`、使用说明）

不含各软件安装目录（`basilisk/`、`palemoon/` 等），纯核对无需它们。

## GitHub Actions 配置（只需一次）

1. 打开仓库 **Settings → Secrets and variables → Actions → New repository secret**
2. 名称填 `UXP_ARCHIVE_PASS`，值填 7z 归档密码
3. 提交并推送即可。工作流每周日 UTC 02:00（北京时间周日 10:00）自动运行，
   也可在 Actions 页面手动点 **Run workflow**。

工作流用 Linux 的 `p7zip-full` 解压，密码通过环境变量传入，
**不出现在任何文件或日志中**。报告输出到日志并上传 Artifact（保留 30 天）。

## 本地运行（Windows）

先设置密码环境变量（**不要**写进任何文件）：

```powershell
$env:UXP_ARCHIVE_PASS = '你的密码'
python bootstrap.py --list                       # 查看归档内可用脚本
python bootstrap.py ci_check_updates.py --apps basilisk-55
```

或双击/运行 `run_local.bat`（它只是检查环境变量并转发给 `bootstrap.py`）：

```cmd
set "UXP_ARCHIVE_PASS=你的密码"
run_local.bat ci_check_updates.py --apps basilisk-55
```

`bootstrap.py` 用 `py7zr` 解压（需 `pip install py7zr`），输出到同级 `.runtime/`。

## 重新打包（更新了脚本/模板时）

密码同样从环境变量读取，不写死：

```powershell
$env:UXP_ARCHIVE_PASS = '你的密码'
python pack_archive.py "C:\Users\Arthur\Desktop\NES\uxp" uxp-l10n-enc.7z
```

然后提交新的 `uxp-l10n-enc.7z`。

## 安全说明

- 环境变量里的密码对本机同用户进程可见——这是环境变量机制的固有特性，
  不是加密归档的弱点。不要把它写入仓库文件。
- 归档里的脚本用于解压后执行，因此「解压即运行」等同于运行这些脚本；
  请只从你信任的来源获取 `uxp-l10n-enc.7z`。
- 若密码意外泄露，重新用新密码打包并更新 GitHub Secret 即可。
