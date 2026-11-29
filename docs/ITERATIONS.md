# 十轮问题驱动迭代

基线：v0.2.4。范围仅本地与 GitHub；不连接或修改 Steam Deck，不创建定时任务。
每轮必须有实际发现的问题、修复及对应验证；仅改版本号不计一轮。

| 轮次 | 版本 | 已复现问题与修复 | 验证 |
| --- | --- | --- | --- |
| 1 | v0.2.5 | 更新状态读取恢复后清除旧错误提示 | UpdatePanel 11项、类型检查、通用及TS复审通过；先红后绿 |
| 2 | v0.2.6 | 更新重启检查与设置保存一致性 | updates 53项、Ruff、通用及Python复审通过；先红后绿 |
| 3 | v0.2.7 | 阻止过期账号绑定请求覆盖解绑及新账号 | Nexus 23项、Ruff、通用及Python复审通过；并发回归先红后绿 |
| 4 | v0.2.8 | 统一运行文件清单并拒绝残缺更新包 | updates/release 68项、Ruff、通用及Python复审通过；8项先红后绿 |
| 5 | v0.2.9 | 加强账号凭据与签名下载链接脱敏检查 | release 25项、135文件隐私扫描、通用及Python复审通过；17项先红后绿 |
| 6 | v0.2.10 | 修复卸载与初始化取消的后台清理和协议恢复 | plugin 20项、Ruff、通用及Python复审通过；晚到/重复取消/删除顺序先红后绿 |
| 7 | v0.2.11 | 保持恢复错误和资源MOD前置状态一致 | service/recovery/consistency 30项、Ruff、双复审通过；真实事务及并发先红后绿 |
| 8 | v0.2.12 | 去重Nexus回调并隔离失效游戏等待任务 | service/nxm 25项、Ruff、双复审通过；3项回调回归先红后绿 |
| 9 | v0.2.13 | 严格校验网络响应并清理进度异常资源 | network 51项、Ruff、双复审通过；截断/文件句柄/合法HTTP空白先红后绿 |
| 10 | v0.2.14 | 刷新独立状态并淘汰失效游戏与旧安装操作 | 全后端810项及前端184项、91.14%覆盖率、类型/构建/Ruff/audit、通用及TS复审通过 |

发行规则：中间版本作为预发布快照，最终版本通过全部检查后进入正式更新源。
安装仍由用户通过 Decky 原生确认完成，开发过程不会远程安装。

## v0.3.0 追加改进

- 实际RPC复现暂停下载阻止插件更新，回归覆盖StateFlags 6/516/550及活跃/未知维护；MOD写入保护不放松。界面展示经过脱敏的明确原因。
- 新增113款游戏244条分版本研究路线，145款目录保持旧身份；候选方案不自动获得文件权限。
- 5类受限方案先写失败回归，独立审查后移除无法可靠判断分支的RE加载器自动安装，补齐SMAPI注释/依赖与Bethesda跨游戏防线。
- 安装指南、方法、来源按需展开；选择方式贯穿导入/下载/NXM，保留预览与可撤销部署。目录间重叠及损坏指南均有回归。

本轮本地检查：后端899通过、2平台跳过，覆盖率91.29%；前端224通过，类型/Ruff/依赖审计通过。独立审查发现并修复旧身份丢暂停状态、官方来源误拦截与深嵌套损坏指南异常。

## v0.3.1 安装状态与 MOD 操作

- 复现：手动扫描发现目录断开后，已展开 MOD 的禁用和卸载按钮仍可用；并行游戏列表和详情轮询还会用旧安装快照重新开启操作。后端仍拒绝失效目录写入，未发现文件损坏。
- 修复：已安装 MOD 操作统一检查安装状态、绝对目录和目录错误；安装身份冲突时丢弃详情，待重新确认；运行或 Steam 维护状态任一读取为真都保留保护。手动发现另一安装也清除旧操作。
- 回归：先复现11项失败再修复；覆盖断盘、卸载、目录错误、路径/AppID/Build变化、两种快照顺序、运行/维护保护与独立读取失败。
- 检查：前端238项、后端899项通过（2项平台跳过），后端覆盖率91.29%；类型、构建、Ruff和依赖审计通过。通用与TypeScript独立审阅通过；Linux发行检查及设备更新验证另行执行，不以单元测试代替。

## Console-language localization

- Trigger: the original interface and bundled guidance used Chinese regardless of the Steam console language; a translation-only build would instead remove Chinese for Chinese-language users.
- Change: preserve the exact original Chinese keys/data and provide English for every non-Chinese or unknown console locale. A Steam-language startup gate confirms the same language with the backend before any data panel mounts. A language-neutral pending placeholder prevents a transient English label on a Chinese console.
- Presentation only: fixed interface/backend messages and bundled guide/catalog prose are localized. Game/mod/user/source text, identifiers, protocol values, operational paths, deployment/rollback rules, account storage, update source, signing keys, and TLS checks are unchanged. Cached messages and background workers share the selected locale.
- Regression: added locale alias/fallback, startup ordering/retry, Chinese panel, cached-error, worker-message, guide/catalog, and dynamic-data preservation checks. The new backend tests initially failed before the localization implementation; the loading-placeholder regression failed before the language-neutral fix.
- Review: independent frontend/backend/data review found no deployment, identity, or security changes. Original catalog/guide bytes and protected legacy hashes are restored, while translations are supplied at presentation time.
- Local backend checks on Python 3.12: 923 passed; the existing empty-CA fixture fails its precondition because this host retains one CA. The same test fails on untouched pinned upstream commit `153cb76e828db27acb4847c54cd056c8116536c1`. TLS verification and the regression test remain intact. Frontend/build/package results are recorded in the accompanying verification report.
- All checks use disposable local fixtures. No Steam Deck, live game installation, user account, or Decky frozen runtime was accessed or validated.
