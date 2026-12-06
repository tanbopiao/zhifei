# Absorption Ledger — 吸收账本

> 只增不覆盖。每个收编条目记录来源（上游 PR/issue）、去向（落点文件）与状态。
> 快照基准：上游 nvbn/thefuck，2026-11-28，156 open PR / 316 open issues，main @ c7e7e1d。

| 来源 | 主题 | 状态 | 落点 |
| --- | --- | --- | --- |
| #1180 #1247 #1359 #1404 #1465 #1475 #1479 #1483 #1487 #1497 #1499 #1516 #1525 #1534 #1555 #1569 #1580 #1610 #1619（19 PR 兼容簇） | Python 3.12+：distutils.spawn 移除 | ✅ 已吸收（2026-12-01） | thefuck/system/unix.py（shutil.which 替代，逐 PR 署名见注释） |
| #988（yoavtzelnick） | rm / 安全防护：匹配不再依赖报错文本，执行前确认 | ✅ 已吸收（2026-12-01） | thefuck/rules/rm_root.py + tests/rules/test_rm_root.py |
| #1020（brahamdelam） | 自我保护：missing_space 多候选 + uninstall_thefuck 拦截 | ✅ 已吸收（2026-12-01） | thefuck/rules/missing_space_before_subcommand.py、thefuck/rules/uninstall_thefuck.py + 测试 |
| #1639（stphliyz-lgtm） | dirty_unzip/dirty_untar 越目录删除防护（cwd 前缀修正） | ✅ 已吸收（2026-12-01） | thefuck/rules/dirty_unzip.py、thefuck/rules/dirty_untar.py + 回归测试 |
| #1093（github-usr-name） | zsh app_alias eval 引号包裹 `eval "${TF_CMD}";` | ✅ 已吸收（2026-12-01） | thefuck/shells/zsh.py |
| #1355（ds-cbo） | bash/zsh `${PYTHONIOENCODING:-}` nounset 兼容 | ✅ 已吸收（2026-12-01） | thefuck/shells/bash.py、thefuck/shells/zsh.py |
| #1551（Ektawadurkar） | bash _parse_alias 空 value 防护 | ✅ 已吸收（2026-12-01） | thefuck/shells/bash.py |
| #1353（asportnoy） | git_branch_delete 支持 `--delete` 长选项 | ✅ 已吸收（2026-12-01） | thefuck/rules/git_branch_delete.py + 测试 |
| #1367（songz） | npm_missing_script 匹配器改 `Missing script: "(.*)"` | ✅ 已吸收（2026-12-01） | thefuck/rules/npm_missing_script.py + 测试适配 |
| #1470（non-bin） | chmod_x 支持非相对路径（expanduser） | ✅ 已吸收（2026-12-01） | thefuck/rules/chmod_x.py + 测试适配 |
| #1412（paintedblue） | utils.py which 路径 strip 修正 | ✅ 已吸收（2026-12-01） | thefuck/utils.py |
| #1539（shaunpatterson） | main BrokenPipeError 包装（main→_main） | ✅ 已吸收（2026-12-01） | thefuck/entrypoints/not_configured.py、main 入口 |
| #1562（nazt） | unix.py getch 非 TTY 返回 `\n` + ui.py `_is_interactive()` | ✅ 已吸收（2026-12-01） | thefuck/system/unix.py、thefuck/ui.py + 测试适配 |
| #1600（puneetdixit200） | rerun.py exe() AccessDenied 防护 | ✅ 已吸收（2026-12-01） | thefuck/output_readers/rerun.py + 回归测试 |
| #1614（rahul-COD3，同题 #1607 取此实现） | sudo 规则 `&&` 判断改 `shell.and_` 操作符（兼容 zsh 等非 `&&` 连接符） | ✅ 已吸收（2026-12-01） | thefuck/rules/sudo.py |
| #1007（caspycat） | composer 双规则重写：CommandNotFoundException 判定 + 新增 composer_not_package 包名纠错 | ✅ 已吸收（2026-12-01） | thefuck/rules/composer_not_command.py、composer_not_package.py + 测试 + README |
| #1537（egger-meow） | win32 init_output 抑制编码不匹配 RuntimeWarning | ✅ 已吸收（2026-12-01） | thefuck/system/win32.py + tests/test_system_win32.py（Linux 条件跳过） |
| #1295（nkakonas） | 新规则 tar_missed_argument：tar 漏参数补全 | ✅ 已吸收（2026-12-01） | thefuck/rules/tar_missed_argument.py + 测试 + README |
| #1258（mainrs） | fish 历史文件改 XDG data_dir；utils 抽出 cache_dir/data_dir | ✅ 已吸收（2026-12-01） | thefuck/shells/fish.py、thefuck/utils.py |
| #1362（KerH） | git_branch_delete_checked_out 改用远端默认分支而非硬编码 master | ✅ 已吸收（2026-12-01） | thefuck/rules/git_branch_delete_checked_out.py + 测试 |
| #1006（moore3071） | 新规则 su：sudo 不存在时回退 su -c | ✅ 已吸收（2026-12-01） | thefuck/rules/su.py + tests/rules/test_su.py |
| #777（BurdenBear） | PATH 按 os.pathsep 分割 + win32 剥 .exe 后缀 | ✅ 已吸收（2026-12-01） | thefuck/utils.py |
| #1103（sdasasqkim） | 新规则 rm：uninstall 误敲改 rm（原 PR 语法错误已修复落码） | ✅ 已吸收（2026-12-01） | thefuck/rules/rm.py |
| #1636（Redestiny） | man 规则只改 section 数字，不再误改手册页名中的数字 | ✅ 已吸收（2026-12-01） | thefuck/rules/man.py + 测试 |
| #1637（ViktorBystrov72） | split_command 用占位符保护转义空格，问号字面量不再被破坏 | ✅ 已吸收（2026-12-01） | thefuck/shells/generic.py + 测试 |
| #1281（scorphus） | pacman_not_found 加 sudo_support/for_app 装饰器，非包管理器命令不再误触发 | ✅ 已吸收（2026-12-01） | thefuck/rules/pacman_not_found.py + 测试 |
| #1013（brahamdelam） | missing_space_before_subcommand 返回全部候选命令（与 #1020 单字符过滤合并） | ✅ 已吸收（2026-12-01） | thefuck/rules/missing_space_before_subcommand.py |
| #948（abramzog） | 新规则 rbenv_install：rbenv 缺版本提示补 install | ✅ 已吸收（2026-12-01） | thefuck/rules/rbenv_install.py + 测试 |
| #992（riley-martine） | 新规则 edit_filename：编辑器文件名打错提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/edit_filename.py + 测试 |
| #1060（cjoshmartin） | 新规则 apt_unable_to_locate：apt 找不到包时提示 apt update | ✅ 已吸收（2026-12-01） | thefuck/rules/apt_unable_to_locate.py + 测试 |
| #1082（ronandoolan2） | 新规则 gcloud_cli：gcloud 命令纠错 | ✅ 已吸收（2026-12-01） | thefuck/rules/gcloud_cli.py + 测试 |
| #1102（soraxas） | 新规则 docker_daemon_not_running：Docker 守护进程未启动提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/docker_daemon_not_running.py + 测试 |
| #1114（earboxer） | 新规则 pamac_invalid_operation：pamac 操作纠错 | ✅ 已吸收（2026-12-01） | thefuck/rules/pamac_invalid_operation.py + 测试 |
| #1115（KartikSoneji） | 新规则 npx_add_npx_to_command：直接跑包命令补 npx | ✅ 已吸收（2026-12-01） | thefuck/rules/npx_add_npx_to_command.py + 测试 |
| #1121（SuperSandro2000） | apt_get 导入 Debian CommandNotFound 系统包 | ✅ 已吸收（2026-12-01） | thefuck/rules/apt_get.py |
| #1122（roopeshvs） | 新规则 version：版本查询命令打错提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/version.py + 测试 |
| #1155（Armaxxx） | brew_cask_dependency 支持 reinstall 建议（原 PR and/or 笔误按意图修复） | ✅ 已吸收（2026-12-01） | thefuck/rules/brew_cask_dependency.py |
| #1243（mutoo） | 新规则 ping：ping 输出 typo 纠错 | ✅ 已吸收（2026-12-01） | thefuck/rules/ping.py + 测试 |
| #1244（saiwing-yeung） | 新规则 restic_typo：restic 命令纠错 | ✅ 已吸收（2026-12-01） | thefuck/rules/restic_typo.py + 测试 |
| #1289（andrewhuston） | 新规则 makefile：make 目标不存在提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/makefile.py + 测试 |
| #1343（deepyaman） | 新规则 kedro_no_such_command（同 PR 修 fab_command_not_found） | ✅ 已吸收（2026-12-01） | thefuck/rules/kedro_no_such_command.py、fab_command_not_found.py + 测试 |
| #1347（alanzhao1） | 新规则 ninja：ninja 目标名纠错 | ✅ 已吸收（2026-12-01） | thefuck/rules/ninja.py + 测试 |
| #1351（iFreilicht） | 新规则 terraform_init_upgrade：init -upgrade 提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/terraform_init_upgrade.py + 测试 |
| #1363（XieGuochao，同题 #1365 取此实现） | 新规则 chatgpt：GPT 建议默认关闭 | ✅ 已吸收（2026-12-01） | thefuck/rules/chatgpt.py + 测试 |
| #1373（FireFragment） | 新规则 cd_quotes：路径含空格补引号 | ✅ 已吸收（2026-12-01） | thefuck/rules/cd_quotes.py + 测试 |
| #1378（Jiarong-Zhang） | 新规则 mdt：mdt 命令纠错 | ✅ 已吸收（2026-12-01） | thefuck/rules/mdt.py + 测试 |
| #1388（ryudonghyun123，同题 #1387 取此实现） | git 无前缀系列 9 规则（commit/status/checkout/add/init/merge/push） | ✅ 已吸收（2026-12-01） | thefuck/rules/git-*.py、git_*.py + 测试 |
| #1393（thenbe） | 新规则 nix_shell：nix-shell 误进 nix-shell 提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/nix_shell.py + 测试 |
| #1417（Silambarasa） | 新规则 install_packages：apt-get install 拼写提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/install_packages.py + 测试 |
| #1426（pixel365） | brew_unknown_command 补全 brew 命令清单 | ✅ 已吸收（2026-12-01） | thefuck/rules/brew_unknown_command.py |
| #1429（preetham1239） | git_not_command 补非常见 typo | ✅ 已吸收（2026-12-01） | thefuck/rules/git_not_command.py |
| #1442（afresquet） | 新增 Nushell shell 支持 | ✅ 已吸收（2026-12-01） | thefuck/shells/nushell.py、shells/__init__.py |
| #1514（xela-zone，同题 #1255 取此实现） | pacman_not_found/pacman 支持 paru | ✅ 已吸收（2026-12-01） | thefuck/rules/pacman_not_found.py、specific/archlinux.py + 测试 |
| #1553（aahspaghetticode） | 新规则 pip_externally_managed：PEP 668 环境提示 --break-system-packages | ✅ 已吸收（2026-12-01） | thefuck/rules/pip_externally_managed.py + 测试 |
| #1615（SahilPandit590） | no_command 归一化可执行名（.exe 剥离）+ 短名优先（gitr→git） | ✅ 已吸收（2026-12-01） | thefuck/rules/no_command.py |
| #1624（LeonFedotov） | 新规则 xcode_license：Xcode 许可提示 | ✅ 已吸收（2026-12-01） | thefuck/rules/xcode_license.py + 测试 |
| #1626（Acostahack123） | 新规则 smart_command_suggestion：智能命令建议 | ✅ 已吸收（2026-12-01） | thefuck/rules/smart_command_suggestion.py + 测试 |
| #734（natesholland，同题 #1634 覆盖其场景） | shit 触发词专用提示语 | ✅ 已吸收（2026-12-01，由 #1634 覆盖） | thefuck/ui.py（#1634 实现含 shit） |
| #736（Epse） | `fuck off` 触发 KTHXBAI（原 PR 位置参数抢占解析，按意图改 command 首词判定） | ✅ 已吸收（2026-12-01） | thefuck/argument_parser.py、entrypoints/main.py |
| #1634（9M2PJU） | 多触发词体系（MY/EN 额外 alias + 环境变量覆盖 + 一键安装脚本） | ✅ 已吸收（2026-12-01） | thefuck/const.py、entrypoints/alias.py、fix_command.py、shells/generic.py、ui.py、utils.py、install-oneliner.sh |
| #883（tobibechtold） | git_log：git lock 误敲提示 git log | ✅ 已吸收（2026-12-01） | thefuck/rules/git_log.py |
| #887（payton） | 新规则 stackoverflow：终端内查错误消息 | ✅ 已吸收（2026-12-01） | thefuck/rules/stackoverflow.py + 测试 |
| #1573 #1574 #1575 #1577 #1578 #1579 #1581 #1582 #1583 #1584 #1585 #1586 #1587 #1588 #1589 #1590 #1591 #1592 #1593 #1594 #1595 #1596 #1597 #1598 #1599 #1601 #1603（isagoakira，27 PR 依赖翻新簇，近似重复记 1 条） | 依赖翻新：setuptools 下限抬升（27 PR 众数 >=70.0.0，10 PR 取此值）；setup.py py2.7 decorator/pyte pin 按 #1603 作者自述「DO NOT change」保持不动（#1578/#1593 含坏值不采纳）；#1603 无文件改动仅建议清单 | ✅ 已吸收（2026-12-01） | requirements.txt（setuptools>=70.0.0） |

## Publication record (append-only)

- **2026-11-28** — 收编启动（宗源令「开工全流程跑完」）：本地克隆上游快照（main 至 c7e7e1d），数据快照全量落档（156 PR / 316 issues / 168 contributors / 533 致谢人）。分诊矩阵 v1.0 完成（156 PR 全处置：Python 3.12+ 兼容大簇 19 / 新规则 39 / 修复与安全 28 / 依赖翻新簇 27（一人 27 连投近似重复，取最优一套）/ 功能与性能 13 / 文档 13 / 测试与 CI 10 / 重构 7）。致谢名单 533 人（120 PR 作者 + 263 议题发起人 + 150 长期贡献者）。README 复活版（原版存档 docs/README-upstream.md）；NOTICE 按 MIT（Copyright (c) 2015-2022 Vladimir Iakovlev 原样保留）。**候宗源核字定名；公开上站候宗源当次令。**
- **2026-11-28** — 定名核字与上站（宗源核字「**知非**」）：复活仓名定 **Zhifei (知非)**——典出蘧伯玉「行年五十而知四十九年非」，知错而改，即本工具之本义。README / ACKNOWLEDGMENTS / NOTICE 三处落名（commit 06fcf73）。公开仓 **tanbopiao/zhifei** 创建并推送 main（06fcf73），topics 8 枚（cli/command-line/developer-tools/python/revival/community/mit-license/open-source）。上游邀约已发：**nvbn/thefuck#1640**（邀请 156 PR/316 issue 作者携原编号来投，@-提及仅限 isagoakira 27 PR/nkakonas/cjoshmartin/soraxas 四位最高产作者及 #1638 接盘意向人 TriTacLe，其余 533 人以致谢页承载防 spam）。账本同步本条。
- **2026-12-01** — 首批吸收落码（宗源令「首批修复合并后带实据回帖」）：按分诊矩阵优先级落地 22 个 PR——Python 3.12+ 兼容簇 19 PR（distutils.spawn → shutil.which，一处最优实现覆盖全簇，逐 PR 署名入注释）＋安全修复 3 PR（#988 rm / 确认防护、#1020 自我保护双落点、#1639 dirty_unzip/dirty_untar 越目录防护）。全量回归 1887 passed / 16 skipped（tests/，排除 functional）。README 规则清单补 uninstall_thefuck。回应上游 #1640 的共建与发布之问：回帖附本账本与提交链接为凭。
- **2026-12-01** — 第二批安全修复吸收（宗源令「继续吸收下一批安全修复」）：落地 12 个 PR——#1093 zsh eval 引号、#1355 nounset 兼容（format 转义 `${{…}}`）、#1551 bash 空 alias value 防护（zsh 同步补齐）、#1353 git_branch_delete `--delete`、#1367 npm_missing_script 引号匹配、#1470 chmod_x 非相对路径（expanduser；PR 与原测试矛盾处按新行为适配测试）、#1412 which 路径 strip、#1539 BrokenPipeError 包装、#1562 非 TTY getch + `_is_interactive()`（测试补交互 mock）、#1600 rerun AccessDenied 防护、#1614 sudo `shell.and_` 操作符（同题 #1607 取 #1614，两人署名）。全量回归 1887 passed / 16 skipped。
- **2026-12-01** — 第三批安全修复吸收（宗源令「继续吸收下一批安全修复」）：落地 12 个 PR，安全桶 28 PR 全部收口——#1007 composer 双规则重写（CommandNotFoundException 判定 + 新增 composer_not_package）、#1537 win32 编码警告抑制（Linux 条件跳过）、#1295 新规则 tar_missed_argument、#1258 fish 历史 XDG 化（utils 抽出 cache_dir/data_dir）、#1362 git 默认分支改远端探测、#1006 新规则 su 回退、#777 PATH os.pathsep + win32 .exe 剥离、#1103 新规则 rm（uninstall→rm，原 PR 语法错误修复落码）、#1636 man section 数字误改修正、#1637 split_command 问号字面量保护、#1281 pacman_not_found 装饰器防误触发、#1013 missing_space 多候选（与 #1020 单字符过滤合并）。全量回归 1949 passed / 17 skipped。
- **2026-12-01** — 第四批新规则吸收（宗源令「继续吸收新规则批次」）：新规则桶 39 PR 全部收口（含 3 组同题去重：paru 取 #1514、GPT 取 #1363、git 无前缀系列取 #1388；#734 由 #1634 覆盖）。新增规则 26 个（rbenv_install/edit_filename/apt_unable_to_locate/gcloud_cli/docker_daemon_not_running/pamac_invalid_operation/npx_add_npx_to_command/version/ping/restic_typo/makefile/kedro_no_such_command/ninja/terraform_init_upgrade/chatgpt/cd_quotes/mdt/git 无前缀系列 9 件/nix_shell/install_packages/pip_externally_managed/xcode_license/smart_command_suggestion/stackoverflow/git_log 提示），修改 7 处（apt_get CommandNotFound、brew_cask_dependency reinstall（and/or 笔误按意图修复）、brew_unknown_command 清单、git_not_command typo、no_command 归一化短名优先、pacman paru、Nushell shell 支持），触发词体系 1 套（#1634 多 alias + #736 fuck off，原 PR 位置参数缺陷按意图改 command 首词判定）。README 规则清单补 34 条。全量回归 2134 passed / 19 skipped。
- **2026-12-01** — 第五批依赖翻新簇吸收（宗源令「继续吸收依赖翻新簇」）：依赖翻新桶 27 PR（isagoakira，2026-05-08 至 06-06 连投近似重复）按分诊纪律记 1 条、取最优一套——requirements.txt setuptools 下限取 27 PR 众数 `>=70.0.0`（#1573/#1575/#1579/#1581/#1585/#1589/#1592/#1594/#1595/#1597 同值）；setup.py py2.7 decorator/pyte pin 按 #1603 作者自述「intentional Python 2.7 compatibility pins—DO NOT change」保持不动，#1578/#1593 的 `decoratorNot applicable` 等坏值不采纳；#1603 无文件改动仅建议清单（mock 弃用、pypandoc/flake8/twine/pexpect pin 建议），未构成实现不落码。全量回归 2134 passed / 19 skipped（基线不变）。
| #1063（cjoshmartin） | 编辑动作：backspace/'d' 进入编辑器（KEY_BACKSPACE/ACTION_EDIT/can_edit/edit_command 全链路；\\x1b 不入 KEY_MAPPING 防截断方向键 ESC 序列） | ✅ 已吸收（2026-12-01） | thefuck/const.py、logs.py、ui.py、types.py、shells/generic.py、bash.py、zsh.py、fish.py + 测试 |
| #1101（soraxas） | wraps_commands 设置 + is_app strict 参数 + git_stash/git_stash_pop/scm_correction 改 strict=True | ✅ 已吸收（2026-12-01） | thefuck/const.py、utils.py、rules/git_stash.py、git_stash_pop.py、scm_correction.py + 测试 |
| #1186（ICalhoun） | 新规则 chdir（原 PR 正则保留捕获组前导空格致双空格，按意图改 `^chdir\\s+` 修复）+ cd_mkdir 补 Windows 文案 + reboot 双重确认（require_double_confirmation/DOUBLE_CONFIRMATION_SCRIPTS） | ✅ 已吸收（2026-12-01） | thefuck/rules/chdir.py、cd_mkdir.py、const.py、logs.py、ui.py + 测试 + README |
| #1306（Siddhant-K-code） | .gitpod.yml 云端开发配置（README 徽章改动不采纳，原 PR 徽章与现有重复） | ✅ 已吸收（2026-12-01） | .gitpod.yml |
| #1323（nopeless） | 新规则 eslint：缺插件提示 npm/yarn 安装（补无引号包名返回 [] 防护；match 加 for_app 限定脚本来源） | ✅ 已吸收（2026-12-01） | thefuck/rules/eslint.py + 测试 + README |
| #1506（Nau-stack-110） | Esc 中止选择（KEY_ESCAPE 单独在 get_key 返回，不进 KEY_MAPPING） | ✅ 已吸收（2026-12-01） | thefuck/const.py、system/unix.py、ui.py + 测试 |
| #1538（gojodennis） | `--shell` 参数 + main.py 重构（TF_SHELL 须在 shells 导入前设置） | ✅ 已吸收（2026-12-01） | thefuck/argument_parser.py、entrypoints/main.py + 测试 |
| #1576（henewastaken） | 性能：并行规则加载 + get_all_executables 磁盘缓存（pickle，WSL 24h/其余 1h TTL，尊重测试 cache.disabled 开关）；并行匹配与规则路径预过滤不采纳（拖慢首条建议/弄坏 apt-get、sudo 场景），.vscode 不采纳 | ✅ 部分吸收（2026-12-01） | thefuck/corrector.py、utils.py + 测试 |
| #790 | 外部二进制下载、实验性、data_dir 已由 #1258 落地 | ❌ 不采纳（2026-12-01） | — |
| #1038 | `records.file` 未定义（NameError）、写 cwd 污染 | ❌ 不采纳（2026-12-01） | — |
| #1104 | TIOCSTI 注入按键，现代内核默认禁用 | ❌ 不采纳（2026-12-01） | — |
| #1494 | 重复 README 草稿 | ❌ 不采纳（2026-12-01） | — |
| #1459 | shutil.which 兼容，已由 Python 3.12+ 兼容簇覆盖 | ✅ 已由兼容簇覆盖（2026-12-01） | thefuck/shells/unix.py（首批已落地） |
- **2026-12-01** — 第六批功能与性能吸收（宗源令「继续吸收功能与性能批次13个PR」）：功能与性能桶 13 PR 全部收口——吸收 7（#1063 编辑动作全链路、#1101 wraps_commands、#1186 chdir+双重确认（原 PR 正则双空格回归按意图修复）、#1306 .gitpod.yml、#1323 eslint 规则（补 for_app 与空包名防护）、#1506 Esc 中止（\\x1b 不入 KEY_MAPPING 防截断方向键）、#1538 --shell 参数）、部分吸收 1（#1576 并行规则加载+可执行文件磁盘缓存；并行匹配与路径预过滤不采纳）、不采纳 4（#790 外部二进制、#1038 NameError、#1104 TIOCSTI 内核禁用、#1494 重复草稿）、已覆盖 1（#1459 由兼容簇覆盖）。tests/shells/conftest.py 核验：本仓基线已无上游失效的 usefixtures 写法，#1538 该项无需改动。全量回归 **2158 passed / 19 skipped**（基线 2134/19，净增 24 用例；tests/，排除 functional）。
| #1010（haider-ilahi） | README 简介措辞更精确 | ❌ 不采纳（2026-12-01，复活版 README 有自己的定名与叙事，不沿用上游简介） | — |
| #1064（cjoshmartin） | CONTRIBUTING 补 PR 质量门槛（单测/覆盖率/lint 无错） | ✅ 已吸收（2026-12-01） | CONTRIBUTING.md |
| #1260（rocketraman） | README 包管理器清单加 Fedora | ❌ 不采纳（2026-12-01，复活版 README 无发行版安装章节） | — |
| #1284（shad0wcrawl3r） | 目录移到 README 开头 | ❌ 不采纳（2026-12-01，复活版 README 无目录结构） | — |
| #1294（nkakonas） | 新规则须带单测并登记 README 规则清单 | ✅ 已吸收（2026-12-01） | README.md（For contributors 节） |
| #1304（somT-oss） | CONTRIBUTING 容器步骤编号修正（全渲染成 1.） | ✅ 已吸收（2026-12-01） | CONTRIBUTING.md |
| #1375（unclamped） | Fedora dnf 安装说明 + Arch 代码块语法高亮 | ❌ 不采纳（2026-12-01，复活版 README 无发行版安装章节） | — |
| #1468（teja-pola） | conf.py 移除 imp 回退（importlib.util 全版本可用） | ✅ 已吸收（2026-12-01，简化为直接导入） | thefuck/conf.py |
| #1493（tolunaydundar） | Windows 安装备注（imp 报错绕过 + PowerShell ExecutionPolicy） | ❌ 不采纳（2026-12-01，imp 绕过已由兼容簇根治失效；复活版 README 无安装章节） | — |
| #1498（MayureshMore） | rerun.py 尾部加「Automated edit」注释 | ❌ 不采纳（2026-12-01，自动化工具噪声注释，无文档价值） | — |
| #1513（zhanglunpu） | README 全文中文翻译（599 行） | ✅ 已吸收（2026-12-01，加头注说明译自上游快照、README.md 为正本） | README.zh-CN.md |
| #1517（stuartleeks） | WSL 用户 excluded_search_path_prefixes 提速建议 | ✅ 已吸收（2026-12-01） | README.md（For contributors 节） |
| #1627（haimingZZ） | SETTINGS_HEADER 拼写 bellow→below | ✅ 已吸收（2026-12-01） | thefuck/const.py |
- **2026-12-01** — 第七批文档吸收（宗源令「继续吸收文档批次13个PR」）：文档桶 13 PR 全部收口——吸收 6（#1064 PR 质量门槛、#1294 新规则须带单测并登记 README、#1304 容器步骤编号、#1468 conf.py 移除 imp 回退（简化为直接导入 importlib.util）、#1513 中文 README 全译（加头注：译自上游快照、README.md 为正本）、#1517 WSL 提速建议、#1627 SETTINGS_HEADER 拼写——计 7 条落点）、不采纳 6（#1010/#1260/#1284/#1375/#1493 复活版 README 无对应章节或绕过方案已失效、#1498 自动化噪声注释）。全量回归 **2158 passed / 19 skipped**（基线不变，文档批次无新增用例；本轮执行环境重建，重装 pytest/pytest-mock 等依赖后验证）。
| #1130（theslimshaney） | pacman 测试夹具精简：vim/llvm 多包场景夹具与期望同步收敛（gvim-python3/vim-minimal/vim-python3/llvm35 移除），本地 pikaur/paru 助手断言同步清理 | ✅ 已吸收（2026-12-01） | tests/rules/test_pacman.py、test_pacman_not_found.py |
| #1344（jelly）＋#1437（aylen384） | 测试迁移到 unittest.mock（同题去重取 #1344，其多删 requirements 的 mock 依赖）：11 个测试文件 `from mock import` → `from unittest.mock import`（含本仓自加的 test_git_branch_delete_checked_out.py，较原 PR 多 1 文件），requirements.txt 移除 mock | ✅ 已吸收（2026-12-01） | tests/ 11 文件 + requirements.txt |
| #1358（andrehora） | test_brew_unknown_command 补 instaa 场景断言（brew_unknown_cmd2 夹具原已存在未被使用） | ✅ 已吸收（2026-12-01） | tests/rules/test_brew_unknown_command.py |
| #1451（luca-denobili） | 测试覆盖增量部分吸收：script_parts 异常路径测试（split 失败降级为空列表）+ get_installation_version 三层回退测试（importlib/pkg_resources/本地占位，按本仓实现适配）；原 PR 的 README 整体替换（课程报告）、screenshots、branch_coverage 生产代码插桩不采纳；原 PR `unittest.mock` 未导入缺陷按 pytest-mock 重写 | ✅ 部分吸收（2026-12-01） | tests/test_types.py、tests/test_utils.py |
| #1454（Shepherd36） | python-publish.yml 发布工作流（release 触发，PYPI_API_TOKEN）；动作版本现代化：setup-python v3→v5、gh-action-pypi-publish 陈旧 commit pin→release/v1 | ✅ 已吸收（2026-12-01，版本现代化） | .github/workflows/python-publish.yml |
| #1474（carlsmedstad） | test_get_close_matches 补 no_memoize 标记（防 memoize 缓存跨用例污染，修 #1515 同类问题） | ✅ 已吸收（2026-12-01） | tests/test_utils.py |
| #1523（nktkhndlwl） | TestGetValidHistoryWithoutCurrent 补 no_memoize 标记（修 #1515） | ✅ 已吸收（2026-12-01） | tests/test_utils.py |
| #1550（stanislavlevin）＋#1557（ReinerBRO） | conftest history_lines 夹具移除失效的 usefixtures('isfile') 写法（pytest 9 弃用）——核验本仓基线已无该写法（第六批 #1538 时已核），无需改动 | ✅ 基线已一致（2026-12-01） | — |
- **2026-12-01** — 第八批测试与CI吸收（宗源令「继续吸收测试与CI批次10个PR」）：测试与CI桶 10 PR 全部收口——吸收 7（#1130 pacman 夹具精简（本地 pikaur/paru 断言同步清理）、#1344+#1437 unittest.mock 迁移 11 文件+移除 mock 依赖（同题去重）、#1358 brew instaa 断言、#1454 发布工作流（动作版本现代化）、#1474+#1523 no_memoize 隔离标记）、部分吸收 1（#1451 测试覆盖增量；README 整体替换/截图/生产代码覆盖率插桩不采纳，unittest.mock 未导入缺陷重写）、基线已一致 1（#1550+#1557 conftest 失效写法本仓已无）。全量回归 **2162 passed / 47 skipped**（净增 4 用例：script_parts 异常路径 + 版本回退 3 层；跳过数差异为本环境无 pacman/brew 所致；本轮执行环境重建，重装依赖后以系统 Python 3.12 + pytest 9.2 验证）。
| #873（abdulniyaspm） | organize_commands 用 `yield from` 替代逐个 yield | ✅ 已吸收（2026-12-01） | thefuck/corrector.py |
| #964（spidermanir） | dnf `uninstall` 误敲映射为 `remove`（原 PR 语法错误：列表未闭合且 misspelled_command 未定义，按意图重写为按词匹配替换） | ✅ 已吸收（2026-12-01，缺陷修复） | thefuck/rules/dnf_no_such_command.py + 测试 |
| #987（aaditkamat） | brew 辅助函数从规则文件迁至 specific/brew.py（all_brew_commands，加 memoize）；保留本仓 Apple Silicon 路径与完整兜底清单；原 PR 新增的 test_brew.py 夹具语法错误且断言依赖本机环境，不采纳 | ✅ 已吸收（2026-12-01，部分测试不采纳） | thefuck/specific/brew.py、rules/brew_unknown_command.py + 测试导入 |
| #995（haneybarg） | 调试日志只记录 TF_SHELL/TF_ALIAS/TF_SHELL_ALIASES，不再打印整个环境变量（防泄露+减噪） | ✅ 已吸收（2026-12-01） | thefuck/output_readers/rerun.py |
| #1297（nkakonas） | 新规则 upper_to_lower_case：全大写命令且小写版是可执行文件时建议小写（priority 100）；原 PR 测试用 `cd`（shell 内建，不在可执行清单）会必挂，改用真实可执行文件用例 | ✅ 已吸收（2026-12-01，测试缺陷修复） | thefuck/rules/upper_to_lower_case.py + 测试 + README |
| #1311（nkakonas） | 新规则 git_direct_commit：未暂存先 commit 时建议 `git add --all && ` 前缀（priority 900） | ✅ 已吸收（2026-12-01） | thefuck/rules/git_direct_commit.py + 测试 + README |
| #1331（miska924） | git_clone_missing 抽出 is_expected_error 辅助函数降低圈复杂度（纯重构，行为不变） | ✅ 已吸收（2026-12-01） | thefuck/rules/git_clone_missing.py |
| zhifei PR #1（ProfessorTom） | README 链接标记修复（坏图改正文链接） | ✅ 已合并（2026-12-06） | README.md |
| zhifei PR #2（ProfessorTom，上游 #777） | 与已吸收 #777 重复 | ⛔ 关闭（重复，2026-12-06，回帖致谢） | — |
| zhifei PR #3（ProfessorTom，上游 #804） | 指出 #804 实未落码（分诊表已定处置但未吸收） | 🕓 保持开放（2026-12-06 回帖致谢，吸收候令） | — |
- **2026-12-01** — 第九批重构吸收（宗源令「继续吸收重构批次7个PR收尾」）：重构桶 7 PR 全部收口——吸收 7（#873 yield from、#964 dnf uninstall→remove（原 PR 语法错误按意图重写）、#987 brew 辅助函数迁 specific/brew.py（保留本仓路径与完整兜底清单，原 PR 环境依赖测试不采纳）、#995 调试日志瘦身、#1297 upper_to_lower_case 新规则（原 PR 测试 cd 用例必挂已修）、#1311 git_direct_commit 新规则、#1331 圈复杂度重构）。全量回归 **2176 passed / 47 skipped**（净增 14 用例：新规则 10+3、dnf 映射 1）。**分诊矩阵 156 个 PR 至此全部收口**。

> 锚定更正（2026-12-06）：安全桶原记「28 PR 全部收口」，复核发现 #804（afwilkin，Fix git commit）实未落码，本账本原无其条目。更正为 27/28 已落码，#804 待吸收候令。触发来源：ProfessorTom zhifei PR #3 与上游 #1638 批评。

- **2026-12-07** — 上游 #1006（moore3071，Fallback to su if sudo doesn't exist）按 scorphus 审查意见补齐收尾（宗源令「按他的要求全部补齐，全面测试收尾」）：su.py 改用 `@for_app('sudo')`（采纳 scorphus 建议，替换手写 script_parts 守卫，空命令建议 `su -c ""` 的边角随之消除）；fish（< 3.0）`and` 链式命令行为以测试固化；test_su.py / test_sudo.py 按 scorphus 要求全量参数化并补齐 script_parts、`&&` 链式与已加 sudo 前缀守卫覆盖。全量回归 **2194 passed / 47 skipped**，flake8 干净。触发来源：ProfessorTom zhifei PR #3 指出 #1006 原样合入未落实审查意见。
| 上游 #1006（moore3071） | su 规则（sudo 缺失时回退 su），按 scorphus 审查意见补齐后收口 | ✅ 已吸收并补齐（2026-12-07，提交 8d6d139） | thefuck/rules/su.py + tests/rules/test_su.py、test_sudo.py |
