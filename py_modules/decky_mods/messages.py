"""Reviewed English translations; Chinese keys preserve the upstream wording."""

MESSAGES: dict[str, str] = {
    "BepInEx 完整 plugins 目录": "BepInEx complete plugins folder",
    "Bethesda 标准 Data 资源": "Bethesda standard Data resources",
    "Cyberpunk archive 资源": "Cyberpunk archive resources",
    ("DeckyMods 应以普通 Deck 用户运行，请检查完整 ZIP 的无 root 标记"): (
        "DeckyMods must run as the regular Deck user. Check that the complete ZIP has no root flag."
    ),
    "GitHub 正式发布": "Official upstream GitHub release",
    "MOD 下载不完整，请重新下载": "The mod download is incomplete. Download it again.",
    "MOD 下载为空，请重新下载": "The mod download is empty. Download it again.",
    ("MOD 下载失败或磁盘空间不足，请重试"): (
        "The mod download failed or the disk has insufficient space. Please try again."
    ),
    ("MOD 与已管理文件存在大小写冲突，请统一文件名后重试"): (
        "The mod conflicts with a managed filename by case. Use consistent filenames and try again."
    ),
    "MOD 内含重复目标文件": "The mod contains duplicate destination files.",
    "MOD 包包含不安全文件名": "The mod archive contains an unsafe filename.",
    "MOD 包包含不安全路径": "The mod archive contains an unsafe path.",
    "MOD 包包含多个可选目录或互斥版本，请单独导入所需版本": (
        "The mod archive contains multiple optional folders or mutually exclusive "
        "versions. Import the required version separately."
    ),
    "MOD 包包含多个可选目录，请先选择并单独导入所需版本": (
        "The mod archive contains multiple optional folders. Select the required "
        "version and import it separately."
    ),
    "MOD 包包含大小写冲突的文件或目录，请统一后重新导入": (
        "The mod archive contains case-conflicting files or folders. Use consistent "
        "names and import again."
    ),
    "MOD 包包含系统目录或应用安装包，请仅导入作者要求放入游戏根目录的文件": (
        "The mod archive contains system folders or an application installer. Import "
        "only the files the author says belong in the game root."
    ),
    ("MOD 包包含重复或大小写冲突的文件"): (
        "The mod archive contains duplicate files or case-conflicting names."
    ),
    ("MOD 包包含重复或大小写冲突的目标文件"): (
        "The mod archive contains duplicate destination files or case-conflicting names."
    ),
    "MOD 包包含重复部署文件": "The mod archive contains duplicate deployment files.",
    ("MOD 包包含链接或特殊文件，无法安全安装"): (
        "The mod archive contains links or special files and cannot be installed safely."
    ),
    "MOD 包包含错误游戏目录或多个可选层级，请只导入所选游戏的单一版本": (
        "The mod archive contains the wrong game folder or multiple optional folder "
        "levels. Import one version for the selected game only."
    ),
    ("MOD 包包含隐藏路径，请移除后重新导入"): (
        "The mod archive contains hidden paths. Remove them and import again."
    ),
    ("MOD 包文件过多，请拆分后导入"): (
        "The mod archive contains too many files. Split it before importing."
    ),
    ("MOD 包混合多种目录结构，请导入单一资源包"): (
        "The mod archive mixes multiple folder layouts. Import one resource pack at a time."
    ),
    ("MOD 包目录与所选游戏不匹配，请选择正确游戏"): (
        "The archive folder does not match the selected game. Select the correct game."
    ),
    "MOD 名称不能超过 120 个字符": "The mod name cannot exceed 120 characters.",
    "MOD 名称须为 1～120 个字符": "The mod name must contain 1–120 characters.",
    ("MOD 含越界、隐藏或不兼容的文件路径，已拒绝"): (
        "The mod contains an out-of-bounds, hidden, or incompatible file path and was rejected."
    ),
    "MOD 子目录结构不完整；配置合并、DLC 或外部工具请按单独说明处理": (
        "The mod subfolder structure is incomplete. Follow separate instructions for "
        "configuration merging, DLC, or external tools."
    ),
    ("MOD 对象或原文件备份校验失败，已停止操作"): (
        "A mod object or original-file backup failed verification. The operation stopped."
    ),
    ("MOD 对象或原文件备份缺失，已停止操作"): (
        "A mod object or original-file backup is missing. The operation stopped."
    ),
    "MOD 对象或备份的类型无效": "Invalid mod-object or backup type.",
    ("MOD 已卸载或不存在，请刷新列表"): (
        "The mod was uninstalled or no longer exists. Refresh the list."
    ),
    "MOD 或文件编号必须是正整数": "Mod and file IDs must be positive integers.",
    "MOD 文件超过下载大小限制": "The mod file exceeds the download size limit.",
    "MOD 文件路径无效": "Invalid mod file path.",
    ("MOD 暂存文件已变更或无法读取，请重新导入"): (
        "Staged mod files changed or could not be read. Import again."
    ),
    "MOD 暂存目录无效，请重新导入": "Invalid mod staging folder. Import the archive again.",
    ("MOD 暂存目录无法完整读取，请重新导入"): (
        "The mod staging folder could not be read completely. Import again."
    ),
    "MOD 混有未适配文件、加载器或安装器；请按作者说明分开安装": (
        "The mod mixes unmapped files, loaders, or installers. Install them "
        "separately following the author instructions."
    ),
    ("MOD 目标包含符号链接，请先检查游戏目录"): (
        "The mod destination contains a symbolic link. Check the game folder first."
    ),
    ("MOD 目标目录包含链接或文件冲突"): (
        "The mod destination folder contains a link or a file conflict."
    ),
    ("MOD 目标目录存在链接或文件冲突"): (
        "The mod destination folder contains a link or a file conflict."
    ),
    "MOD 记录不存在，请刷新": "The mod record no longer exists. Refresh the list.",
    "MOD 记录编号无效": "Invalid mod-record ID.",
    "MOD 说明信息无效": "Invalid mod-description data.",
    "MOD 资源路径不完整": "The mod resource path is incomplete.",
    "MOD 路径与游戏现有文件大小写不同，请统一后重新导入": (
        "A mod path differs from an existing game file only by case. Use consistent "
        "names and import again."
    ),
    ("MOD 路径需要规范化，请整理压缩包后重新导入"): (
        "The mod path needs normalization. Correct the archive layout and import again."
    ),
    "Mods/<manifest 所在目录>": "Mods/<manifest directory>",
    ("NXM 下载授权格式无效，请重新在 Nexus 网页确认下载"): (
        "Invalid NXM download authorization. Confirm the download on the Nexus website again."
    ),
    ("NXM 关联必须安装在当前用户的主目录中"): (
        "The NXM association must be installed inside the current user's home folder."
    ),
    "NXM 关联目录不安全": "The NXM association folder is unsafe.",
    "NXM 安装路径包含不支持的字符": "The NXM installation path contains unsupported characters.",
    "NXM 开关参数无效": "Invalid NXM toggle value.",
    "NXM 接收仅支持 SteamOS/Linux 普通用户；仍可导入本地压缩包": (
        "The NXM receiver supports regular SteamOS/Linux users only. Local archives "
        "can still be imported."
    ),
    "NXM 接收程序缺失，请重新安装 DeckyMods": "The NXM receiver is missing. Reinstall DeckyMods.",
    ("NXM 设置目录必须位于当前用户的主目录中"): (
        "The NXM settings folder must be inside the current user's home folder."
    ),
    ("NXM 链接与所选游戏不同，请切换到对应游戏"): (
        "The NXM link is for another game. Switch to the corresponding game."
    ),
    "Nexus MOD 信息格式无效": "Invalid Nexus mod-information format.",
    ("Nexus MOD 或文件不存在，可能已被作者删除"): (
        "The Nexus mod or file does not exist. It may have been removed by its author."
    ),
    "Nexus 下载跳转次数过多": "The Nexus download exceeded the redirect limit.",
    ("Nexus 域名解析到了非公网地址，已阻止请求"): (
        "The Nexus domain resolved to a non-public address. The request was blocked."
    ),
    "Nexus 拒绝访问：请检查账号权限，普通会员请重新在网页确认下载": (
        "Nexus denied access. Check account permissions. Free members should confirm "
        "the download on the website again."
    ),
    ("Nexus 描述暂时无法读取，已保留本地说明"): (
        "The Nexus description is temporarily unavailable. The local description was preserved."
    ),
    "Nexus 文件信息格式无效": "Invalid Nexus file-information format.",
    ("Nexus 服务暂时不可用，请稍后重试"): (
        "The Nexus service is temporarily unavailable. Please try again later."
    ),
    "Nexus 本地设置不安全或太大": "Local Nexus settings are unsafe or too large.",
    "Nexus 本地设置不安全或无法读取": "Local Nexus settings are unsafe or unreadable.",
    "Nexus 本地设置无效，请重新绑定": "Invalid local Nexus settings. Bind your account again.",
    "Nexus 本地设置格式无效，请重新绑定": "Invalid local Nexus settings. Bind your account again.",
    ("Nexus 没有返回可用下载地址，请重新在网页确认下载"): (
        "Nexus returned no usable download address. Confirm the download on the website again."
    ),
    "Nexus 登录失效，请重新绑定 API Key": "Nexus authentication expired. Bind the API key again.",
    "Nexus 登录验证缺少账号名称": "Nexus account verification did not include an account name.",
    "Nexus 登录验证返回无效数据": "Nexus account verification returned invalid data.",
    ("Nexus 私有目录不安全，请检查文件权限"): (
        "The private Nexus folder is unsafe. Check its permissions."
    ),
    ("Nexus 网页下载授权已过期，请重新点击 Download with Manager"): (
        "The Nexus website download authorization expired. Click Download with Manager again."
    ),
    "Nexus 请求过于频繁，请稍后重试": "Too many Nexus requests. Please try again later.",
    ("Nexus 返回了不受信任的下载地址，已阻止请求"): (
        "Nexus returned an untrusted download address. The request was blocked."
    ),
    ("Nexus 返回了异常跳转，已阻止请求"): (
        "Nexus returned an unexpected redirect. The request was blocked."
    ),
    "Nexus 返回的 MOD 编号不匹配": "Nexus returned a different mod ID.",
    ("Nexus 返回的 MOD 编号不匹配，已保留本地说明"): (
        "Nexus returned a different mod ID. The local description was preserved."
    ),
    ("Nexus 返回的数据无效或连接中断"): (
        "Nexus returned invalid data or the connection was interrupted."
    ),
    "Nexus 返回的数据过大": "Nexus returned too much data.",
    "Nexus 返回的数据长度无效或过大": "Nexus returned an invalid or excessive data length.",
    ("PAK 与普通文件的目标冲突，请分别安装"): (
        "A PAK and an ordinary file have conflicting destinations. Install them separately."
    ),
    ("PAK 包不完整，.pak/.ucas/.utoc 必须保留对应文件"): (
        "The PAK pack is incomplete. Keep the corresponding .pak/.ucas/.utoc files together."
    ),
    "RE PAK 补丁数量超过已适配范围": "The number of RE PAK patches exceeds the supported range.",
    "RE4 原版 UHD 的 re4_tweaks 位于 Bin32；如使用它，需要独立安装对应加载器及 dinput8 启动项。": (
        "The original RE4 UHD uses re4_tweaks in Bin32. If you use it, install the "
        "corresponding loader and dinput8 launch options separately."
    ),
    "RE9 PAK 需要支持 PAK Directory Loading 的新版 REFramework；完全重启游戏后生效。": (
        "RE9 PAK files need a recent REFramework version supporting PAK Directory "
        "Loading. Fully restart the game for changes to take effect."
    ),
    ("REFramework plugins 目录仅支持 DLL 插件"): (
        "The REFramework plugins folder supports DLL plugins only."
    ),
    ("REFramework 包仅支持 autorun 脚本和 plugins DLL 目录"): (
        "REFramework packages support only autorun scripts and plugins DLL folders."
    ),
    "REFramework 资源加载设置": "REFramework resource-loading settings",
    "REFramework 配置包含空字符": "The REFramework configuration contains null characters.",
    ("REFramework 配置存在重复或无效的资源加载选项"): (
        "The REFramework configuration has duplicate or invalid resource-loading options."
    ),
    ("REFramework 配置格式无效，请手动检查"): (
        "Invalid REFramework configuration format. Review it manually."
    ),
    ("REFramework 配置编码无效，请手动检查"): (
        "Invalid REFramework configuration encoding. Review it manually."
    ),
    "SMAPI 包包含多个目录或未识别文件，请单独导入所需版本": (
        "The SMAPI archive contains multiple folders or unrecognized files. Import "
        "the required version separately."
    ),
    "SMAPI 包必须包含一个明确的 manifest.json；可选版本和整合包请先拆分": (
        "The SMAPI archive must contain one unambiguous manifest.json. Split "
        "optional versions and modpacks first."
    ),
    ("SMAPI 包缺少清单指定的插件 DLL"): (
        "The SMAPI archive is missing the plugin DLL specified in its manifest."
    ),
    "SMAPI 单个 MOD / Content Pack": "SMAPI single mod / Content Pack",
    ("SMAPI 清单 JSON 无效、注释未闭合或包含重复键"): (
        "The SMAPI manifest JSON is invalid, contains an unclosed comment, or has duplicate keys."
    ),
    "SMAPI 清单依赖列表无效或过多": "The SMAPI dependency list is invalid or too long.",
    ("SMAPI 清单依赖必须包含明确的 UniqueID"): (
        "Each SMAPI manifest dependency must specify a UniqueID."
    ),
    "SMAPI 清单依赖的 IsRequired 字段无效": "A SMAPI dependency has an invalid IsRequired field.",
    "SMAPI 清单含不兼容的 UniqueID": "The SMAPI manifest contains an incompatible UniqueID.",
    ("SMAPI 清单必须明确指定 EntryDll 或 ContentPackFor 其中一个"): (
        "The SMAPI manifest must specify exactly one of EntryDll or ContentPackFor."
    ),
    ("SMAPI 清单指定的插件 DLL 路径无效"): (
        "The plugin DLL path specified in the SMAPI manifest is invalid."
    ),
    ("SMAPI 清单的身份、版本或依赖字段无效"): (
        "The SMAPI manifest has an invalid identity, version, or dependency field."
    ),
    "SMAPI 清单过大": "The SMAPI manifest is too large.",
    "Steam 尚未保存预期的启动选项，请重试；原始备份已保留。": (
        "Steam has not saved the expected launch options. Try again; the original "
        "backup was preserved."
    ),
    "Steam 本地安装清单验证；未进行 MOD 硬件兼容性测试。": (
        "Verified against the local Steam installation manifest. No mod "
        "hardware-compatibility test was performed."
    ),
    ("Steam 正在更新或验证游戏，请等待完成后再修改 MOD"): (
        "Steam is updating or verifying the game. Wait for it to finish before changing mods."
    ),
    ("Steam 正在更新或验证游戏，请等待完成后重试"): (
        "Steam is updating or verifying the game. Wait for it to finish and try again."
    ),
    "Steam 游戏 {v0}": "Steam game {v0}",
    ("Steam 游戏库清单数量过多，扫描已达到安全上限"): (
        "There are too many Steam library manifests. The scan reached its safety limit."
    ),
    "Steam 游戏身份无效": "Invalid Steam game identity.",
    ("natives 资源包目录不完整或包含不支持的安装文件"): (
        "The natives resource folder is incomplete or contains unsupported installation files."
    ),
    ("pak_mods 目录仅支持以小写 .pak 结尾的资源包"): (
        "The pak_mods folder supports only resource packs ending in lowercase .pak."
    ),
    ("{v0} {v1}{v2}（来自清单，未验证是否已安装及版本）"): (
        "{v0} {v1}{v2} (from the manifest; installation and version were not verified)"
    ),
    ("{v0} 的 Steam 安装清单或目录无效"): (
        "The Steam installation manifest or folder for {v0} is invalid."
    ),
    ("{v0} 至少 {v1}（来自清单，未验证当前版本）"): (
        "{v0} at least {v1} (from the manifest; the installed version was not verified)"
    ),
    "上次任务被中断，原文件与备份保留；请重试": (
        "The previous task was interrupted. Original files and backups were "
        "preserved. Please try again."
    ),
    ("上次启动项操作尚未完成，请先重试上次操作。"): (
        "The previous launch-option operation is unfinished. Retry that operation first."
    ),
    "上次日志为旧非 RT 分支，需要该分支的旧版 REFramework，不能使用当前通用版。": (
        "The previous log is from an older non-RT branch. It needs the older "
        "REFramework build for that branch, not the current universal build."
    ),
    ("上次运行日志无法安全读取，请检查权限"): (
        "The previous-run log could not be read safely. Check permissions."
    ),
    "下载任务记录无法读取，请保留私有设置目录后检查磁盘": (
        "Download-task records could not be read. Preserve the private settings "
        "folder before checking the disk."
    ),
    "下载已取消": "Download cancelled.",
    "下载接收暂不可用；请检查设置或使用本地压缩包导入": (
        "The download receiver is temporarily unavailable. Check its settings or "
        "import a local archive."
    ),
    ("下载目标已存在，请重新开始下载"): (
        "The download destination already exists. Start the download again."
    ),
    "不会删除或重命名 LFS、解包归档、修改 EXE；需要这些操作的 MOD 不在自动安装范围内。": (
        "LFS files are not deleted or renamed, archives are not unpacked, and EXEs "
        "are not modified. Mods requiring those operations are outside automatic "
        "installation support."
    ),
    "不执行 FOMOD、安装脚本扩展器或自动修改插件载入顺序；ESP/ESM/ESL 与游戏运行时必须匹配。": (
        "This does not run FOMOD, install script extenders, or change plugin load "
        "order automatically. ESP/ESM/ESL files must match the game runtime."
    ),
    ("不能将容器、Steam 资料或插件目录作为游戏根目录"): (
        "A container, Steam data folder, or plugin folder cannot be used as the game root."
    ),
    "中断操作留下外部修改的原文件，恢复前需解决冲突": (
        "The interrupted operation left an externally changed original file. Resolve "
        "the conflict before recovery."
    ),
    (
        "仅 .archive 和配套 .archive.xl；XL 需要作者指定的 "
        "ArchiveXL。REDmod、CET、RED4ext 另用专用工具。"
    ): (
        "Only .archive and accompanying .archive.xl files are supported. XL files "
        "require the ArchiveXL version specified by the author. Use dedicated tools "
        "for REDmod, CET, and RED4ext."
    ),
    "仅按所选方案部署文件，尚未进行该游戏的 Steam Deck 实机验证。": (
        "Files are deployed only according to the selected method. This game has not "
        "been tested on a physical Steam Deck."
    ),
    "仅支持已适配资源文件；DLL、脚本、安装器和补丁程序需要专用安装": (
        "Only mapped resource files are supported. DLLs, scripts, installers, and "
        "patch programs need dedicated installation."
    ),
    "仅支持明确的 Data 目录或标准数据文件；FOMOD/加载器请按专用说明处理": (
        "Only an explicit Data folder or standard data files are supported. Follow "
        "dedicated instructions for FOMOD or loaders."
    ),
    "仅支持普通 PAK 资源包；脚本、安装器、存档和配置包需要专用适配": (
        "Only ordinary PAK resource packs are supported. Scripts, installers, saves, "
        "and configuration packs need a dedicated mapping."
    ),
    ("仅未适配游戏可以手动设置根目录"): (
        "Only games without a dedicated mapping can use a manually selected game root."
    ),
    "仅检测到 BepInEx 核心文件；未验证 Mono/IL2CPP、平台架构或版本是否匹配。": (
        "Only the BepInEx core files were detected. Mono/IL2CPP, platform "
        "architecture, and version compatibility were not verified."
    ),
    "仅检测到 SMAPI 入口文件；未验证已安装的 SMAPI、游戏版本或依赖。": (
        "Only the SMAPI entry file was detected. The installed SMAPI version, game "
        "version, and dependencies were not verified."
    ),
    "仅自动管理已存在的资源文件替换；安装结构已检查，尚未逐款进行 Steam Deck 游戏内验证。": (
        "Only replacement of existing resource files is managed automatically. The "
        "installation layout was checked; individual games have not been verified "
        "in-game on Steam Deck."
    ),
    "任务不存在，请刷新列表": "The task no longer exists. Refresh the list.",
    "任务失败，原游戏文件和已保存备份保留；请检查磁盘后重试": (
        "The task failed. Original game files and saved backups were preserved. "
        "Check the disk and try again."
    ),
    "任务已取消": "Task cancelled.",
    "任务状态已变化，请刷新后重试": "The task state changed. Refresh and try again.",
    ("任务队列已满，请先完成或取消已有任务"): (
        "The task queue is full. Complete or cancel existing tasks first."
    ),
    "其他已安装游戏": "Other installed games",
    "内容框架": "Content framework",
    ("准备修改的配置被外部修改，已保留新内容"): (
        "The configuration was changed externally. The new contents were preserved."
    ),
    "前置加载器、启动项和版本兼容性须按作者说明配置；仅列出游戏不代表已验证 MOD 兼容性。": (
        "Configure prerequisite loaders, launch options, and version compatibility "
        "according to the author instructions. Listing a game does not establish mod "
        "compatibility."
    ),
    ("前置配置不是普通文件或过大，请手动核对"): (
        "The prerequisite configuration is not a regular file or is too large. Review it manually."
    ),
    ("前置配置被外部修改，请重新检查"): (
        "The prerequisite configuration changed externally. Check it again."
    ),
    (
        "包内包含 DLL/ASI/SO 加载器：游戏可能执行这些文件；请确认来源、版本和作者"
        "要求的启动项，插件不会执行安装器。"
    ): (
        "The archive contains DLL/ASI/SO loaders, which the game may execute. "
        "Confirm their source, version, and required launch options. The plugin does "
        "not execute installers."
    ),
    "包内存在该安装方式不支持的目录或文件，请单独导入需要的版本": (
        "The archive contains folders or files unsupported by this method. Import "
        "the required version separately."
    ),
    "单个 MOD 文件超过大小限制": "A single mod file exceeds the size limit.",
    "压缩包不是普通文件": "The archive is not a regular file.",
    "压缩包包含多个资源包，预览中的所有资源包都会启用；请确认不是互斥版本。": (
        "The archive contains several resource packs. All packs in the preview will "
        "be enabled; confirm that they are not mutually exclusive versions."
    ),
    "压缩包包含多个运行时或游戏版本目录；请单独导入作者指定的版本": (
        "The archive contains multiple runtime or game-version folders. Import only "
        "the version specified by the author."
    ),
    ("压缩包包含重复或大小写冲突的路径"): (
        "The archive contains duplicate paths or case-conflicting names."
    ),
    ("压缩包包含链接或特殊文件，已拒绝"): (
        "The archive contains links or special files and was rejected."
    ),
    ("压缩包在读取中发生变化，请下载完成后重试"): (
        "The archive changed while being read. Wait for the download to finish and try again."
    ),
    "压缩包大小必须在 0～10 GiB 之间": "The archive size must be between 0 and 10 GiB.",
    "压缩包大小超过 10 GiB 限制": "The archive exceeds the 10 GiB size limit.",
    "压缩包或新的解包目录无效": "Invalid archive or new extraction folder.",
    "压缩包指向 Steam 库或 Proton 前缀；根目录模式仅管理所选游戏内部的文件": (
        "The archive targets a Steam library or Proton prefix. Game-root mode "
        "manages only files inside the selected game."
    ),
    ("压缩包损坏、加密或格式不受支持"): (
        "The archive is damaged, encrypted, or in an unsupported format."
    ),
    "压缩包文件名编码不受支持": "The archive filename encoding is not supported.",
    "压缩包文件大小无效": "Invalid archive file size.",
    "压缩包文件数量超过限制": "The archive contains more files than allowed.",
    ("压缩包明确属于另一个游戏，不能应用当前 Data 方案"): (
        "The archive clearly belongs to another game. The selected Data method cannot be applied."
    ),
    "压缩包有多个 modinfo.ini，未猜测使用哪个 MOD 的信息": (
        "The archive contains multiple modinfo.ini files. The plugin did not guess "
        "which mod information to use."
    ),
    "压缩包没有可安装文件": "The archive contains no installable files.",
    "压缩包没有可安装的普通文件": "The archive contains no installable regular files.",
    "压缩包类型、所有者或链接状态发生变化": "The archive type, owner, or link status changed.",
    ("压缩包须位于当前用户的下载、文档或桌面目录"): (
        "The archive must be in the current user's Downloads, Documents, or Desktop folder."
    ),
    "只部署经过预览的文件；尚无该游戏的 Steam Deck 实机验证。": (
        "Only previewed files are deployed. This game has not been verified on a "
        "physical Steam Deck."
    ),
    "启动选项含复杂命令、重复配置或不兼容 DLL 设置，请先手动检查；原设置未更改。": (
        "Launch options contain complex commands, repeated configuration, or "
        "incompatible DLL settings. Review them manually first. Existing settings "
        "were not changed."
    ),
    "启动选项已在外部更改，已停止自动恢复或覆盖，请先在 Steam 属性中检查。": (
        "Launch options changed externally. Automatic restoration or overwrite "
        "stopped. Review them in Steam Properties first."
    ),
    ("启动选项文本无效，请在 Steam 属性中检查设置。"): (
        "Invalid launch-option text. Review the settings in Steam Properties."
    ),
    "启动项备份或记录无效，请保留备份并联系维护者；没有修改 Steam 设置。": (
        "Launch-option backups or records are invalid. Preserve the backups and "
        "contact the maintainer. Steam settings were not changed."
    ),
    ("启动项操作标识已失效，请重新检查。"): (
        "The launch-option operation identifier expired. Check again."
    ),
    "启动项私有目录不能经过符号链接，请检查插件数据目录。": (
        "The private launch-option path must not pass through symbolic links. Check "
        "the plugin data folder."
    ),
    "启用状态必须为布尔值": "The enabled state must be a boolean.",
    ("安全 DNS 仅允许查询官方 Nexus 与插件 GitHub 下载域名"): (
        "Secure DNS queries are limited to official Nexus and plugin GitHub download domains."
    ),
    ("安全 DNS 暂不可用，请检查代理或网络后重试"): (
        "Secure DNS is temporarily unavailable. Check the proxy or network and try again."
    ),
    ("安全 DNS 未返回可用的公网 IPv4 地址，请检查代理或网络"): (
        "Secure DNS returned no usable public IPv4 address. Check the proxy or network."
    ),
    "安装任务已失效，请重新导入": "The installation task expired. Import again.",
    ("安装已开始或任务已完成，请等待并在 MOD 列表管理"): (
        "Installation has started or the task is complete. Wait, then manage it from the mod list."
    ),
    ("安装指南数据无法验证，请重新安装完整插件包"): (
        "The installation-guide data could not be validated. Reinstall the complete plugin package."
    ),
    "安装方案无效，请重新选择": "Invalid installation method. Select it again.",
    "安装模式无效，请重新选择": "Invalid installation mode. Select it again.",
    "安装目录不完整，或包内包含多个互斥版本；请按说明分别导入": (
        "The installation layout is incomplete or contains mutually exclusive "
        "versions. Import each version separately according to its instructions."
    ),
    "安装预览已失效，请重新导入压缩包": "The install preview expired. Import the archive again.",
    "安装预览记录过多或太大，请保留 MOD 备份后检查状态库": (
        "Install-preview records are too numerous or too large. Preserve your mod "
        "backups before inspecting the state database."
    ),
    ("安装预览身份记录无效，请保留状态库后检查"): (
        "Invalid install-preview identity record. Preserve the state database before inspecting it."
    ),
    "导入已取消": "Import cancelled.",
    "将备份并覆盖预览中的原版资源；禁用或卸载时恢复，不能合并同一 ARC 内部的改动。": (
        "The original resources in the preview will be backed up and replaced, then "
        "restored on disable or uninstall. Changes inside the same ARC cannot be "
        "merged."
    ),
    "尚未检测到游戏根目录中的 REFramework dinput8.dll，不会自动添加启动项。": (
        "REFramework dinput8.dll was not found in the game root. No launch options "
        "will be added automatically."
    ),
    "尚未配置更新来源": "No update source configured",
    ("局域网更新来源不允许跳转，请填写直接地址"): (
        "Local-network update sources must not redirect. Enter the direct address."
    ),
    "局域网签名更新": "Signed local-network update",
    "巫师 3 标准 Mods 资源": "The Witcher 3 standard Mods resources",
    "已从 Steam 安装清单识别；尚无专用适配与已核实的 Nexus 游戏映射。": (
        "Recognized from the Steam installation manifest. No dedicated mapping or "
        "verified Nexus game mapping is available."
    ),
    "已有同名程序，拒绝覆盖 NXM 关联文件": (
        "An application with the same name already exists. The NXM association file "
        "was not overwritten."
    ),
    ("已适配游戏请使用其专用安装规则"): (
        "Use the dedicated installation rules for games with a mapping."
    ),
    "已验证安装结构；尚未在 Steam Deck 游戏内验证，游戏更新后可能需要匹配新版 MOD。": (
        "The installation layout was validated, but has not been tested in-game on "
        "Steam Deck. Game updates may require a matching mod update."
    ),
    "已验证安装结构；尚未在 Steam Deck 游戏内验证，游戏更新后需要匹配新版 MOD。": (
        "The installation layout was validated, but has not been tested in-game on "
        "Steam Deck. Game updates require matching mod updates."
    ),
    ("当前仅识别已安装且适配完成的 REFramework 游戏。"): (
        "Only installed REFramework games with a completed mapping are currently recognized."
    ),
    "当前文件系统不支持安全原子部署": "This filesystem does not support safe atomic deployment.",
    "当前没有可安装的更新": "No update is available to install.",
    "必需依赖": "Required dependency",
    (
        "必须已有匹配 Mono/IL2CPP、5/6 代及平台架构的 BepInEx；检测到 core "
        "文件仅代表存在，不代表版本兼容。"
    ): (
        "BepInEx matching Mono/IL2CPP, generation 5/6, and the platform architecture "
        "must already be installed. Detecting core files confirms their presence, "
        "not version compatibility."
    ),
    "必须已有匹配游戏版本的 SMAPI；安装预览列出清单声明的框架、依赖与最低版本，请先确认。": (
        "A version of SMAPI matching the game must already be installed. Check the "
        "frameworks, dependencies, and minimum versions declared in the manifest and "
        "shown in the install preview."
    ),
    ("恢复临时文件与记录不一致，已保留文件"): (
        "The recovery temporary file does not match its record. It was preserved."
    ),
    "恢复临时文件类型无效，已保留": "Invalid recovery temporary-file type. The file was preserved.",
    ("恢复临时文件读取中发生变化，已保留"): (
        "A recovery temporary file changed while being read. It was preserved."
    ),
    "恢复目标被外部修改，已保留现状和备份": (
        "The recovery destination changed externally. Its current contents and the "
        "backups were preserved."
    ),
    ("恢复被外部修改阻止，已保留文件和备份"): (
        "External changes blocked recovery. Files and backups were preserved."
    ),
    "恢复选项无效。": "Invalid restore option.",
    ("所选文件不属于这个 MOD，请重新查询文件列表"): (
        "The selected file does not belong to this mod. Fetch the file list again."
    ),
    ("所选游戏目录与另一个游戏相同或重叠"): (
        "The selected game folder matches or overlaps another game folder."
    ),
    ("手动游戏目录不能包含符号链接，请选择真实文件夹"): (
        "The manual game path must not contain symbolic links. Select the actual folder."
    ),
    ("手动游戏目录设置无效，请保留备份后检查设置"): (
        "Invalid manual game-folder setting. Preserve backups before checking the settings."
    ),
    "拒绝写入不安全的 Nexus 设置路径": "Refused to write to an unsafe Nexus settings path.",
    "插件会检查并合并 WINEDLLOVERRIDES 的 dinput8 参数；请查看游戏的“启动项”状态": (
        "The plugin checks and merges the dinput8 entry in WINEDLLOVERRIDES. See the "
        "launch-option status for the game."
    ),
    "插件初始化失败，请检查安装包、普通用户权限及私有设置目录": (
        "Plugin initialization failed. Check the installation package, regular-user "
        "permissions, and private settings folder."
    ),
    ("插件初始化资源未能关闭，请重新加载插件后重试"): (
        "Plugin initialization resources could not be closed. Reload the plugin and try again."
    ),
    ("插件协议关联未能恢复，请重新加载插件后重试"): (
        "The plugin protocol association could not be restored. Reload the plugin and try again."
    ),
    "插件已卸载，请重新打开插件后重试": "The plugin was uninstalled. Reopen it and try again.",
    "插件正在关闭，请重新打开后重试": "The plugin is shutting down. Reopen it and try again.",
    "插件正在初始化，请稍后重试": "The plugin is initializing. Please try again shortly.",
    "插件私有目录的类型或所有者无效": "Invalid private plugin-folder type or owner.",
    "插件缺少受信任的更新签名公钥，请重新安装正式包": (
        "The plugin is missing its trusted update-signing public key. Reinstall the "
        "official package."
    ),
    "操作已取消": "Operation cancelled.",
    "操作未完成，自动恢复遇到外部修改；已保留备份，请先恢复": (
        "The operation did not finish, and external changes blocked automatic "
        "recovery. Backups were preserved; complete recovery first."
    ),
    "操作未完成，请检查磁盘、权限和网络后重试；请勿删除备份": (
        "The operation did not finish. Check the disk, permissions, and network, "
        "then try again. Keep your backups."
    ),
    "文件备份标识损坏": "The file-backup identifier is damaged.",
    "文件被外部修改或存储设备不可用，恢复尚未完成": (
        "Files were changed externally or the storage device is unavailable. "
        "Recovery is not complete."
    ),
    ("方案产生重复目标，请单独选择所需版本"): (
        "The method produced duplicate destinations. Select the required version separately."
    ),
    "无法保存 Nexus 本地设置": "Could not save local Nexus settings.",
    ("无法保存更新设置，请检查剩余空间后重试"): (
        "Could not save update settings. Check free space and try again."
    ),
    "无法写入 NXM 关联文件": "Could not write the NXM association file.",
    ("无法准备更新，请检查网络和剩余空间后重试"): (
        "Could not prepare the update. Check the network and free space, then try again."
    ),
    ("无法创建 Nexus 私有目录，请检查文件权限"): (
        "Could not create the private Nexus folder. Check its permissions."
    ),
    "无法删除 Nexus 本地授权文件": "Could not delete the local Nexus authorization file.",
    "无法删除已读取的 Nexus 下载授权": "Could not delete a consumed Nexus download authorization.",
    "无法安全保存启动项备份，请检查插件数据目录权限和剩余空间。": (
        "Could not save the launch-option backup safely. Check plugin data-folder "
        "permissions and free space."
    ),
    ("无法安全保存游戏身份归属，请检查私有设置目录"): (
        "Could not save game-identity ownership safely. Check the private settings folder."
    ),
    ("无法安全复制压缩包，请检查权限、下载状态和空间"): (
        "Could not copy the archive safely. Check permissions, download status, and free space."
    ),
    "无法安全恢复 NXM 关联设置": "Could not restore the NXM association safely.",
    "无法安全检查游戏文件": "Could not inspect the game file safely.",
    ("无法安全解析公网地址，请检查代理或网络后重试"): (
        "Could not resolve a public address safely. Check the proxy or network and try again."
    ),
    ("无法安全读取前置配置，请检查链接和权限"): (
        "Could not read the prerequisite configuration safely. Check links and permissions."
    ),
    ("无法安全读取游戏目标，请检查权限和链接"): (
        "Could not read the game destination safely. Check permissions and links."
    ),
    "无法完整检查部分游戏进程；这些游戏暂时阻止安装以保护文件": (
        "Some game processes could not be inspected fully. Installation is "
        "temporarily blocked for those games to protect their files."
    ),
    ("无法检查其他游戏目录，请检查存储卡和文件权限"): (
        "Could not inspect other game folders. Check the storage card and file permissions."
    ),
    "无法解析 Nexus 域名，请检查网络": "Could not resolve the Nexus domain. Check the network.",
    ("无法设置 NXM 关联，请在 SteamOS 桌面模式重试"): (
        "Could not set the NXM association. Try again in SteamOS Desktop Mode."
    ),
    "无法读取 ZIP/7z/RAR，请检查文件、密码和系统 libarchive": (
        "Could not read the ZIP/7z/RAR archive. Check the file, password, and system "
        "libarchive installation."
    ),
    "无法读取所选压缩包": "Could not read the selected archive.",
    ("无法运行 xdg-mime，请在 SteamOS 桌面模式重试"): (
        "Could not run xdg-mime. Try again in SteamOS Desktop Mode."
    ),
    ("无法验证更新签名，请检查系统 OpenSSH 工具"): (
        "Could not verify the update signature. Check the system OpenSSH tools."
    ),
    "日志只证明上次运行情况；游戏或 MOD 更新后仍须核对作者的版本与前置要求。": (
        "The log describes the previous run only. After a game or mod update, check "
        "the author version and prerequisite requirements again."
    ),
    "旧引擎资源替换": "Legacy-engine resource replacement",
    "普通会员请先在 Nexus 网页登录并点击 Download with Manager；也可手动下载后导入压缩包": (
        "Free members must sign in on the Nexus website and click Download with "
        "Manager first. You can also download the archive manually and import it."
    ),
    ("暂存文件或目标目录已变化，请重新导入"): (
        "The staged files or destination folder changed. Import again."
    ),
    "更新下载不完整，请重新下载": "The update download is incomplete. Download it again.",
    ("更新安装包结构或权限校验失败，已保留当前插件"): (
        "Update-package layout or permissions failed validation. The current plugin was preserved."
    ),
    "更新数据格式无效": "Invalid update-data format.",
    "更新数据超过大小限制": "The update data exceeds the size limit.",
    "更新文件为空或超过大小限制": "The update file is empty or exceeds the size limit.",
    "更新文件名无效": "Invalid update filename.",
    "更新文件大小无效": "Invalid update-file size.",
    "更新文件校验失败，已保留当前插件，请重新检查更新": (
        "The update file failed verification. The current plugin was preserved. "
        "Check for updates again."
    ),
    "更新文件超过大小限制": "The update file exceeds the size limit.",
    "更新服务器地址无效": "Invalid update-server address.",
    "更新服务器跳转次数过多": "The update server exceeded the redirect limit.",
    "更新服务器返回了不受信任的跳转": "The update server returned an untrusted redirect.",
    ("更新服务器返回了不支持的压缩响应"): (
        "The update server returned an unsupported compressed response."
    ),
    "更新来源只支持此项目的 GitHub 发布地址或同一局域网的 HTTP 地址": (
        "Update sources are limited to this project's GitHub release address or an "
        "HTTP address on the same local network."
    ),
    "更新来源暂不可用，请检查来源地址和网络后重试": (
        "The update source is temporarily unavailable. Check its address and the "
        "network, then try again."
    ),
    "更新来源格式无效": "Invalid update-source format.",
    "更新校验值无效": "Invalid update checksum.",
    ("更新检查完成，但无法保存状态，请检查剩余空间"): (
        "The update check finished, but its state could not be saved. Check free space."
    ),
    "更新清单字段无效": "Invalid update-manifest fields.",
    "更新清单版本不受支持": "The update-manifest version is not supported.",
    "更新版本格式无效": "Invalid update-version format.",
    "更新签名或清单超过大小限制": "The update signature or manifest exceeds the size limit.",
    ("更新签名验证失败，已拒绝该更新"): (
        "Update-signature verification failed. The update was rejected."
    ),
    "更新缓存目录不安全": "The update-cache folder is unsafe.",
    ("更新设置无法读取，请重新保存更新来源"): (
        "Could not read update settings. Save the update source again."
    ),
    "未完成操作需要原游戏目录和版本，请插回原存储设备再恢复": (
        "The unfinished operation needs the original game folder and version. "
        "Reconnect the original storage device before recovery."
    ),
    "未找到 .archive 资源包；REDmod、脚本和框架请使用对应说明": (
        "No .archive resource pack was found. Follow the corresponding instructions "
        "for REDmod, scripts, and frameworks."
    ),
    ("未找到 BepInEx 插件 DLL；加载器和 patcher 需要单独处理"): (
        "No BepInEx plugin DLL was found. Loaders and patchers must be handled separately."
    ),
    ("未找到匹配的原版 PAK，不能确认游戏归档兼容性"): (
        "No matching original PAK was found. Game-archive compatibility cannot be confirmed."
    ),
    ("未找到可用游戏根目录，请自动定位或手动选择游戏文件夹"): (
        "No usable game root was found. Detect it automatically or select the game folder manually."
    ),
    "未找到可验证的游戏安装目录": "No verifiable game installation folder was found.",
    "未找到可验证的游戏安装目录，请先安装游戏并检查 Steam 存储设置": (
        "No verifiable game installation folder was found. Install the game and "
        "check Steam storage settings."
    ),
    "未找到唯一的 %command% 占位符，请先在 Steam 属性中检查启动选项。": (
        "No unique %command% placeholder was found. Review the launch options in "
        "Steam Properties first."
    ),
    "未找到唯一的原版目标文件或目录；不猜测路径，也不创建新资源文件": (
        "No unique original destination file or folder was found. Paths are not "
        "guessed and new resource files are not created."
    ),
    ("未找到所选游戏，请刷新 Steam 游戏库后重试"): (
        "The selected game was not found. Refresh the Steam library and try again."
    ),
    "未找到支持的 REFramework MOD 文件": "No supported REFramework mod files were found.",
    ("未找到支持自动配置的已安装游戏，请刷新游戏列表。"): (
        "No installed game supporting automatic configuration was found. Refresh the game list."
    ),
    ("未检测到有效 REFramework 加载器，请先安装匹配的官方版本。"): (
        "No valid REFramework loader was detected. Install the matching official version first."
    ),
    ("本地 MOD 说明属于其他游戏，未使用"): (
        "The local mod description belongs to another game and was not used."
    ),
    "本地 MOD 说明无法安全读取；游戏文件和 MOD 启用状态未改变": (
        "The local mod description could not be read safely. Game files and the mod "
        "enabled state were not changed."
    ),
    "本地 MOD 说明格式无效": "Invalid local mod-description format.",
    "本地压缩包不能经过符号链接": "The local archive path must not pass through symbolic links.",
    ("本地压缩包路径不能包含隐藏目录或越界路径"): (
        "The local archive path must not contain hidden folders or path traversal."
    ),
    "根目录安装必须先选择游戏": "Select a game before using game-root installation.",
    "根目录模式不支持安装器或可执行安装脚本；请导入安装后应放入游戏目录的文件": (
        "Game-root mode does not support installers or executable installation "
        "scripts. Import the files that belong in the game folder after installation."
    ),
    ("档案 modinfo.ini 无法安全读取，已保留 MOD 文件安装流程"): (
        "The archive modinfo.ini could not be read safely. Mod-file installation remains available."
    ),
    ("档案说明文件数量较多，仅检查了有界范围"): (
        "The archive contains many description files. Only a bounded selection was inspected."
    ),
    "档案说明文件无法安全读取，已保留 MOD 文件安装流程": (
        "An archive description file could not be read safely. Mod-file installation "
        "remains available."
    ),
    ("档案说明文件过大或类型不安全，未读取"): (
        "An archive description file is too large or has an unsafe type. It was not read."
    ),
    "档案说明文件过大，未读取": "An archive description file is too large and was not read.",
    ("检查更新失败，请检查网络和剩余空间后重试"): (
        "The update check failed. Check the network and free space, then try again."
    ),
    "检测到 FOMOD、安装器或可选版本目录；请先按作者说明选择单一根目录版本": (
        "FOMOD, an installer, or optional-version folders were detected. Follow the "
        "author instructions and select one game-root version first."
    ),
    "检测到 LogicMods 蓝图 MOD，需要对应加载器和专用安装方式": (
        "A LogicMods Blueprint mod was detected. It requires its corresponding "
        "loader and installation method."
    ),
    "检测到 REFramework，需要 Proton DLL 启动项；将保留已有插帧与其他参数。": (
        "REFramework was detected and needs Proton DLL launch options. Existing "
        "frame-generation and other arguments will be preserved."
    ),
    "检测到其它游戏的脚本扩展目录，请选择正确游戏与版本": (
        "A script-extender folder for another game was detected. Select the correct "
        "game and version."
    ),
    "检测到加载器文件不代表运行成功；请确认其来自官方 REFramework 且匹配当前游戏版本。": (
        "Finding the loader file does not confirm it ran successfully. Confirm that "
        "it is from the official REFramework project and matches the current game "
        "version."
    ),
    "检测到可执行安装脚本，请按作者说明手动处理后导入游戏文件": (
        "An executable installation script was detected. Follow the author "
        "instructions manually, then import the game files."
    ),
    "检测到后续外部启动项修改；可继续合并，为保留修改已禁止恢复旧备份。": (
        "Later external changes to launch options were detected. Merging can "
        "continue, but restoring the old backup is blocked to preserve those changes."
    ),
    "此 MOD 必须匹配 RT / 非 RT 游戏分支；目录名称不能证明版本兼容，请核对作者说明。": (
        "This mod must match the RT / non-RT game branch. A folder name does not "
        "prove version compatibility; check the author instructions."
    ),
    ("此 PAK 名称与已适配的游戏补丁格式不匹配"): (
        "This PAK name does not match the mapped game-patch format."
    ),
    "此 RE4 松散资源仍被 LFS 归档覆盖，需要作者指定的归档处理；未修改文件": (
        "This RE4 loose resource is still overridden by an LFS archive. Follow the "
        "archive handling specified by the author. No files were changed."
    ),
    ("此下载任务的安装模式不同，请先取消原任务"): (
        "This download task uses a different installation mode. Cancel the original task first."
    ),
    "此任务不能安装，请重新导入": "This task cannot be installed. Import again.",
    "此包包含安装器或可选安装脚本，请先选择作者提供的单一手动安装版本": (
        "This archive contains an installer or optional installation scripts. Select "
        "the single manual-install version provided by the author first."
    ),
    "此包包含未适配的根目录文件或安装器，不能自动覆盖游戏根目录": (
        "This archive contains unmapped root files or an installer. The game root "
        "cannot be overwritten automatically."
    ),
    "此包同时包含 PAK 和 natives 资源，二者覆盖优先级需以作者说明为准。": (
        "This archive contains both PAK and natives resources. Follow the author "
        "instructions for their override priority."
    ),
    "此安装方式尚未实现文件部署，请按方案说明使用对应工具": (
        "File deployment is not implemented for this method. Use the corresponding "
        "tool described in the instructions."
    ),
    "此文件对应多个游戏任务，请先取消多余任务再确认下载": (
        "This file matches tasks for multiple games. Cancel the extra tasks before "
        "confirming the download."
    ),
    "此文件已有其他安装模式的任务，请先完成或取消原任务": (
        "This file already has a task using a different installation mode. Complete "
        "or cancel the original task first."
    ),
    ("此方案不属于所选游戏，或需要使用外部工具"): (
        "This method does not belong to the selected game, or it requires an external tool."
    ),
    ("此方案需要专用工具，尚未实现文件部署"): (
        "This method needs a dedicated tool. File deployment is not implemented."
    ),
    (
        "此模式不会安装前置、合并配置或自动添加启动项；安装结构不代表兼容性，游戏"
        "版本和依赖仍须符合作者说明。"
    ): (
        "This mode does not install requirements, merge configuration, or add launch "
        "options automatically. The installation layout does not establish "
        "compatibility. The game version and dependencies must still match the "
        "author instructions."
    ),
    "此游戏分支未审核 ESL 支持，请使用匹配版本的 MOD": (
        "ESL support has not been reviewed for this game branch. Use a mod matching "
        "the game version."
    ),
    ("此游戏存在多个版本身份，请重新扫描后选择明确版本"): (
        "This game has multiple version identities. Scan again and select a specific version."
    ),
    (
        "此游戏尚无专用适配：只有作者明确要求解压到游戏根目录时才使用此选项。所有"
        "相对路径原样保留，不剥除外层目录；请核对文件预览。"
    ): (
        "This game has no dedicated mapping. Use this option only when the author "
        "explicitly says to extract into the game root.All relative paths are "
        "preserved, including outer folders. Review the file preview."
    ),
    "此游戏尚无已核实的 Nexus 映射，请按作者说明使用本地 ZIP 压缩包": (
        "This game has no verified Nexus mapping. Use a local ZIP archive following "
        "the author instructions."
    ),
    "此游戏尚无经过核实的安装指南；仅在作者明确要求时使用手动根目录安装。": (
        "No verified installation guide is available for this game. Use manual "
        "game-root installation only when explicitly required by the author."
    ),
    "此游戏尚无自动安装适配；请按作者说明准备本地压缩包，并明确选择根目录安装": (
        "This game has no automatic installation mapping. Prepare a local archive "
        "following the author instructions and explicitly select game-root "
        "installation."
    ),
    "此游戏尚未审核 Data 部署，请使用专用说明或手动根目录预览": (
        "Data deployment has not been reviewed for this game. Follow its dedicated "
        "instructions or use a manual game-root preview."
    ),
    "此游戏已有专用适配或身份无效，请使用对应的自动安装模式": (
        "This game already has a dedicated mapping or its identity is invalid. Use "
        "the corresponding automatic installation mode."
    ),
    ("此游戏已有管理中的 MOD；请先卸载这些 MOD，再改变目录"): (
        "This game has managed mods. Uninstall them before changing the folder."
    ),
    "此游戏或分支尚未审核 Data 部署，或游戏身份不一致": (
        "Data deployment has not been reviewed for this game or branch, or the game "
        "identity does not match."
    ),
    "此游戏或资源目录尚无可信的旧引擎替换适配": (
        "No verified legacy-engine replacement mapping is available for this game or "
        "resource folder."
    ),
    "此游戏未确认支持 pak_mods 目录，不能套用 RE9 加载方式": (
        "Support for pak_mods has not been confirmed for this game. The RE9 loading "
        "method cannot be applied."
    ),
    ("此游戏的 PAK 版本或命名尚未适配"): (
        "This game's PAK version or naming scheme is not yet supported."
    ),
    ("此游戏的 natives 资源格式尚未完成专用适配"): (
        "A dedicated mapping for this game's natives resource format is not complete."
    ),
    ("此游戏的前置配置要求尚未适配"): (
        "Prerequisite configuration requirements are not mapped for this game yet."
    ),
    "此目录未找到 Windows 游戏 EXE，请选择包含游戏启动文件的根目录": (
        "No Windows game EXE was found in this folder. Select the root folder "
        "containing the game executable."
    ),
    "没有可恢复的插件启动项备份。": "There is no plugin launch-option backup to restore.",
    "没有已适配的 MOD 文件": "No mod files match an implemented format.",
    "游戏": "Game",
    ("游戏安装目录已变更，请刷新游戏列表"): (
        "The game installation folder changed. Refresh the game list."
    ),
    "游戏安装目录无效，请刷新游戏列表": "Invalid game installation folder. Refresh the game list.",
    ("游戏或版本变化，请重新生成安装预览"): (
        "The game or its version changed. Generate a new install preview."
    ),
    ("游戏所在磁盘空间不足，未开始部署"): (
        "There is not enough free space on the game disk. Deployment did not begin."
    ),
    "游戏文件在原子替换时被修改，已停止并保留文件": (
        "The game file changed during atomic replacement. The operation stopped and "
        "preserved the file."
    ),
    "游戏文件在备份后被外部修改，已保留现状；请重新预览": (
        "Game files changed externally after the backup. Their current contents were "
        "preserved; preview again."
    ),
    ("游戏文件在操作中被修改，已保留原内容"): (
        "The game file changed during the operation. Its original contents were preserved."
    ),
    "游戏文件夹必须属于当前用户": "The game folder must belong to the current user.",
    "游戏文件已被外部修改，存在冲突；未覆盖或删除新文件": (
        "Game files were changed externally and conflict with this operation. The "
        "new files were not overwritten or deleted."
    ),
    ("游戏文件被其他程序修改，已停止以避免覆盖"): (
        "Another program changed the game file. The operation stopped to avoid overwriting it."
    ),
    "游戏根目录已变化，请重新扫描": "The game root changed. Scan again.",
    "游戏正在运行，请先退出游戏再修改 MOD": "The game is running. Exit it before changing mods.",
    "游戏版本或目录发生变化，请先恢复旧安装记录再重新导入": (
        "The game version or folder changed. Restore the previous installation "
        "records before importing again."
    ),
    ("游戏目录不可用，请检查存储卡和文件权限"): (
        "The game folder is unavailable. Check the storage card and file permissions."
    ),
    ("游戏目录包含大小写冲突，无法安全部署"): (
        "The game folder contains case-conflicting names and cannot be modified safely."
    ),
    ("游戏目录存在大小写冲突，无法安全部署"): (
        "The game folder contains case-conflicting names. Deployment cannot proceed safely."
    ),
    ("游戏目录已变化，请刷新游戏库后重试"): (
        "The game folder changed. Refresh the library and try again."
    ),
    ("游戏目录已移动、卸载或不可用，请重新扫描游戏库"): (
        "The game folder was moved, uninstalled, or is unavailable. Scan the library again."
    ),
    "游戏目录必须为完整路径": "The game folder must be an absolute path.",
    "游戏目录身份已变化，已停止部署": "The game-folder identity changed. Deployment stopped.",
    ("游戏目录身份已变化，拒绝写入替换后的目录"): (
        "The game-folder identity changed. Writing to the replacement folder was refused."
    ),
    "游戏目标不是普通文件": "The game destination is not a regular file.",
    "游戏目标包含链接、特殊文件或目录冲突，无法安全替换": (
        "The game destination contains a link, special file, or folder conflict and "
        "cannot be replaced safely."
    ),
    "游戏目标含符号链接或非目录，已拒绝越界写入": (
        "The game destination contains a symbolic link or a non-directory. An "
        "out-of-bounds write was blocked."
    ),
    "游戏身份引用无效，请保留安装预览和 MOD 记录后检查状态库": (
        "Invalid game-identity reference. Preserve install previews and mod records "
        "before inspecting the state database."
    ),
    "游戏身份归属记录无效或冲突，请保留私有设置和 MOD 备份后检查记录": (
        "Game-identity ownership records are invalid or conflicting. Preserve "
        "private settings and mod backups before inspecting the records."
    ),
    "游戏身份无效，请重新扫描": "Invalid game identity. Scan again.",
    "游戏身份记录数量过多，请保留 MOD 备份后检查状态库": (
        "Too many game-identity records. Preserve your mod backups before inspecting "
        "the state database."
    ),
    "游戏适配方式已更新，请保留原部署记录后检查目录": (
        "The game mapping changed. Preserve the original deployment records before "
        "checking the folder."
    ),
    ("游戏适配目录损坏，请重新安装插件"): (
        "The game-mapping catalog is damaged. Reinstall the plugin."
    ),
    "状态库不能是符号链接": "The state database must not be a symbolic link.",
    ("状态库无法安全读取，请保留设置目录并检查磁盘"): (
        "The state database cannot be read safely. Preserve the settings folder and check the disk."
    ),
    ("现有 NXM 关联格式无效，请在桌面设置中检查"): (
        "The existing NXM association has an invalid format. Review it in Desktop settings."
    ),
    ("目录内容过多，请选择具体游戏文件夹"): (
        "This folder contains too many entries. Select the specific game folder."
    ),
    "目录定位模式无效": "Invalid folder-location mode.",
    ("目标存在覆盖冲突，请在预览中确认"): (
        "Destination files have overwrite conflicts. Confirm them in the preview."
    ),
    ("目标文件发生覆盖冲突，请重新预览并确认"): (
        "A destination file has an overwrite conflict. Preview and confirm again."
    ),
    ("目标目录包含符号链接或文件类型冲突"): (
        "The destination folder contains a symbolic link or a file-type conflict."
    ),
    "确认安装时将自动准备资源加载设置，并备份原配置。": (
        "Confirming installation will prepare the resource-loading settings "
        "automatically and back up the original configuration."
    ),
    "私有文件不能是符号链接": "Private files must not be symbolic links.",
    "系统 HTTPS 证书库不可用，请检查 SteamOS 系统证书后重试": (
        "The system HTTPS certificate store is unavailable. Check SteamOS system "
        "certificates and try again."
    ),
    ("网页授权的文件不在当前 MOD 文件列表中"): (
        "The file authorized by the website is not in the current mod file list."
    ),
    ("网页授权的游戏、MOD 或文件与当前下载不一致"): (
        "The game, mod, or file authorized by the website does not match the current download."
    ),
    "网页登录的 Nexus 账号与插件绑定账号不同，请使用同一个账号": (
        "The Nexus account signed in on the website differs from the account bound "
        "to the plugin. Use the same account."
    ),
    ("脚本包包含外部安装程序，请按作者说明安装"): (
        "The script pack contains an external installer. Follow the author instructions."
    ),
    "自动检查选项无效": "Invalid automatic-check option.",
    ("自动配置已关闭，请先开启自动配置启动项。"): (
        "Automatic configuration is off. Enable automatic launch-option configuration first."
    ),
    "自动配置选项必须为开启或关闭。": "Automatic configuration must be either on or off.",
    "覆盖确认必须为布尔值": "Overwrite confirmation must be a boolean.",
    "解包大小超过限制": "The extracted data exceeds the size limit.",
    "解包文件不在私有 staging 内": "An extracted file is outside the private staging folder.",
    "该任务仍在处理，请稍候": "This task is still being processed. Please wait.",
    "该包包含安装器或可选脚本，请使用手动版本/外部工具，不会自动执行": (
        "The archive contains an installer or optional scripts. Use a manual version "
        "or an external tool; nothing will be executed automatically."
    ),
    ("该方案仅部署 archive 资源及配套 archive.xl 文件"): (
        "This method deploys only archive resources and accompanying archive.xl files."
    ),
    ("请先在插件选择已安装游戏，并从 MOD 文件列表开始下载"): (
        "Select an installed game in the plugin and start the download from the mod file list."
    ),
    ("请先安装与游戏版本匹配的 SMAPI，再导入其 MOD"): (
        "Install SMAPI matching the game version before importing its mods."
    ),
    "请先安装匹配 Mono/IL2CPP 及平台架构的 BepInEx，插件不负责安装加载器": (
        "Install BepInEx matching Mono/IL2CPP and the platform architecture first. "
        "The plugin does not install the loader."
    ),
    "请先安装匹配游戏版本的官方 REFramework，再检查启动项并运行一次游戏": (
        "Install the official REFramework version matching the game, then check "
        "launch options and run the game once."
    ),
    "请先安装匹配的 REFramework 并运行一次游戏，生成前置配置": (
        "Install a matching REFramework version and run the game once to generate "
        "the prerequisite configuration."
    ),
    ("请先安装匹配的官方 REFramework 加载器"): (
        "Install the matching official REFramework loader first."
    ),
    "请先完全退出游戏并等待 Steam 更新完成，再配置启动选项。": (
        "Fully exit the game and wait for Steam updates to finish before configuring "
        "launch options."
    ),
    ("请先完全退出游戏，再安装、启用或停用 MOD"): (
        "Fully exit the game before installing, enabling, or disabling mods."
    ),
    ("请先完成或取消 MOD 任务，再更新插件"): (
        "Complete or cancel mod tasks before updating the plugin."
    ),
    ("请先完成或取消此游戏的 MOD 任务，再改变目录"): (
        "Complete or cancel this game's mod tasks before changing its folder."
    ),
    "请先确认 Classic 1.32 / Next-Gen 4.x / Remastered 5.x；不合并脚本、配置或 DLC。": (
        "Confirm the game branch first: Classic 1.32 / Next-Gen 4.x / Remastered "
        "5.x. Scripts, configuration, and DLC are not merged."
    ),
    "请先确认覆盖冲突": "Confirm the overwrite conflicts first.",
    ("请先禁用依赖资源加载器的 MOD，再恢复前置配置"): (
        "Disable mods that depend on the resource loader before restoring its configuration."
    ),
    ("请先绑定 Nexus 个人 API Key，并在网页使用相同账号登录"): (
        "Bind a personal Nexus API key first, then sign in on the website with the same account."
    ),
    ("请先绑定 Nexus 账号，再重新点击网页下载"): (
        "Bind a Nexus account first, then click the website download again."
    ),
    ("请先解决 MOD 恢复问题，再改变游戏目录"): (
        "Resolve the mod-recovery issue before changing the game folder."
    ),
    ("请先解决 MOD 文件恢复问题，再配置前置"): (
        "Resolve mod file-recovery issues before configuring prerequisites."
    ),
    ("请先解决游戏文件恢复问题，再配置启动项"): (
        "Resolve game file-recovery issues before configuring launch options."
    ),
    "请先退出游戏并等待 Steam 更新结束": "Exit the game and wait for Steam updates to finish.",
    ("请先退出游戏并等待 Steam 更新结束，再修改 MOD"): (
        "Exit the game and wait for Steam updates to finish before changing mods."
    ),
    "请先退出游戏，再选择游戏目录": "Exit the game before choosing its folder.",
    ("请先配置更新来源，再检查或安装更新"): (
        "Configure an update source before checking for or installing updates."
    ),
    ("请在 SteamOS/Linux 普通用户下设置 NXM 接收"): (
        "Configure NXM receiving as a regular SteamOS/Linux user."
    ),
    "请按 MOD 作者说明准备与游戏根目录结构一致的本地 ZIP 压缩包，并明确选择根目录安装。": (
        "Prepare a local ZIP matching the game-root folder layout according to the "
        "author instructions, then explicitly choose game-root installation."
    ),
    "请确认游戏分支和依赖匹配；不会自动配置载入顺序、执行安装器或合并设置。": (
        "Confirm that the game branch and dependencies match. Load order, "
        "installers, and settings merging are not handled automatically."
    ),
    ("请确认游戏已安装，退出游戏并等待 Steam 更新完成"): (
        "Confirm the game is installed, exit it, and wait for Steam updates to finish."
    ),
    "请输入 Nexus MOD 编号或 MOD 页面网址": "Enter a Nexus mod ID or mod-page URL.",
    "请输入有效的 HTTPS Nexus MOD 页面网址": "Enter a valid HTTPS Nexus mod-page URL.",
    ("请输入有效的个人 API Key，请勿输入密码或网址"): (
        "Enter a valid personal API key, not a password or URL."
    ),
    ("请退出游戏并等待 Steam 更新完成，再安装插件更新"): (
        "Exit the game and wait for Steam updates to finish before installing a plugin update."
    ),
    "请选择 ZIP、7z 或 RAR 压缩包": "Select a ZIP, 7z, or RAR archive.",
    ("请选择个人游戏文件夹或 Steam 游戏库中的游戏目录"): (
        "Select a personal game folder or a game folder inside a Steam library."
    ),
    ("请选择具体游戏文件夹，不能选择系统、资料或游戏库总目录"): (
        "Select the specific game folder, not a system folder, data folder, or the whole library."
    ),
    ("请选择当前用户拥有的普通压缩包，不能是链接"): (
        "Select a regular archive owned by the current user, not a link."
    ),
    "请选择有效的 Nexus 游戏": "Select a valid Nexus game.",
    "请选择有效的本地压缩包": "Select a valid local archive.",
    "请选择有效的游戏": "Select a valid game.",
    "请选择有效的游戏文件夹": "Select a valid game folder.",
    ("读取游戏资源目录失败，请检查文件权限并重新刷新"): (
        "Could not read the game resource folder. Check file permissions and refresh."
    ),
    "账号操作已变更，这次绑定已取消，请以当前账号状态为准": (
        "The account operation changed, so this binding request was cancelled. Use "
        "the current account state."
    ),
    "资源 MOD 仍须满足作者列出的游戏版本、DLC、模型修复补丁和其他前置要求。": (
        "Resource mods must still meet the game-version, DLC, model-fix, and other "
        "requirements specified by the author."
    ),
    "资源 MOD 需要有效的 {v0}；请先运行一次匹配的 REFramework，配置重复、损坏或链接文件需先修复": (
        "Resource mods require a valid {v0}. Run a matching REFramework version "
        "once. Duplicate, damaged, or linked configuration files must be fixed first."
    ),
    "资源加载选项必须为布尔值": "The resource-loading option must be a boolean.",
    "资源包包含多个目录或其它格式，不能猜测安装版本": (
        "The resource pack contains multiple folders or other formats. The plugin "
        "cannot guess which version to install."
    ),
    "资源归档格式与所选游戏不匹配": "The resource-archive format does not match the selected game.",
    ("这个 MOD 属于其他游戏，请先切换到对应游戏"): (
        "This mod belongs to another game. Switch to that game first."
    ),
    ("连接 Nexus 失败，请检查网络后重试"): (
        "Could not connect to Nexus. Check the network and try again."
    ),
    ("连接更新来源失败，请检查网络后重试"): (
        "Could not connect to the update source. Check the network and try again."
    ),
    ("部分 Steam 安装清单无效，已跳过"): (
        "Some Steam installation manifests are invalid and were skipped."
    ),
    ("部分 Steam 安装清单无法安全读取，请检查 Steam 存储设置"): (
        "Some Steam installation manifests could not be read safely. Check Steam storage settings."
    ),
    ("部分 Steam 游戏安装清单或目录无效，已跳过"): (
        "Some Steam game manifests or folders are invalid and were skipped."
    ),
    "部分 Steam 游戏安装目录与其他游戏重叠，已跳过以保护 MOD 记录": (
        "Some Steam game installation folders overlap other games. They were skipped "
        "to protect mod records."
    ),
    ("部分 Steam 游戏库清单无法读取，请检查 Steam 存储设置"): (
        "Some Steam library manifests could not be read. Check Steam storage settings."
    ),
    ("部分 Steam 游戏目录已变化，请刷新游戏库后重试"): (
        "Some Steam game folders changed. Refresh the library and try again."
    ),
    "部分游戏的 Steam 安装清单或目录无效，已保留原身份记录": (
        "Some games have invalid Steam manifests or folders. Their original identity "
        "records were preserved."
    ),
    "部署临时文件标识无效": "Invalid deployment temporary-file identifier.",
    "部署失败，已恢复操作前文件；请检查磁盘和权限": (
        "Deployment failed. The files were restored to their previous state. Check "
        "the disk and permissions."
    ),
    ("配置在备份时被外部修改，已保留新内容"): (
        "The configuration changed externally during backup. The new contents were preserved."
    ),
    "需要明确的游戏资源目录和单一可选版本，不能从裸文件猜测安装位置": (
        "An explicit game-resource folder and a single optional version are "
        "required. Installation paths cannot be inferred from loose files."
    ),
    "须与下列原始指南及 MOD 作者的版本要求匹配": (
        "Must match the original guides below and the mod version requirements "
        "specified by the author."
    ),
    "，至少 {v0}": ", at least {v0}",
}

DATA_MESSAGES: dict[str, str] = {
    "*.asi + 对应位数 ASI loader": "*.asi + an ASI loader of the matching architecture",
    ".arc/.arcs 或工具输入": ".arc/.arcs or tool input files",
    ".asi + .ini + 对应 32 位代理": ".asi + .ini + a matching 32-bit proxy",
    ".asi + winmm.dll 等已声明加载器": ".asi + a specified loader such as winmm.dll",
    ".asi + 对应 loader": ".asi + the matching loader",
    ".asi/.ini + 对应位数代理 DLL": ".asi/.ini + a proxy DLL of the matching architecture",
    ".dll + Import 配置或自带 launcher": ".dll + Import configuration or a bundled launcher",
    ".fmod 或 Flagrum 明确声明的模组包": ".fmod or a mod package explicitly supported by Flagrum",
    ".img/.lur/.lua 或第三方安装器": ".img/.lur/.lua or a third-party installer",
    (".json/.jsonc 数据子目录，可伴随 PAK"): (
        ".json/.jsonc data subdirectories, optionally accompanied by PAKs"
    ),
    ".lua/.exml/.mbin 源或生成工具": ".lua/.exml/.mbin source or generation tools",
    ".pak + 对应同名 .ucas/.utoc": ".pak + matching .ucas/.utoc files with the same base name",
    ".pak + 蓝图元数据": ".pak + Blueprint metadata",
    ".pak；作者提供时保留 .sig": ".pak; retain .sig when supplied by the author",
    "1.4.5 development 单独确认": "Confirm 1.4.5 development separately",
    "1.4.5 development 按官方分支标记": "1.4.5 development, as identified by the official branch",
    "1.6.x旧版与2.x当前分支分开；依作者游戏版本": (
        "Separate legacy 1.6.x from current 2.x branches; follow the author's "
        "game-version requirements"
    ),
    "1.x/4.x legacy分支": "1.x/4.x legacy branches",
    "2.x引擎更新可能改变archive内容；仅复制不证明兼容": (
        "Engine updates in 2.x may change archive contents. Copying files alone does "
        "not establish compatibility."
    ),
    "32位SKSE EXE/DLL + scripts": "32-bit SKSE EXE/DLL + scripts",
    "32位原版/DX9": "32-bit original/DX9",
    "5.0 remastered分支": "5.0 remastered branch",
    "5.0没有DX11及graphicsdx11.xml；不能继续硬编码bin/x64启动": (
        "5.0 has neither DX11 nor graphicsdx11.xml. Do not keep hard-coding bin/x64 "
        "as the launch location."
    ),
    "64位Scholar/DX11": "64-bit Scholar/DX11",
    "976620与Classic933480独立识别；加载器不得因Skyrim官网更新而自动替换。": (
        "Identify 976620 and Classic 933480 separately. Do not automatically replace "
        "the loader because the Skyrim website has updated."
    ),
    ("<ModAPI-manager>/mods/TheForest/；不是 <game-root>/mods/TheForest/"): (
        "<ModAPI-manager>/mods/TheForest/; not <game-root>/mods/TheForest/"
    ),
    ("<game-root>/BepInEx/plugins/ 或 <game-root>/Mods/，由包类型决定"): (
        "<game-root>/BepInEx/plugins/ or <game-root>/Mods/, depending on package type"
    ),
    ("<game-root>/Content/Mods/<Mod>/；安装后在Content运行ModImporter"): (
        "<game-root>/Content/Mods/<Mod>/; run ModImporter in Content after installation"
    ),
    ("<game-root>/Mods/<Mod>/（仅该 MOD 明确使用根目录 Mods 时）"): (
        "<game-root>/Mods/<Mod>/ (only when the mod explicitly uses game-root Mods)"
    ),
    ("<game-root>/Mods/；前置与配置保留作者指定位置"): (
        "<game-root>/Mods/; keep dependencies and configuration in the author's specified locations"
    ),
    ("<game-root>/Ship/ReturnOfModding/plugins/；loader d3d12.dll紧邻Ship/Hades2.exe"): (
        "<game-root>/Ship/ReturnOfModding/plugins/; loader d3d12.dll sits beside Ship/Hades2.exe"
    ),
    ("<game-root>/_Redloader/; MOD 按 RedLoader manifest 指定布局"): (
        "<game-root>/_Redloader/; use the mod layout specified by the RedLoader manifest"
    ),
    "<game-root>/hollow_knight_Data/Managed/Mods/；具体OS/游戏分支以Lumafly检测为准": (
        "<game-root>/hollow_knight_Data/Managed/Mods/; use Lumafly to identify the "
        "specific OS/game branch"
    ),
    "<name>/<name>.mod + 资源": "<name>/<name>.mod + resources",
    ("API 1.5.78.11833-77 对应其上游游戏分支；旧分支需旧API"): (
        "API 1.5.78.11833-77 matches its upstream game branch; older branches require older APIs"
    ),
    "ARC 合并或补丁安装": "ARC merging or patch installation",
    "ASI / ScriptHookRDR2 包": "ASI / ScriptHookRDR2 packages",
    "ASI 与独立配置": "ASI and standalone configuration",
    "ASI 修复包（按官方发行结构）": "ASI fix package (official release layout)",
    "ASI 插件与代理加载器": "ASI plugins and proxy loaders",
    "ASI 插件包": "ASI plugin packages",
    "About.xml MOD 文件夹": "About.xml mod folders",
    (
        "Among Us多为IL2CPP包，需由具体MOD发布页确认架构和完整BepInEx "
        "pack；不能套Unity Mono stable包。"
    ): (
        "Among Us packages are usually IL2CPP. Confirm architecture and the complete "
        "BepInEx pack on the individual mod's release page; do not apply a Unity "
        "Mono stable package."
    ),
    "BLSE / Harmony 与启动器": "BLSE / Harmony and launchers",
    ("Below Zero 仅 MOD 作者明确要求的旧 QMod 分支"): (
        "For Below Zero, use a legacy QMod branch only when explicitly required by the mod author"
    ),
    "Below Zero 使用明确支持 BZ 的包": "For Below Zero, use packages explicitly supporting BZ",
    "BepInEx 插件包": "BepInEx plugin packages",
    ("BepInEx 旧生态与 RedLoader MOD 不可仅凭 .dll 扩展名混装。"): (
        "Do not mix older BepInEx mods with RedLoader mods merely because both use .dll files."
    ),
    "Build 41 模组": "Build 41 mods",
    "Build 42 版本化模组": "Build 42 versioned mods",
    ("Build 42；42.x 需按实际版本子目录声明"): (
        "Build 42; match 42.x to the actual version-subdirectory declaration"
    ),
    ("CET/redscript/RED4ext各版本需匹配游戏运行时"): (
        "Match CET/redscript/RED4ext versions to the game runtime"
    ),
    ("CS1 与 CS2 的管理器、MOD API及路径完全不同。"): (
        "CS1 and CS2 use completely different managers, mod APIs and paths."
    ),
    ("Cities: Skylines I 与其对应 DLC/游戏更新"): (
        "Cities: Skylines I and its matching DLC/game updates"
    ),
    "Classic Nexus域名divinityoriginalsin2；与DE域名divinityoriginalsin2definitiveedition区分": (
        "Classic uses Nexus domain divinityoriginalsin2; DE uses "
        "divinityoriginalsin2definitiveedition"
    ),
    "Classic/VR/新版本对ESL、归档头和原生扩展的支持不能互推": (
        "Do not infer ESL, archive-header or native-extension support across "
        "Classic, VR and newer versions."
    ),
    "Classic/original分支；与DE分别下载": "Classic/original branch; download separately from DE",
    "Classic1.x(含1.32)": "Classic 1.x (including 1.32)",
    "CookedPC资源": "CookedPC resources",
    "DAI Mod Manager合并补丁目录": "Patch directory merged by DAI Mod Manager",
    "DAZIP/AddIns注册": "DAZIP/AddIns registration",
    "DAZIP不是重命名ZIP后全解压；禁用/卸载应回滚注册信息": (
        "DAZIP is not a ZIP to rename and extract wholesale. Disabling/uninstalling "
        "must roll back registration information."
    ),
    ("DREDGE Mod Manager所检测并维护的MOD目录"): (
        "Mod directory detected and maintained by DREDGE Mod Manager"
    ),
    "DSR纹理覆盖重打包": "DSR texture-override repacking",
    ("DSR；工具历史稳定1.5，仓库已归档"): (
        "DSR; historical stable tool version 1.5; repository archived"
    ),
    ("Data + 当前游戏用户配置目录中的plugins.txt/loadorder"): (
        "Data + plugins.txt/loadorder in the current game's user configuration directory"
    ),
    "Data树、ba2、资源及插件": "Data tree, ba2, resources and plugins",
    "Data资源文件": "Data resource files",
    ("Data；另有Documents/My Games/Starfield/Data覆盖层"): (
        "Data; an additional override layer exists at Documents/My Games/Starfield/Data"
    ),
    ("Documents/BioWare/Dragon Age 2的AddIns/Settings及对应安装结构"): (
        "AddIns/Settings under Documents/BioWare/Dragon Age 2 and the matching installation layout"
    ),
    ("Documents/BioWare/Dragon Age的AddIns/Settings及对应安装结构"): (
        "AddIns/Settings under Documents/BioWare/Dragon Age and the matching installation layout"
    ),
    "EA启动器、Proton依赖及游戏profile需外部配置；当前没有设备验证": (
        "The EA launcher, Proton dependencies and game profile require external "
        "setup. No device validation has been performed."
    ),
    "ESP/ESM/ESL与加载顺序": "ESP/ESM/ESL and load order",
    "Enderal SE Steam / GOG 独立分支": "Separate Enderal SE Steam / GOG branches",
    "Enderal SE数据层": "Enderal SE data layer",
    ("Enderal Special Edition用户配置 / skse64_loader.exe"): (
        "Enderal Special Edition user configuration / skse64_loader.exe"
    ),
    "Enderal专用MOD，不把SkyrimSE MOD默认视为兼容；不覆盖基础Enderal master": (
        "Use Enderal-specific mods. Do not assume SkyrimSE mods are compatible or "
        "overwrite the base Enderal master."
    ),
    ("Enderal适用esp/esm/esl、bsa及textures/meshes/scripts"): (
        "Enderal-compatible esp/esm/esl, bsa and textures/meshes/scripts"
    ),
    "Enhanced Edition；不与原版Classic混用": "Enhanced Edition; do not mix with original Classic",
    ("Enhanced Edition；包需匹配游戏版本"): (
        "Enhanced Edition; the package must match the game version"
    ),
    "Enhanced游戏Data层": "Enhanced game Data layer",
    "F4SE运行时分支": "F4SE runtime branches",
    "FF16Tools 差异资源包": "FF16Tools differential resource packages",
    ("FFXV Windows Edition；不同 Flagrum/游戏版本按作者校验"): (
        "FFXV Windows Edition; verify Flagrum/game-version compatibility with the author"
    ),
    ("FFXVI 当前机制；不泛化到 FFT 等其它游戏"): (
        "The current FFXVI workflow; do not generalize to FFT or other games"
    ),
    "FOMOD和可选分支需要选择；不覆盖原配置": (
        "FOMOD and optional variants require selection. Do not overwrite the "
        "original configuration."
    ),
    "Factorio 原生 ZIP / 文件夹 MOD": "Native Factorio ZIP / folder mods",
    "Flagrum 为 Windows .NET GUI 工具；本次没有证明其 GUI 或自动归档修改在 Steam Deck 上可用。": (
        "Flagrum is a Windows .NET GUI tool. This research does not establish that "
        "its GUI or automatic archive editing works on Steam Deck."
    ),
    "Flagrum 会处理数据归档与安装状态；不得把管理器源目录或模型源文件直接解压进根目录。": (
        "Flagrum handles data archives and installation state. Do not extract "
        "manager source folders or model source files directly into the game root."
    ),
    "Flagrum 管理器包": "Flagrum manager packages",
    "Fluffy 为外部工具，不能把其二进制或闭源实现当作 MIT 源码复制。": (
        "Fluffy is an external tool. Do not copy its binaries or closed-source "
        "implementation as though they were MIT-licensed source code."
    ),
    "Fluffy 元数据或资源归档": "Fluffy metadata or resource archives",
    "Frosty .NET8开发CLI": "Frosty .NET8 development CLI",
    ("FrostyCli mod生成ModData + -dataPath或GAME_DATA_DIR"): (
        "FrostyCli mod generates ModData + -dataPath or GAME_DATA_DIR"
    ),
    "Frosty库 → 生成ModData": "Frosty library → generated ModData",
    "Frosty稳定外部工具": "Stable external Frosty tool",
    "GBFRDataTools 手工资源工具链": "Manual GBFRDataTools resource workflow",
    "GOG AE 单独匹配": "Match GOG AE separately",
    ("GOG: 官网1.6.1179与README1.6.1170冲突需人工确认"): (
        "GOG: official-site 1.6.1179 conflicts with README 1.6.1170; manual confirmation required"
    ),
    "Game Pass KCD2 使用用户文档 kingdomcome_mods；不能套 Steam 根目录路径。": (
        "Game Pass KCD2 uses kingdomcome_mods in the user's Documents folder. Do not "
        "apply the Steam game-root path."
    ),
    (
        "Game Pass 为 WinGDK 及不同代理 DLL 路线，不能把 Steam "
        "安装路径直接套到它；本插件先做 Steam 自动化。"
    ): (
        "Game Pass uses WinGDK and a different proxy-DLL workflow. Do not apply "
        "Steam installation paths to it; this plugin initially automates Steam "
        "installations."
    ),
    (
        "GameFeature=true: <game-root>/FactoryGame/Mods/GameFeatures/<Mod>/；否则 "
        "FactoryGame/Mods/<Mod>/"
    ): (
        "GameFeature=true: <game-root>/FactoryGame/Mods/GameFeatures/<Mod>/; "
        "otherwise FactoryGame/Mods/<Mod>/"
    ),
    "GameMaker 游戏，不使用 Risk of Rain 2 的 BepInEx DLL 路线；先安装匹配加载器。": (
        "This is a GameMaker game and does not use Risk of Rain 2's BepInEx DLL "
        "workflow. Install the matching loader first."
    ),
    ("Game或特定工具的tex_override/modoverride配置目录"): (
        "Game or the specific tool's tex_override/modoverride configuration directory"
    ),
    "GitHubReleases停0.6.23，不能据此判断当前版本；不随插件重新分发加载器": (
        "GitHub Releases stops at 0.6.23, so it cannot establish the current "
        "version. Do not redistribute the loader with this plugin."
    ),
    "IMG/脚本资源外部编辑": "External IMG/script resource editing",
    ("KCD2 的 mod_order.txt 使用 modid；必须识别并保留现存手工/Workshop 条目。"): (
        "KCD2 mod_order.txt uses modid. Identify and preserve existing manual/Workshop entries."
    ),
    "Kenshi .mod 同名目录": "Kenshi .mod directories with matching names",
    "Kenshi 启动器 / mods.cfg 机制": "Kenshi launcher / mods.cfg mechanism",
    "Larian .pak + 模组/依赖元数据": "Larian .pak + mod/dependency metadata",
    ("Legacy 与 Enhanced 必须分别核对插件兼容"): (
        "Check plugin compatibility separately for Legacy and Enhanced"
    ),
    "Lenny Mod Loader 资源": "Lenny Mod Loader resources",
    "Linux Wine 专服说明使用 version=n,b，不能据此自动覆盖客户端已有启动项。": (
        "Linux Wine dedicated-server instructions use version=n,b. Do not use that "
        "as a reason to automatically overwrite existing client launch options."
    ),
    (
        "Linux 按真实目录逐段匹配并保留大小写；源代码 Windows "
        "路径常量不能直接代表 Linux 文件系统大小写。"
    ): (
        "On Linux, match the actual directory one component at a time and preserve "
        "case. Windows path constants in source code do not establish Linux "
        "filesystem capitalization."
    ),
    "Linux 用户数据目录 / Proton %APPDATA%/7DaysToDie/Mods/；以游戏配置解析为准": (
        "Linux user-data directory / Proton %APPDATA%/7DaysToDie/Mods/; resolve from "
        "the game configuration"
    ),
    ("Linux: $XDG_DATA_HOME/Terraria/<tML-branch>/Mods/；不是 Terraria 游戏根目录"): (
        "Linux: $XDG_DATA_HOME/Terraria/<tML-branch>/Mods/; not the Terraria game root"
    ),
    ("Linux: ~/.factorio/mods/；Proton 则是其前缀 AppData/Roaming/Factorio/mods/"): (
        "Linux: ~/.factorio/mods/; Proton: AppData/Roaming/Factorio/mods/ inside its prefix"
    ),
    ("Linux: ~/Zomboid/mods/<Mod>/；Proton 为当前前缀用户 Zomboid/mods/"): (
        "Linux: ~/Zomboid/mods/<Mod>/; Proton: the current prefix user's Zomboid/mods/"
    ),
    ("Linux: ~/Zomboid/mods/<Mod>/；不要丢到游戏根目录"): (
        "Linux: ~/Zomboid/mods/<Mod>/; do not place it in the game root"
    ),
    "Linux依游戏Frostbite版本需bcrypt.dll覆写；仅给出研究入口，未实装自动编译/启动修改": (
        "Linux may require a bcrypt.dll override depending on the game's Frostbite "
        "version. This is a research reference only; automatic compilation/launch "
        "changes are not implemented."
    ),
    "Loader及nativePC/plugins等原生DLL": "Loader and native DLLs such as nativePC/plugins",
    "LogicMods 蓝图包": "LogicMods Blueprint packages",
    "Lua/C++脚本、LogicMods蓝图": "Lua/C++ scripts and LogicMods Blueprints",
    "Lua脚本与显式reframework目录": "Lua scripts and an explicit reframework directory",
    "M3稳定9.2.1.137；LE1/LE2/LE3分别选择": "M3 stable 9.2.1.137; select LE1/LE2/LE3 separately",
    "MBIN 生成 / 资源冲突合并": "MBIN generation / resource-conflict merging",
    "ME2 README支持列表与某些发行包AC6差异需按具体包核实，不默认泛用": (
        "The ME2 README support list and AC6 support in some release packages "
        "differ. Verify the specific package; do not assume universal support."
    ),
    "ME3Tweaks内容安装": "ME3Tweaks content installation",
    "MEM稳定534；LE1/LE2/LE3分开": "MEM stable 534; handle LE1/LE2/LE3 separately",
    "MEM纹理安装": "MEM texture installation",
    (
        "MIT开放源码的zomboid-mod-tools仅作为用户目录部署行为参考；其PowerShell工"
        "具不能称为SteamOS现成安装器，B42规则以官方Wiki为准。"
    ): (
        "MIT-licensed zomboid-mod-tools is only a reference for user-directory "
        "deployment behavior. Its PowerShell tool is not a ready-made SteamOS "
        "installer; use the official Wiki for B42 rules."
    ),
    "MO2 DOCS_MOD包装的内容型mod": "Content mods wrapped as MO2 DOCS_MOD",
    ("MO2 basic_games 当前适配模型0.1.0-b.1；UE4SS按游戏构建"): (
        "Current MO2 basic_games adapter model 0.1.0-b.1; match UE4SS to the game build"
    ),
    "MO2 basic_games的ME Legendary条目在quarantine目录，不把它视为完成可用的最新适配。": (
        "The ME Legendary entry in MO2 basic_games is in quarantine. Do not treat it "
        "as a completed, usable current adapter."
    ),
    "MOD ID与Workshop ID不同；从包内 mod.info 读取身份；在游戏内为存档启用。": (
        "Mod IDs and Workshop IDs differ. Read the identity from the package's "
        "mod.info and enable it for a save in-game."
    ),
    "MOD 主版本、dependencies、DLC/feature flags 必须匹配；mod-list.json 为启用状态。": (
        "Match the mod major version, dependencies and DLC/feature flags. "
        "mod-list.json controls enablement."
    ),
    "MOD 必须匹配当前游戏发行版、更新和作者前置；不凭编号推定兼容性。": (
        "The mod must match the current game edition, update and author-specified "
        "requirements. Do not infer compatibility from an ID."
    ),
    "MWSE与OpenMW Lua不是同一种脚本；插件配置另行管理": (
        "MWSE and OpenMW Lua are different scripting systems. Manage plugin "
        "configuration separately."
    ),
    "MelonLoader MOD 与 Plugins": "MelonLoader mods and Plugins",
    "Mod Manager负责备份、整合和原档恢复；不以普通文件禁用承诺复原所有二进制合并": (
        "Mod Manager handles backups, merging and original-file restoration. "
        "Ordinary file disabling cannot promise to undo every binary merge."
    ),
    ("ModAPI v2.0.9623；v1 为旧版且不能覆盖安装"): (
        "ModAPI v2.0.9623; v1 is legacy and cannot be upgraded by overwriting it"
    ),
    "ModAPI 会按游戏程序集版本打补丁；单纯解压到游戏根目录无法完成。": (
        "ModAPI patches game assemblies according to their version. Extracting files "
        "into the game root alone is insufficient."
    ),
    "ModAPI 管理器补丁安装": "ModAPI manager patch installation",
    "ModAPI官网2026-09更新为v2；旧v1包和v2管理器不可无提示混用。": (
        "The ModAPI website updated to v2 in 2026-09. Do not silently combine old v1 "
        "packages with the v2 manager."
    ),
    "ModConfig.json + FF16 loader 数据": "ModConfig.json + FF16 loader data",
    ("ModEngine / LightingEngine / iGP11 / GeDoSaTo等各自格式"): (
        "Separate formats for ModEngine / LightingEngine / iGP11 / GeDoSaTo, etc."
    ),
    "ModEngine2 release-2.1.0；维护已停止": "ModEngine2 release-2.1.0; no longer maintained",
    ("ModEngine2独立目录并通过launcher启动"): (
        "Separate ModEngine2 directory; start through its launcher"
    ),
    "ModImporter 的 Lua / SJSON / 资源包": "ModImporter Lua / SJSON / resource packages",
    "ModImporter会修改游戏脚本，不是仅复制文件；需其备份、依赖与卸载清理流程。": (
        "ModImporter modifies game scripts rather than only copying files. Use its "
        "backup, dependency and uninstall-cleanup workflows."
    ),
    "ModInfo.xml 模组文件夹": "ModInfo.xml mod folders",
    "ModMyFactory2 最新只有 2022 beta，不能称为最新推荐维护方案；当前优先游戏原生 MOD 菜单。": (
        "ModMyFactory2's newest release is only a 2022 beta, so it cannot be "
        "described as the current recommended maintained option. Prefer the game's "
        "native mod menu."
    ),
    ("Mods/DLC/bin/config及用户Documents配置"): (
        "Mods/DLC/bin/config and user Documents configuration"
    ),
    "Mods与DLC资源": "Mods and DLC resources",
    "Native DLL与Script Extender": "Native DLLs and Script Extender",
    "Nautilus/BepInEx 与 QModManager/SMLHelper 旧包使用不同 API；先核实游戏分支和 MOD 发布页。": (
        "Nautilus/BepInEx and legacy QModManager/SMLHelper packages use different "
        "APIs. Check the game branch and mod release page first."
    ),
    "Nexus从skyrimspecialedition共享页面下载时必须人工选择VR兼容文件。": (
        "When downloading from shared skyrimspecialedition Nexus pages, manually "
        "select VR-compatible files."
    ),
    (
        "Nightreign独立Steam2622380及Nexus域名；不能把EldenRing1245620的regulation"
        ".bin或DLL直接安装过去。"
    ): (
        "Nightreign has its own Steam 2622380 identity and Nexus domain. Do not "
        "directly install regulation.bin or DLLs from EldenRing 1245620."
    ),
    "ObvData是独立目标；插件加载顺序另行管理；依赖OBSE64时需专用配置": (
        "ObvData is a separate destination. Manage plugin load order separately; "
        "OBSE64 dependencies require dedicated configuration."
    ),
    ("Okaetsu 2281fa31 / experimental-palworld；按游戏更新核验"): (
        "Okaetsu 2281fa31 / experimental-palworld; verify against the game update"
    ),
    (
        "Okaetsu rolling asset 的发布时间可能很旧但内容更新；以完整 ref/资产 "
        "updated_at/digest 核查，不能仅看 tag。"
    ): (
        "Okaetsu rolling assets may retain an old publication date while their "
        "contents change. Check the full ref, asset updated_at and digest rather "
        "than the tag alone."
    ),
    "OpenIV 工具本身不能当作开源依赖；.oiv 安装清单、RPF 内部编辑需外部工具。": (
        "Do not treat OpenIV itself as an open-source dependency. .oiv installation "
        "manifests and internal RPF editing require external tools."
    ),
    ("OpenMW0.51.0稳定；0.50及更旧需按MOD说明"): (
        "OpenMW 0.51.0 stable; follow mod instructions for 0.50 and older"
    ),
    "OpenMW独立数据目录": "Separate OpenMW data directories",
    "PAK与模组元数据": "PAK and mod metadata",
    "PC DSAR/PSARC资源替换": "PC DSAR/PSARC resource replacement",
    "PC Director's Cut；按MOD对应版本": "PC Director's Cut; match the mod's supported version",
    ("PC Scholarship Edition；按当前游戏 build 匹配"): (
        "PC Scholarship Edition; match the current game build"
    ),
    ("PC Steam 对应作品；匹配该作品发布标签"): (
        "The corresponding PC Steam game; match its game-specific release tag"
    ),
    "PC容器可能是DSAR包裹PSAR，不能把任意UnPSARC输出当可用MOD": (
        "A PC container may wrap PSAR in DSAR. Do not treat arbitrary UnPSARC output "
        "as a usable mod."
    ),
    "PalSchema 子模块": "PalSchema submodules",
    "Patch6及更旧格式": "Patch6 and older formats",
    "Patch7/8游戏内管理器、Steam Workshop与外部清单不能互相清空": (
        "The Patch7/8 in-game manager, Steam Workshop and external manifests must "
        "not clear one another's entries."
    ),
    "Patch7格式": "Patch7 format",
    "Patch8格式": "Patch8 format",
    ("Phoenix/Binaries/Win64中的对应UE4SS目录；Phoenix/Content/Paks/LogicMods"): (
        "The matching UE4SS directory under Phoenix/Binaries/Win64; Phoenix/Content/Paks/LogicMods"
    ),
    ("Phoenix/Content/Movies中的精确现存目标"): (
        "An exact existing target under Phoenix/Content/Movies"
    ),
    "Proton DLL override 与自定义启动项需专门合并，当前只引导外部 r2modman。": (
        "Proton DLL overrides and custom launch options require dedicated merging. "
        "For now, use external r2modman."
    ),
    ("Proton Windows Documents 路径与原生 Linux XDG 路径不能混同。"): (
        "Do not confuse Proton Windows Documents paths with native Linux XDG paths."
    ),
    ("Proton override 依据实际代理 DLL 合并；不为所有作品硬套 dinput8。"): (
        "Merge the Proton override for the actual proxy DLL. Do not apply dinput8 to every game."
    ),
    (
        "Proton 使用官方 Linux 指南；ASI 注入时 Windows "
        "映射盘和当前工作目录必须吻合，不能仅成功显示日志就声称载入。"
    ): (
        "Follow the official Linux guide for Proton. During ASI injection, Windows "
        "mapped drives and the current working directory must agree. Successful log "
        "output alone does not prove loading."
    ),
    ("Proton用户LocalAppData/Larian Studios/Baldur's Gate 3/Mods"): (
        "Proton user's LocalAppData/Larian Studios/Baldur's Gate 3/Mods"
    ),
    "QModManager / SMLHelper 旧分支": "Legacy QModManager / SMLHelper branches",
    "RE Engine 明确路径资源覆盖": "RE Engine resource overrides with explicit paths",
    "RE Engine资源包": "RE Engine resource packages",
    ("RE2/RE3/RE7 旧非 RT 分支必须另选匹配旧构建"): (
        "The old RE2/RE3/RE7 non-RT branches require a separate matching legacy build"
    ),
    "RE9 PAK 仅使用新版 REFramework 的 pak_mods；不能套用旧作补丁 PAK 规则。": (
        "RE9 PAKs use only pak_mods in the newer REFramework. Do not apply older "
        "games' patch-PAK rules."
    ),
    "REDmod部署": "REDmod deployment",
    "REFramework Lua脚本": "REFramework Lua scripts",
    (
        "REFramework 最新开发路线与旧 stable v1.5.9.1 分开记录；nightly 仓库虽然 "
        "API prerelease=false，产品仍按开发构建展示。"
    ): (
        "The current REFramework development builds are documented separately from "
        "the older stable v1.5.9.1. Although the nightly repository reports API "
        "prerelease=false, these builds are still presented as development builds."
    ),
    "REFramework 脚本与插件": "REFramework scripts and plugins",
    "REFramework 需要 dinput8 启动参数；插件可自动检查、合并并备份原配置。": (
        "REFramework requires dinput8 launch options. The plugin can automatically "
        "check, merge and back up the original configuration."
    ),
    "REFramework 非 VR 单 DLL 加载器": "REFramework non-VR single-DLL loader",
    ("REFramework.zip：dinput8.dll + 可选 reframework_revision.txt"): (
        "REFramework.zip: dinput8.dll + optional reframework_revision.txt"
    ),
    "REFramework原生插件": "REFramework native plugins",
    (
        "REFramework稳定v1.5.9.1与2026 nightly分开：旧stable可能没有新游戏更新支持"
        "，不能自动选旧stable。"
    ): (
        "Keep REFramework stable v1.5.9.1 separate from 2026 nightlies. Older stable "
        "builds may not support new game updates; do not select the old stable "
        "automatically."
    ),
    "RERevFix 发布包": "RERevFix release package",
    "RERevFix 独立 DLL 修复": "RERevFix standalone DLL fix",
    ("RE资源PAK不是Unreal PAK；不使用UE的~mods算法"): (
        "RE resource PAKs are not Unreal PAKs. Do not use the UE ~mods algorithm."
    ),
    "RT / 非 RT 是独立兼容路线，不能将相同 MOD 页面视为跨分支通用。": (
        "RT and non-RT are separate compatibility branches. A shared mod page does "
        "not establish compatibility across both branches."
    ),
    "RageOpenV / RPF 资源覆盖": "RageOpenV / RPF resource overrides",
    "RageOpenV 是开源替代加载器，但 README 明确要求链接官方发布而不要重分发其已编译二进制。": (
        "RageOpenV is an open-source alternative loader, but its README explicitly "
        "asks users to link to official releases rather than redistribute compiled "
        "binaries."
    ),
    "RageOpenV 自述支持 Legacy + Enhanced，具体资源仍须版本匹配": (
        "RageOpenV states support for Legacy + Enhanced; individual resources must "
        "still match the version"
    ),
    "Remastered5.0目录和游戏内MOD总开关不同，目录名称最多63字符按当前适配器处理": (
        "Remastered 5.0 uses different directories and an in-game master mod switch. "
        "The current adapter enforces a 63-character directory-name limit."
    ),
    "Remastered按游戏更新匹配": "Match Remastered to the game update",
    ("Remastered；原版2006包不自动兼容"): (
        "Remastered; original 2006 packages are not automatically compatible"
    ),
    ("RimSort 检测的本地 Mods 和 Workshop 目录"): (
        "Local Mods and Workshop directories detected by RimSort"
    ),
    ("Rise基础/Sunbreak、Wilds更新、DD2更新分别选择"): (
        "Select Rise base/Sunbreak, Wilds updates and DD2 updates separately"
    ),
    (
        "SE/AE共用489830，只计一个游戏；GitHub稳定tag2.2.6不等于当前官网2.3.1；官"
        "网GOG版本与仓库README存在冲突。"
    ): (
        "SE/AE share 489830 and count as one game. GitHub stable tag 2.2.6 is not "
        "the current official-site version 2.3.1; the official site and repository "
        "README disagree about the GOG version."
    ),
    "SFSE / ASI / 加载顺序": "SFSE / ASI / load order",
    "SFSE按运行时分支；商店发行版不同": "Match SFSE to the runtime branch; store editions differ",
    "SKSE64按运行时安装": "Runtime-specific SKSE64 installation",
    "SKSE自定义分发限制：不随插件再分发，用户从作者官方源获取": (
        "SKSE has custom distribution restrictions: do not redistribute it with this "
        "plugin; users must obtain it from the author's official source"
    ),
    (
        "SMAPI 4.5.2 模型另有 MinimumGameVersion；EntryDll 与 ContentPackFor "
        "必须二选一，不能两者同时指定。"
    ): (
        "The SMAPI 4.5.2 model also has MinimumGameVersion. Specify exactly one of "
        "EntryDll or ContentPackFor, never both."
    ),
    "SMAPI 代码 MOD / Content Patcher 内容包": "SMAPI code mods / Content Patcher content packs",
    "SML、MOD版本与游戏CL#逐项匹配": "Match SML, mod versions and the game CL# individually",
    "SRML 插件": "SRML plugins",
    "Script Extender DLL不放到用户Mods目录；需对应版本及Proton DLL覆盖": (
        "Do not place Script Extender DLLs in the user Mods directory. They require "
        "the matching version and Proton DLL override."
    ),
    "SilentPatch / ASI 包": "SilentPatch / ASI packages",
    "Skyve-CS1 仓库API未声明许可，研究其接口/文档不代表可复制其实现。": (
        "The Skyve-CS1 repository API does not declare a license. Researching its "
        "interface/documentation does not grant permission to copy the "
        "implementation."
    ),
    ("Skyve/游戏 Paradox Mods 管理的用户数据目录"): (
        "User-data directory managed by Skyve/the game's Paradox Mods system"
    ),
    "Skyve为桌面应用；SteamOS适用性需另行验证，不承诺一键运行。": (
        "Skyve is a desktop application. SteamOS compatibility requires separate "
        "verification; one-click operation is not promised."
    ),
    "Special K 插件或独立启动器": "Special K plugins or standalone launchers",
    "Standard / GOTY；FOSE按运行时匹配": "Standard / GOTY; match FOSE to the runtime",
    "Standard / Ultimate；NVSE按运行时匹配": "Standard / Ultimate; match NVSE to the runtime",
    "Starfield Data资源": "Starfield Data resources",
    "Starlight 使用自定义 Starlight-SAL 许可，不将其源码或二进制直接再分发。": (
        "Starlight uses the custom Starlight-SAL license. Do not directly "
        "redistribute its source or binaries."
    ),
    "Steam Dark Arisen；非 Dragon's Dogma 2": "Steam Dark Arisen; not Dragon's Dogma 2",
    "Steam Deck 可用原生 Linux SMAPI；安装器及启动参数必须由用户按官方教程确认。": (
        "Steam Deck can use native Linux SMAPI. The user must confirm the installer "
        "and launch options using the official instructions."
    ),
    ("Steam PC Kenshi；按作者当前版本要求"): (
        "Steam PC Kenshi; follow the author's current version requirements"
    ),
    ("Steam PC；一代/二代包不能互换"): (
        "Steam PC; packages for the first and second games are not interchangeable"
    ),
    "Steam PC；仅作者声明匹配当前更新的 cooked 资源": (
        "Steam PC; only cooked resources the author identifies as compatible with "
        "the current update"
    ),
    ("Steam Windows/Proton 与 Linux 原生配置位置不同"): (
        "Steam Windows/Proton and native Linux use different configuration locations"
    ),
    "Steam Workshop 支持的项目": "Items supported through Steam Workshop",
    "Steam Workshop 模组": "Steam Workshop mods",
    ("Steam 完整版；loader 1.2.1 按游戏当前更新核验"): (
        "Steam complete edition; verify loader 1.2.1 against the current game update"
    ),
    "Steam 当前分支；nightly 01432 单体包": "Current Steam branch; nightly 01432 unified package",
    ("Steam 版本；不能自动视为 Game Pass 兼容"): (
        "Steam version; do not assume Game Pass compatibility"
    ),
    ("Steam/GOG/Epic PC 版本；按 SubModule 依赖版本约束"): (
        "Steam/GOG/Epic PC versions; follow SubModule dependency version constraints"
    ),
    ("Steam/Win64；与当前 Palworld 更新兼容的资源"): (
        "Steam/Win64; resources compatible with the current Palworld update"
    ),
    "SteamOS/Proton 需单独验证管理器，当前提供文档与外部工具入口。": (
        "The manager needs separate SteamOS/Proton validation. Documentation and an "
        "external-tool reference are provided for now."
    ),
    "Steam官方appdetails已显示Remastered；不能把“最新”固定为4.04。": (
        "Official Steam appdetails already identifies Remastered. Do not hard-code "
        "4.04 as the latest version."
    ),
    "Stracker及插件": "Stracker and plugins",
    "Stracker插件/DLL与普通资源区分；不猜裸二进制落点": (
        "Distinguish Stracker plugins/DLLs from ordinary resources. Do not guess "
        "destinations for bare binaries."
    ),
    "SubModule 模块目录": "SubModule module directories",
    "Subnautica Living Large/2.0+ 对应 Nautilus": "Nautilus for Subnautica Living Large/2.0+",
    "TOML .me3：packages目录 + natives DLL列表": "TOML .me3: packages directory + natives DLL list",
    "TOML配置 + mod目录 + external DLL": "TOML configuration + mod directory + external DLL",
    "Texture Override/<chr|map|obj|...>纹理": "Textures in Texture Override/<chr|map|obj|...>",
    ("Thunderstore BepInEx为独立路线；Winch生态MOD不得伪装为BepInEx插件。"): (
        "Thunderstore BepInEx is a separate workflow. Do not present Winch mods as BepInEx plugins."
    ),
    "Thunderstore BepInEx属于独立旧生态；当前官方路线优先Paradox Mods，不将两类包混装。": (
        "Thunderstore BepInEx is a separate legacy ecosystem. The current official "
        "workflow prioritizes Paradox Mods; do not mix the two package types."
    ),
    "UE4SS / Blueprint / Text Patch 专用路线": "Dedicated UE4SS / Blueprint / Text Patch workflow",
    "UE4SS Lua/C++及代理DLL": "UE4SS Lua/C++ and proxy DLLs",
    ("UE4SS3.x/new ue4ss/Mods布局需按构建核对"): (
        "Check the UE4SS 3.x/new ue4ss/Mods layout against the build"
    ),
    ("UE4SS及CSharpLoader版本独立匹配当前游戏"): (
        "Match UE4SS and CSharpLoader versions separately to the current game"
    ),
    "UE4SS版本和配置按游戏版本；不能把LogicMods当普通~mods": (
        "Match UE4SS version and configuration to the game version. Do not treat "
        "LogicMods as ordinary ~mods."
    ),
    "Unity6新引擎；按包与BepInEx bleeding-edge元数据兼容要求": (
        "New Unity6 engine; follow package and BepInEx bleeding-edge metadata "
        "compatibility requirements"
    ),
    "Unreal 资源包": "Unreal resource packages",
    "Unreal资源PAK": "Unreal resource PAKs",
    (
        "Unverum 可为本游戏提供资源部署及特殊补丁；它有构建时清理自有 ~mods "
        "子目录行为，不得复制为清空用户目录的逻辑。"
    ): (
        "Unverum provides resource deployment and special patches for this game. Its "
        "build process cleans its own ~mods subdirectory; do not copy that behavior "
        "into logic that clears a user's directory."
    ),
    "VR 1.4.15；与SE/AE区分": "VR 1.4.15; separate from SE/AE",
    "VR1.2.72；不与标准FO4混装": "VR 1.2.72; do not mix with standard FO4",
    "Vortex monorepo中的Starfield只是跳转stub，实际安装证据取独立game-starfield源码。": (
        "Starfield in the Vortex monorepo is only a redirect stub. Installation "
        "evidence comes from the separate game-starfield source."
    ),
    "War of the Chosen 模块": "War of the Chosen modules",
    "WidescreenFixesPack 使用各作品独立可滚动标签，不能以全仓库 latest 标签判断该作品修复版本。": (
        "WidescreenFixesPack uses separate rolling tags for each game. The "
        "repository-wide latest tag does not identify the fix version for a "
        "particular game."
    ),
    ("Winch与MOD发布页对应当前DREDGE构建"): (
        "Match Winch and mod release pages to the current DREDGE build"
    ),
    "Workshop由Steam管理；本地用户目录部署与加载顺序需外部Skyve/游戏内容管理器。": (
        "Steam manages Workshop content. Local user-directory deployment and load "
        "order require external Skyve or the game's content manager."
    ),
    ("World使用MT Framework，与Rise/Wilds的REFramework不通用。"): (
        "World uses MT Framework. It cannot share the REFramework workflow used by Rise/Wilds."
    ),
    "World基础 / Iceborne及对应更新": "World base / Iceborne and the matching updates",
    "WukongMM v1.0.0于2026-10-07发布，本轮只归纳目录/分组算法，不复用其存档修改功能。": (
        "WukongMM v1.0.0 was released on 2026-10-07. This research documents only "
        "its directory/grouping algorithms and does not reuse its save-editing "
        "features."
    ),
    "XCOM 2 Base；排除 WotC 专用包": "XCOM 2 Base; exclude WotC-only packages",
    ("XCOM 2 War of the Chosen；与原版独立兼容"): (
        "XCOM 2 War of the Chosen; compatibility is separate from the base game"
    ),
    "XComModOptions 启用 / AML": "XComModOptions enablement / AML",
    "XComModOptions.ini 或 AML 配置": "XComModOptions.ini or AML configuration",
    "XML-only、含自定义素材、含 C# DLL 三种 MOD 的客户端及 EAC 要求不同。": (
        "XML-only mods, mods with custom assets and mods with C# DLLs have different "
        "client and EAC requirements."
    ),
    "archive及ArchiveXL xl": "archive and ArchiveXL xl",
    "bin及Data等作者指定目录": "bin, Data or other author-specified directories",
    "cache_pc/psarc（仅明确完整成品包可预览部署）": (
        "cache_pc/psarc (only clearly identified complete, game-ready packages can "
        "be previewed for deployment)"
    ),
    "data/... 或明确根目录包": "data/... or an explicitly identified game-root package",
    "dazip、manifest.xml及AddIns元数据": "dazip, manifest.xml and AddIns metadata",
    "dinput8.dll、modengine.ini、mods目录": "dinput8.dll, modengine.ini and the mods directory",
    "dll插件和对应依赖": "DLL plugins and corresponding dependencies",
    "dzip及原生CookedPC资源": "dzip and native CookedPC resources",
    "esm/esp/bsa及textures/meshes等": "esm/esp/bsa and textures/meshes, etc.",
    "esp/esm/esl + bsa/ba2（按具体游戏）": "esp/esm/esl + bsa/ba2 (depending on the game)",
    "esp/esm及textures/meshes等": "esp/esm and textures/meshes, etc.",
    "fbmod需处理资源合并及生成ModData，不可直接解压到根目录": (
        "fbmod requires resource merging and ModData generation. Do not extract it "
        "directly into the game root."
    ),
    "implemented_candidate 仅指可实现的受限文件部署，不代表本轮已实现或已自动激活。": (
        "implemented_candidate means only that a limited file-deployment workflow "
        "could be implemented; it does not mean it was implemented or automatically "
        "activated in this iteration."
    ),
    "independent_game_count=false；这是 Terraria 的独立加载器应用，不另算作品。": (
        "independent_game_count=false; this is Terraria's separate loader "
        "application and does not count as another game."
    ),
    ("info.json factorio_version 分别匹配 1.1、2.0、后续版本"): (
        "Match info.json factorio_version to 1.1, 2.0 or later versions separately"
    ),
    "me3当前源码明确支持DS3/Sekiro/ER/AC6/Nightreign五款；不据此推定DSR或DS2受支持。": (
        "Current me3 source explicitly supports DS3/Sekiro/ER/AC6/Nightreign. Do not "
        "infer DSR or DS2 support from that list."
    ),
    "me3没有该游戏；DX9 GeDoSaTo不能泛用于Scholar；同名DLL不可互相覆盖": (
        "me3 does not support this game. DX9 GeDoSaTo is not generally applicable to "
        "Scholar; do not overwrite same-name DLLs from other tools."
    ),
    "me3稳定v0.13.0；profileVersion=v1": "me3 stable v0.13.0; profileVersion=v1",
    "me3隔离Profile": "Isolated me3 Profile",
    "mem纹理包与替换资源": "mem texture packages and replacement resources",
    "mod.io/Workshop订阅与本地副本避免重复；手动包需用户手动更新。": (
        "Avoid duplicating mod.io/Workshop subscriptions with local copies. Manual "
        "packages require manual updates by the user."
    ),
    "mod.manifest 为 XML；旧一代亦有无清单 pak/cfg，但新自动路线可保守要求有效清单。": (
        "mod.manifest is XML. The first game also supports some older pak/cfg mods "
        "without a manifest, but the new automated workflow may conservatively "
        "require a valid manifest."
    ),
    "mod<name>/content及dlc<name>树": "mod<name>/content and dlc<name> trees",
    "mod_order.txt/.cfg 或原文件补丁": "mod_order.txt/.cfg or original-file patches",
    "moddesc.ini及DLC内容/配置合并": "moddesc.ini and DLC content/configuration merging",
    "mods/... RPF 与资源": "mods/... RPF files and resources",
    "mods/<name> + REDmod部署输出": "mods/<name> + REDmod deployment output",
    "mods/<name>/info.json及assets": "mods/<name>/info.json and assets",
    "nativePC 完整路径覆盖": "nativePC overrides with complete paths",
    "nativePC/... 文件树": "nativePC/... file tree",
    "nativePC资源": "nativePC resources",
    "natives/... 或明确命名的补丁 PAK": "natives/... or an explicitly named patch PAK",
    "natives资源树、RE PAK / Fluffy包": "natives resource tree, RE PAK / Fluffy packages",
    "nightly仓库GitHub prerelease标志为false仍是开发通道，必须按仓库/发行名称标明nightly。": (
        "Nightly repository releases remain development-channel builds even when "
        "GitHub prerelease is false. Identify them as nightly using the "
        "repository/release name."
    ),
    "nightly标签虽GitHub prerelease=false，但这是滚动开发构建，不能标为稳定版本。": (
        "Although the nightly tag has GitHub prerelease=false, it is a rolling "
        "development build and must not be labeled stable."
    ),
    "packages和natives明确区分；不默认合并同名regulation.bin或相同资产": (
        "Keep packages and natives distinct. Do not automatically merge same-name "
        "regulation.bin files or identical assets."
    ),
    ("pak + 同名ucas/utoc成套资源"): (
        "pak + matching ucas/utoc resource files with the same base name"
    ),
    ("pak与Public/Localization/Engine等规范目录"): (
        "pak and standard Public/Localization/Engine directories"
    ),
    "pak，保留同名ucas/utoc成套文件": "pak; preserve matching ucas/utoc companion files",
    "plugins.txt、loadorder及Enderal.ini": "plugins.txt, loadorder and Enderal.ini",
    ("r2modman 标记 recursive-melonloader；不得把所有 DLL 一律丢进 BepInEx/plugins。"): (
        "r2modman marks this as recursive-melonloader. Do not put every DLL into BepInEx/plugins."
    ),
    (
        "r2modman 的 profile 目录与游戏根目录是两种安装环境；不得覆盖现有 profile "
        "或盲目复制整套加载器。"
    ): (
        "r2modman profile directories and the game root are different installation "
        "environments. Do not overwrite existing profiles or blindly copy an entire "
        "loader installation."
    ),
    "tModLoader 是此游戏的加载平台；其独立 Steam 条目不会增加独立游戏作品数。": (
        "tModLoader is this game's mod-loading platform. Its separate Steam entry "
        "does not increase the number of distinct games."
    ),
    "tModLoader 本地 .tmod 与 Workshop": "Local tModLoader .tmod files and Workshop",
    (
        "tModLoader（Steam AppID 1281930）作为 Terraria "
        "的加载器方法记录，不另计独立游戏，也不当作 Terraria 本体 AppID。"
    ): (
        "tModLoader (Steam AppID 1281930) is documented as a Terraria loader method. "
        "It is neither a separate game nor Terraria's own AppID."
    ),
    ("ue4ss/Mods/<mod>/Scripts/main.lua 或 dlls/main.dll"): (
        "ue4ss/Mods/<mod>/Scripts/main.lua or dlls/main.dll"
    ),
    ("ws脚本、配置matrix XML及input配置"): (
        "ws scripts, configuration matrix XML and input configuration"
    ),
    "一代 mod_order.txt 使用目录名，靠后的 MOD 覆盖优先；不要套用二代 modid 顺序规则。": (
        "The first game's mod_order.txt uses directory names, with later mods taking "
        "override priority. Do not apply the second game's modid ordering rules."
    ),
    (
        "上游 0.4.x 源码已更新到 2026-08，而 GitHub 最后扩展 stable tag 仍 "
        "0.1.7；当前源码与已打包发行必须区分。"
    ): (
        "Upstream 0.4.x source was updated through 2026-08, while the extension's "
        "latest stable GitHub tag remains 0.1.7. Distinguish current source from "
        "packaged releases."
    ),
    "上游示例明确要求 winmm.dll；Proton override 必须依据实际代理名。": (
        "The upstream example explicitly requires winmm.dll. The Proton override "
        "must match the actual proxy name."
    ),
    "上游警告 Raid 多人模式使用 VAC，不带此钩子进入该模式。": (
        "Upstream warns that Raid multiplayer uses VAC. Do not enter that mode with "
        "this hook installed."
    ),
    "不可与另一dinput8代理直接覆盖；已有启动项需合并；上游旧源码无明确许可证不复制实现": (
        "Do not directly overwrite another dinput8 proxy. Merge existing launch "
        "options; do not copy the old upstream implementation without an explicit "
        "license."
    ),
    ("不同游戏 build 与 .NET 运行时；Xbox 与其它商店不同"): (
        "Game builds and .NET runtimes differ; Xbox differs from other stores"
    ),
    "不同游戏版本、DLC 或模型替换前置仍须符合作者要求；不自动执行安装器或修改归档内部。": (
        "Game versions, DLC and model-replacement dependencies must still meet the "
        "author's requirements. The plugin does not automatically run installers or "
        "modify archive contents."
    ),
    ("不同版本的 FAR/Special K/LodMod 需求不同，不能混装代理 DLL。"): (
        "FAR/Special K/LodMod requirements vary by version. Do not mix proxy DLLs."
    ),
    ("不同类型包可能为文档Mods安装，不强制所有pak去同一目录"): (
        "Some package types install into Documents Mods. Do not force every pak into one directory."
    ),
    ("不将REDmod与legacy archive重复安装"): (
        "Do not install REDmod and legacy archive versions of the same mod together."
    ),
    ("不得与Hell2Modding混装；先恢复干净游戏文件，不自动迁移。"): (
        "Do not mix with Hell2Modding. Restore clean game files first; no automatic migration."
    ),
    "不得覆盖已有 dinput8.dll；ScriptHookV 依赖及游戏 build 必须匹配。": (
        "Do not overwrite an existing dinput8.dll. Match ScriptHookV dependencies "
        "and the game build."
    ),
    ("不把DS1 PTDE的UnpackDarkSoulsForModding流程套用到Remastered"): (
        "Do not apply the DS1 PTDE UnpackDarkSoulsForModding workflow to Remastered."
    ),
    ("不把MHR/MHWilds/DD2 DLL互换；有脚本前置库需一并核验"): (
        "Do not interchange MHR/MHWilds/DD2 DLLs. Verify any required script libraries too."
    ),
    "不把旧 QMod 包自动迁移到 Nautilus；QModManager 已停止更新。": (
        "Do not automatically migrate old QMod packages to Nautilus. QModManager is "
        "no longer updated."
    ),
    "不是Silksong的BepInEx目录；API注入会替换Managed程序集，需专用管理器备份。": (
        "This is not Silksong's BepInEx directory. API injection replaces Managed "
        "assemblies and requires backups through a dedicated manager."
    ),
    "不能从任意parts/chr文件猜是否无需解包即可生效": (
        "Do not infer from arbitrary parts/chr files that the mod works without "
        "unpacking game resources."
    ),
    "不能安装到Unity新引擎；必须匹配原始版本资源及备份。": (
        "Do not install into the new Unity engine. Match original-version resources "
        "and create backups."
    ),
    "不能把Data、Paks、UE4SS三种归档统一解压到同一个根目录。": (
        "Do not extract Data, Paks and UE4SS archives into the same root as though "
        "they shared one layout."
    ),
    "不能把任意散文件推断为可直接覆盖；使用作者指定的合并/导入工具。": (
        "Do not assume arbitrary loose files can be copied over the game. Use the "
        "author's specified merge/import tool."
    ),
    "不要同时启用 Workshop UE4SS 和手工代理 DLL；Steam 客户端与 dedicated server 分开。": (
        "Do not enable Workshop UE4SS and a manual proxy DLL at the same time. Treat "
        "the Steam client and dedicated server separately."
    ),
    "不重写第三方管理器配置；复杂依赖与排序由 RimSort 完成。": (
        "Do not rewrite a third-party manager's configuration. Let RimSort handle "
        "complex dependencies and ordering."
    ),
    "与fbmod为不同工具格式，不把后缀改名；该类保留外部工具入口": (
        "This is a different tool format from fbmod. Do not rename the extension; "
        "retain the external-tool workflow."
    ),
    ("与内容MOD部署阶段不同，不提供虚假的无损toggle"): (
        "This is a different stage from content-mod deployment. Do not promise a lossless toggle."
    ),
    "与当前PC游戏更新匹配": "Match the current PC game update",
    "与插帧、ReShade或其他dinput8代理需冲突处理，不能覆写": (
        "Resolve conflicts with frame generation, ReShade or other dinput8 proxies; "
        "do not overwrite them."
    ),
    "与旧Nexus ModImporter MOD不兼容；迁移须先按官方清理旧补丁。": (
        "Incompatible with older Nexus ModImporter mods. Follow the official cleanup "
        "procedure for old patches before migrating."
    ),
    ("二者共用435150，不能创建冲突的自动识别条目"): (
        "Both share 435150. Do not create conflicting automatic-detection entries."
    ),
    "仅Classic/LE；不使用64位SKSE或VR构建；作者分发限制": (
        "Classic/LE only; do not use 64-bit SKSE or VR builds. Observe the author's "
        "distribution restrictions."
    ),
    "仅VR构建；SE/AE DLL不可混入VR": "VR builds only; do not mix SE/AE DLLs into VR",
    "仅作者声明支持的当前分支": "Only the current branch explicitly supported by the author",
    "仅作者已构建完成且清楚标注的 diff.pac；相同 PAC 的多个模组可能冲突，应优先官方 loader。": (
        "Use only an already-built diff.pac clearly identified by the author. "
        "Multiple mods for the same PAC may conflict; prefer the official loader."
    ),
    ("仅作者明确匹配的旧版/当前游戏资源"): (
        "Only old/current game resources explicitly supported by the author"
    ),
    "仅作者明确说明的旧分支": "Only legacy branches explicitly identified by the author",
    "仅单人使用说明须按具体 MOD 显示，不将任何客户端 MOD 用于 Online。": (
        "Show single-player-only instructions for each relevant mod. Do not use "
        "client mods in Online."
    ),
    ("仅原版 Slime Rancher；按作者要求的 SRML/game 版本"): (
        "Original Slime Rancher only; follow the author's SRML/game-version requirements"
    ),
    "仅复制 DLL 不会自动配置 Proton 启动项或证明 MOD 生效；已有启动项及其它代理 DLL 必须保留。": (
        "Copying the DLL alone neither configures Proton launch options nor proves "
        "that the mod works. Preserve existing launch options and other proxy DLLs."
    ),
    "仅完成公开安装协议与版本分支研究；未进行 Steam Deck 实机验证。": (
        "Only public installation procedures and version branches have been "
        "researched; no physical Steam Deck validation was performed."
    ),
    "仅完成来源及文件布局研究；不等于 Steam Deck 游戏内验证。": (
        "Only sources and file layouts have been researched; this is not Steam Deck "
        "in-game validation."
    ),
    ("仅手动根目录模式；不声称me3/ME2支持该游戏"): (
        "Manual game-root installation only. Do not claim me3/ME2 support for this game."
    ),
    "仅手动根目录预览；不把PS4/PS5包或工具源码直接部署": (
        "Manual game-root preview only. Do not directly deploy PS4/PS5 packages or "
        "tool source code."
    ),
    "仅按明确的 mod 根目录安装，保留清单、Data、Localization；不将每个 .pak 拆成独立 MOD。": (
        "Install only from an explicitly identified mod root. Preserve the manifest, "
        "Data and Localization; do not split each .pak into a separate mod."
    ),
    "仅支持压缩包中明确标注的资源目录，且目标必须是游戏中已存在的普通文件。": (
        "Only explicitly identified resource directories in the archive are "
        "supported, and each target must be an existing regular file in the game."
    ),
    "仅支持普通资源 PAK 包；逻辑蓝图、脚本、加载器和配置包需要专用安装。": (
        "Only ordinary resource PAK packages are supported. Logic Blueprints, "
        "scripts, loaders and configuration packages require dedicated installation."
    ),
    "仅旧引擎分支": "Legacy engine branches only",
    "仅明确标注兼容的 PC Steam 版本": "Only PC Steam versions explicitly listed as compatible",
    "仅普通资源包；保留成套文件，不把Larian/RE Engine PAK混入": (
        "Ordinary resource packages only. Retain companion files and do not mix in "
        "Larian/RE Engine PAKs."
    ),
    "仅识别ModManifest，不执行包内代码；依赖与可能的Elevated Permissions由游戏确认。": (
        "Identify ModManifest without executing package code. Let the game confirm "
        "dependencies and any Elevated Permissions."
    ),
    "仅资源包；同名成套文件必须完整；脚本/LogicMods不当作资源包": (
        "Resource packages only. Keep all same-name companion files together; do not "
        "treat scripts or LogicMods as resource packages."
    ),
    "仅选择有 ModInfo.xml 的完整模组，不把多个可选版本混成一个安装。": (
        "Select only complete mods containing ModInfo.xml. Do not merge multiple "
        "optional versions into one installation."
    ),
    "仅部署官方非 VR dinput8.dll，保留已有文件冲突与备份确认；不安装 VR 或 C# API 包。": (
        "Deploy only the official non-VR dinput8.dll, retaining existing-file "
        "conflict and backup confirmations. Do not install the VR or C# API packages."
    ),
    "从该作品官方 ZIP 保留结构；32/64 位和代理 DLL 必须匹配，不自动覆盖已有加载器。": (
        "Preserve the layout of the game's official ZIP. Match the 32/64-bit "
        "architecture and proxy DLL; do not automatically overwrite an existing "
        "loader."
    ),
    "以 .mod 所在目录为整体，不丢配套资源；目录名与模块名称要求必须校验。": (
        "Treat the directory containing .mod as one unit and retain companion "
        "resources. Validate directory-name and module-name requirements."
    ),
    ("作者匹配的 Steam build；示例为 v1.224 输入修复"): (
        "The author's matching Steam build; the example is the v1.224 input fix"
    ),
    "作者指定 Content 子目录": "The Content subdirectory specified by the author",
    "作者指定整包/根目录方案": "Author-specified complete-package/game-root workflow",
    "作者指定旧版 resources/app/.webpack 等目录；不在未知布局强装": (
        "Author-specified legacy directories such as resources/app/.webpack; do not "
        "force installation into an unknown layout"
    ),
    "作者指定根目录与插件目录": "Author-specified game root and plugin directories",
    ("作者指定的 Scholarship Edition 版本"): (
        "The Scholarship Edition version specified by the author"
    ),
    "作者指定的游戏版本": "The game version specified by the author",
    "作者明确支持的当前 RDR2 build": "The current RDR2 build explicitly supported by the author",
    ("作者明确要求的目录、DLL、资源"): (
        "Directories, DLLs and resources explicitly required by the author"
    ),
    "作者明确路径的成品包": "Finished packages with author-specified paths",
    "作者规定的override资源目录": "The override resource directory specified by the author",
    "使用作者提供的 Linux Steam 安装教程；IL2CPP依赖和Proton环境须先准备。": (
        "Follow the author's Linux Steam installation guide. Prepare IL2CPP "
        "dependencies and the Proton environment first."
    ),
    "使用官方匹配加载器；非 VR 仅取 dinput8.dll；Proton 合并 dinput8 原生 DLL override。": (
        "Use the matching official loader. For non-VR, take only dinput8.dll; merge "
        "the native dinput8 DLL override into Proton launch options."
    ),
    "使用游戏或Skyve管理playset、依赖与授权；不直接复制PDX缓存到BepInEx。": (
        "Use the game or Skyve to manage playsets, dependencies and authorization. "
        "Do not directly copy the PDX cache into BepInEx."
    ),
    "依作者要求的 UE、游戏及加载器版本": "The UE, game and loader versions required by the author",
    ("依赖erf/dazip和manifest的包不可按loose override处理"): (
        "Packages depending on erf/dazip and manifests are not loose-file overrides."
    ),
    "保持Enderal master与SkyUI主文件、Steam/GOG配置分开；当前运行时以游戏包为准": (
        "Preserve the Enderal master and SkyUI master files, and keep Steam/GOG "
        "configuration separate. Use the runtime supplied with the game."
    ),
    "保持Game前缀仅一层，避免Game/Game；需要当前游戏分支对应的MOD": (
        "Keep exactly one Game prefix to avoid Game/Game. The mod must match the "
        "current game branch."
    ),
    "保持包要求的相对目录；脚本/配置安装不能任意覆盖用户ini": (
        "Preserve the package's required relative directories. Script/configuration "
        "installations must not arbitrarily overwrite the user's ini."
    ),
    "保持官方服务器离线默认；保存文件可用独立savefile；不自动改为online": (
        "Keep the default offline setting for official servers. A separate savefile "
        "can isolate saves; do not automatically switch to online."
    ),
    "保留 ROM 外的合法资源；不要重犯旧 Vortex 只截取 nativePC/rom 的漏文件问题。": (
        "Retain valid resources outside ROM. Do not repeat the old Vortex omission "
        "caused by extracting only nativePC/rom."
    ),
    "保留 common 与所有版本文件夹，让游戏选择匹配分支；不能删除旧分支做扁平化。": (
        "Preserve common and all version folders so the game can choose the matching "
        "branch. Do not flatten the layout by deleting older branches."
    ),
    "保留nativePC相对路径，不生成nativePC/nativePC；所需加载器依MOD类型和版本": (
        "Preserve nativePC-relative paths and avoid nativePC/nativePC. Loader "
        "requirements depend on the mod type and version."
    ),
    "保留不同版本文件夹及 LoadFolders.xml，不只拷贝当前版本目录。": (
        "Preserve version-specific folders and LoadFolders.xml, rather than copying "
        "only the current-version directory."
    ),
    (
        "保留外部启动器和依赖安装；Steam 为 bin/Win64_Shipping_Client，Xbox 为 "
        "Gaming.Desktop.x64_Shipping_Client。"
    ): (
        "Retain external launcher and dependency installation. Steam uses "
        "bin/Win64_Shipping_Client; Xbox uses Gaming.Desktop.x64_Shipping_Client."
    ),
    (
        "保留多层内容包目录，检查 UniqueID、MinimumApiVersion、Dependencies；不把 "
        "XNB 包伪装成 SMAPI 包。"
    ): (
        "Preserve nested content-pack directories and check UniqueID, "
        "MinimumApiVersion and Dependencies. Do not present XNB packages as SMAPI "
        "packages."
    ),
    ("保留已有 ASI 共享加载器，位数必须匹配。"): (
        "Preserve the existing shared ASI loader and match its architecture."
    ),
    "保留文件名、配套文件和依赖；不重排 IO Store 配对名称。": (
        "Preserve filenames, companion files and dependencies. Do not rename or "
        "rearrange IO Store pairs."
    ),
    "先判别版本；相同目录/资源冲突需预览；版本分支不能混装": (
        "Identify the version first. Preview directory/resource conflicts and do not "
        "mix version branches."
    ),
    (
        "先安装 Reloaded-II 与 gbfrelink.utility.manager；2.0 "
        "系列资产与表格式不同，不能承诺旧模组兼容。"
    ): (
        "Install Reloaded-II and gbfrelink.utility.manager first. Version 2.0 uses "
        "different assets and table formats; compatibility with older mods cannot be "
        "promised."
    ),
    "先安装OpenMW；保留多data目录顺序；不改原版Morrowind.ini冒充OpenMW配置": (
        "Install OpenMW first and preserve the order of multiple data directories. "
        "Do not modify the original Morrowind.ini as a substitute for OpenMW "
        "configuration."
    ),
    "先安装与当前作品及 RT/非 RT 分支匹配的官方 REFramework 并运行一次。": (
        "Install the official REFramework matching this game and its RT/non-RT "
        "branch, then run the game once."
    ),
    "先安装与游戏版本匹配的 SMAPI；内容包还需 manifest 指定的框架。": (
        "Install SMAPI matching the game version first. Content packs also require "
        "the framework specified by their manifest."
    ),
    ("先安装官方me3 Linux版本并用该游戏profile启动"): (
        "Install the official me3 Linux version first and launch through this game's profile"
    ),
    "先安装对应加载器；不同加载器不能混为一个reframework目录": (
        "Install the corresponding loader first. Do not combine different loaders "
        "into one reframework directory."
    ),
    "先安装对应构建UE4SS；合并DLL覆盖启动项；mod启用清单单独保存": (
        "Install the matching UE4SS build first. Merge DLL-override launch options "
        "and save the mod enablement list separately."
    ),
    ("先安装对应游戏的 REFramework 并运行一次游戏。"): (
        "Install the matching REFramework for the game and run the game once first."
    ),
    (
        "先按当前 MOD 文档安装该游戏对应 BepInEx 与依赖；Mono、IL2CPP、x86/x64 及 "
        "Linux/Proton 不可混装。"
    ): (
        "Install the game's matching BepInEx and dependencies according to the "
        "current mod documentation first. Do not mix Mono, IL2CPP, x86/x64 or "
        "Linux/Proton builds."
    ),
    "先查看折叠的安装方案，选择已实现的受限格式；其它包使用作者指定工具或显式根目录模式。": (
        "Expand the installation methods first and choose an implemented limited "
        "format. Use the author's specified tool or explicit game-root mode for "
        "other packages."
    ),
    ("先确定x64架构及目标游戏；任何DLL都不自动执行"): (
        "Confirm x64 architecture and the target game first. Do not automatically execute any DLL."
    ),
    "先解析依赖、主文件和负载顺序；未实现相应格式前交由MO2/Vortex/LOOT外部流程": (
        "Parse dependencies, master files and load order first. Use external "
        "MO2/Vortex/LOOT workflows until the corresponding format is implemented."
    ),
    "先识别用户数据覆盖目录，不自动创建Windows junction到Linux路径": (
        "Identify the user-data override directory first. Do not automatically "
        "create a Windows junction to a Linux path."
    ),
    ("先辨别Mono/IL2CPP、引擎分支和加载器，不按DLL后缀猜测。"): (
        "Identify Mono/IL2CPP, engine branch and loader first. Do not guess from a DLL extension."
    ),
    "先通过 SRML 安装器完成加载器注入；不同游戏 Slime Rancher 2 不使用此目录。": (
        "Use the SRML installer to inject the loader first. Slime Rancher 2 is a "
        "different game and does not use this directory."
    ),
    "先验证真实游戏目录、目标文件和完整相对路径；原始 ARC/DAT/EXE 补丁、自动安装器须转手动。": (
        "Validate the actual game folder, target files and complete relative paths "
        "first. Raw ARC/DAT/EXE patches and automated installers require manual "
        "handling."
    ),
    "具体整合包的当前版本": "The current version of the specific mod collection",
    "前置组件、启动项和DLL冲突先检查；同包可含多类型": (
        "Check dependencies, launch options and DLL conflicts first. One package may "
        "contain several types."
    ),
    "加载器ABI、VC运行库和Proton DLL覆盖需外部配置；不自动覆写现有代理": (
        "Loader ABI, VC runtimes and Proton DLL overrides require external "
        "configuration. Do not automatically overwrite an existing proxy."
    ),
    "加载器安装、.NET/IL2CPP 生成与 Proton 依赖先使用官方流程；插件不执行包内安装器。": (
        "Use the official workflow for loader installation, .NET/IL2CPP generation "
        "and Proton dependencies first. The plugin does not run installers from "
        "archives."
    ),
    "加载顺序 / Workshop 依赖管理": "Load order / Workshop dependency management",
    "加载顺序 / 配置 / 原文件替换": "Load order / configuration / original-file replacement",
    "匹配 A20/A21/1.x/2.x 等明确发布分支；不跨版本假定兼容": (
        "Match an explicitly published A20/A21/1.x/2.x branch; do not assume "
        "cross-version compatibility"
    ),
    "单体 nightly 明确不支持旧非 RT；必须选择旧版匹配发行，不自动升级为单体版。": (
        "The unified nightly explicitly excludes legacy non-RT branches. Select a "
        "matching legacy release; do not automatically upgrade to the unified build."
    ),
    "历史 .pak 包；上游已标 deprecated": "Historical .pak packages; marked deprecated upstream",
    "历史 BepInEx 生态": "Historical BepInEx ecosystem",
    "历史/明确BepInEx MOD": "Historical/explicitly identified BepInEx mods",
    "历史DAIMod分支": "Historical DAIMod branch",
    "历史ModEngine2方案": "Historical ModEngine2 workflow",
    "历史Sekiro ModEngine": "Historical Sekiro ModEngine",
    "历史Steam1.6.1170→2.2.6": "Historical Steam 1.6.1170 → 2.2.6",
    "原始sps/xpps需要重打包；修改主档必须备份；不自动运行包内bat/exe": (
        "Raw sps/xpps requires repacking. Back up modifications to main archives; do "
        "not automatically run bat/exe files from the package."
    ),
    "原版 / GOTY；不兼容Remastered": "Original / GOTY; not compatible with Remastered",
    ("原版 1.x；Endless Ragnarok 2.x 须兼容的新 manager"): (
        "Original 1.x; Endless Ragnarok 2.x requires a compatible new manager"
    ),
    "原版Data Files": "Original Data Files",
    "原版Morrowind/GOTY": "Original Morrowind/GOTY",
    "原版与Scholar架构和渲染器不同；先确认对应加载器已安装": (
        "The original and Scholar versions use different architectures and "
        "renderers. Confirm that the corresponding loader is installed first."
    ),
    "原版模块": "Base-game modules",
    "原版游戏与OpenMW是不同运行方式；同AppID不能推定MWSE MOD兼容OpenMW。": (
        "The original game and OpenMW use different runtimes. A shared AppID does "
        "not establish that MWSE mods are compatible with OpenMW."
    ),
    "原版资源包": "Base-game resource packs",
    "原生 Linux用户路径 .local/share/Colossal Order/Cities_Skylines/Addons/；Proton路径另算": (
        "Native Linux user path: .local/share/Colossal "
        "Order/Cities_Skylines/Addons/; handle the Proton path separately"
    ),
    "原生archive资源": "Native archive resources",
    "只为已检测到的旧平铺加载器提供；不能将新 ue4ss 子目录删掉以迁就旧布局。": (
        "Use only with a detected legacy flat-layout loader. Do not remove the new "
        "ue4ss subdirectory to force compatibility with the old layout."
    ),
    "只处理明确override资源；附加冒险和整包替换走作者流程": (
        "Handle only explicitly identified override resources. Follow the author's "
        "workflow for additional adventures and complete-package replacements."
    ),
    "只用于明确要求ME2的MOD；不称为最新；按作者配置启动": (
        "Use only for mods explicitly requiring ME2. Do not call it the latest "
        "option; launch with the author's configuration."
    ),
    "只用明确游戏版本的加载器；不自动执行归档中的程序": (
        "Use only loaders for an explicitly supported game version. Do not "
        "automatically run programs from archives."
    ),
    "只管理经过预览的完整 BepInEx/plugins 包；patchers、monomod、loader/core 需独立确认。": (
        "Manage only complete, previewed BepInEx/plugins packages. patchers, monomod "
        "and loader/core require separate confirmation."
    ),
    ("只适用于.daimod作者指定的DAI构建/补丁"): (
        "Only DAI builds/patches specified by the .daimod author"
    ),
    "同Nexus域名但236430与335300必须独立识别；下载文件版本不能仅凭MOD编号决定。": (
        "Although they share a Nexus domain, 236430 and 335300 must be identified "
        "separately. A mod ID alone cannot determine the correct download version."
    ),
    ("同stem文件一起启停；子目录作为一个MOD整体处理"): (
        "Enable or disable same-stem files together. Treat a subdirectory as a complete mod."
    ),
    "同stem的pak/utoc/ucas/sig作为同一个MOD": "pak/utoc/ucas/sig files sharing a stem form one mod",
    ("同一游戏两个 AppID 属于发行版分支，不凑数计作两个游戏。"): (
        "The two AppIDs for this game represent edition branches, not two separate games."
    ),
    "含游戏相对资源目录的 ZIP": "ZIP containing game-relative resource directories",
    "启用与排序": "Enabling and ordering",
    ("外部工具重打包原游戏资源并备份"): (
        "External tools repack original game resources and create backups"
    ),
    "存在多个MOD ID与地图项时需要游戏内存档/服务器配置确认。": (
        "Multiple mod IDs and map entries require confirmation in the in-game "
        "save/server configuration."
    ),
    "安装 / 更新 SMAPI 本体": "Install / update SMAPI itself",
    "安装前预览文件并备份，禁用只撤销本插件拥有的文件。": (
        "Preview files and create backups before installation. Disabling a mod "
        "removes only files managed by this plugin."
    ),
    ("完整规范Game目录或明确的enc_regulation.bnd.dcx"): (
        "A complete standard Game directory or an explicitly identified enc_regulation.bnd.dcx"
    ),
    "完整识别 PalSchema 元数据与子模块；混合 PAK 与数据须同一事务管理。": (
        "Identify all PalSchema metadata and submodules. Manage mixed PAK and data "
        "files in the same transaction."
    ),
    "官方 SDK MOD / mod.io / Workshop": "Official SDK mods / mod.io / Workshop",
    "官方安装器所检测的游戏根目录": "Game root detected by the official installer",
    ("官方建议 RedManager；根目录需对应 SonsOfTheForest.exe。"): (
        "The official recommendation is RedManager. The game root must contain SonsOfTheForest.exe."
    ),
    ("官方建议Linux使用SMM，避免过时SML2手工方法。"): (
        "Official guidance recommends SMM on Linux instead of outdated manual SML2 workflows."
    ),
    "对应原版/Ultimate": "Match original/Ultimate",
    "对应当前 Steam build 的插件": "Plugins matching the current Steam build",
    "对应当前World/Iceborne构建": "Match the current World/Iceborne build",
    "对应本作 mod_order.txt 机制": "This game's mod_order.txt mechanism",
    "对应游戏的REFramework构建；稳定/开发nightly分开": (
        "REFramework build for the corresponding game; keep stable and development "
        "nightlies separate"
    ),
    "对应运行时F4SE EXE/DLL + Data": "F4SE EXE/DLL + Data for the matching runtime",
    "工具作者的layout一致性声明不等于本插件已游戏实测": (
        "A tool author's claim of layout consistency does not establish that this "
        "plugin has been tested in-game."
    ),
    "已存在BK2影片替换": "Replacement of existing BK2 videos",
    "已安装兼容 PalSchema 的当前 UE4SS": "Current UE4SS with a compatible PalSchema installation",
    "已完成安装方式与版本分支研究；目录识别不代表支持全部 MOD 或已完成游戏内验证。": (
        "Installation methods and version branches have been researched. Catalog "
        "recognition does not establish support for every mod or completed in-game "
        "validation."
    ),
    ("已明确以Data为根的散装textures/meshes/scripts及资源归档"): (
        "Loose textures/meshes/scripts and resource archives explicitly rooted at Data"
    ),
    ("已生成的规范cache_pc/psarc目录包"): (
        "An already-generated standard cache_pc/psarc directory package"
    ),
    (
        "已用当前源码证实新旧路径；没有凭印象标注某个游戏更新版本号作为切换阈值，"
        "须依包类型与作者声明选择。"
    ): (
        "Current source confirms both old and new paths. No game-update version was "
        "guessed as the changeover threshold; select the workflow from the package "
        "type and author instructions."
    ),
    "已证实的Game目录资源替换": "Verified Game-directory resource replacement",
    "平台DLL覆盖和游戏更新兼容需另行验证；禁用不删除加载器被其他MOD共享的组件": (
        "Verify platform DLL overrides and game-update compatibility separately. "
        "Disabling a mod must not remove loader components shared with other mods."
    ),
    "建议由 tModLoader 游戏内 Workshop 下载、启用及重载；不写 Steam Workshop 缓存。": (
        "Prefer downloading, enabling and reloading through tModLoader's in-game "
        "Workshop. Do not write to the Steam Workshop cache."
    ),
    "当前 MOD 数据树": "Current mod data tree",
    "当前 MelonLoader stable 0.7.3 不代表所有旧 MOD 可直接升级": (
        "Current MelonLoader stable 0.7.3 does not mean that every older mod can be "
        "upgraded directly"
    ),
    "当前 RimSort 及游戏版本": "Current RimSort and game versions",
    "当前 UE4SS 目录布局": "Current UE4SS directory layout",
    "当前 Vortex/MO2 2026 源码路线；以具体 MOD 作者的资源版本为准": (
        "Current Vortex/MO2 2026 source workflow; follow the individual mod author's "
        "resource version"
    ),
    "当前1.11.240": "Current 1.11.240",
    ("当前Steam/GOG安装，按具体游戏构建匹配"): (
        "Current Steam/GOG installations; match the specific game build"
    ),
    "当前Steam1.7.104→2.3.1": "Current Steam 1.7.104 → 2.3.1",
    "当前上游明确区分Patch6/7/8；不能统一套旧modsettings模板。": (
        "Current upstream distinguishes Patch6/7/8. Do not reuse one old modsettings "
        "template for all of them."
    ),
    ("当前作者Linux教程要求 MelonLoader >=0.7.3；Starlight stable v4.0.4"): (
        "The author's current Linux guide requires MelonLoader >=0.7.3; Starlight stable v4.0.4"
    ),
    ("当前兼容游戏分支：nightly-01432 统一 REFramework.zip"): (
        "Currently compatible game branches: nightly-01432 unified REFramework.zip"
    ),
    ("当前官方分发页优先于陈旧GitHub Releases"): (
        "The current official distribution page takes priority over outdated GitHub Releases"
    ),
    "当前插件只管理游戏根目录，用户目录路径需要专用受限目标，暂由游戏内管理。": (
        "The current plugin manages only the game root. User-directory paths require "
        "a dedicated restricted target; use in-game management for now."
    ),
    "当前松散 MOD 数据目录": "Current loose-file mod data directory",
    "当前根目录部署引擎不能写用户数据目录；该模式需外部工具。": (
        "The current game-root deployment engine cannot write to user-data "
        "directories. This mode requires external tools."
    ),
    "当前没有在me3稳定支持列表发现DSR，保持外部工具与手动路径。": (
        "DSR was not found in the current stable me3 support list. Retain external "
        "tools and manual workflows."
    ),
    "当前通过跨平台 Lumafly 完成下载、依赖、启禁与API切换。": (
        "Use cross-platform Lumafly for downloads, dependencies, enabling/disabling "
        "and API switching."
    ),
    "必须保留游戏分支、QModManager、SMLHelper及mod.json依赖的组合。": (
        "Preserve the required combination of game branch, QModManager, SMLHelper "
        "and mod.json dependencies."
    ),
    "必须先安装Winch；由官方社区开源管理器处理loader、启禁、更新。": (
        "Install Winch first. Use the official community open-source manager for the "
        "loader, enabling/disabling and updates."
    ),
    "必须读取 MOD 明确需求；不自动运行未知注入器或修改原 EXE。": (
        "Read the mod's explicit requirements. Do not automatically run unknown "
        "injectors or modify the original EXE."
    ),
    "必须读取Game/安装目标/替代项；不能把三作混到统一根目录": (
        "Read Game, installation targets and alternatives. Do not combine all three "
        "games under one root."
    ),
    ("必须读取PAK元数据及依赖；不能把UE PAK安装器用于Larian PAK"): (
        "Read PAK metadata and dependencies. Do not use a UE PAK installer for Larian PAKs."
    ),
    ("成品PSARC/DSAR或需要重打包的资源"): (
        "Finished PSARC/DSAR packages or resources requiring repacking"
    ),
    (
        "截至核查 manager stable 2.1.0；上游 2026 年公开 issue 906 记录 Steam ASI "
        "启动与映射盘问题，属于 Proton 未验证限制。"
    ): (
        "The checked stable manager release is 2.1.0. Upstream public issue 906 from "
        "2026 reports Steam ASI launch and mapped-drive problems; Proton "
        "compatibility remains unverified."
    ),
    ("拒绝把 LogicMods/UE4SS/配置/加载器混为普通资源 PAK。"): (
        "Do not treat LogicMods, UE4SS, configuration files or loaders as ordinary resource PAKs."
    ),
    "指定 LML 版本与游戏 build": "The specified LML version and game build",
    "按 MOD 作者声明的游戏分支": "The game branch specified by the mod author",
    "按 MOD 的 RedLoader / 游戏版本要求": "Follow the mod's RedLoader / game-version requirements",
    "按 MOD 的配置说明": "Follow the mod's configuration instructions",
    ("按 ModManifest.json 与当前游戏 SDK 兼容声明"): (
        "Compatibility declared by ModManifest.json and the current game SDK"
    ),
    ("按MOD作者标记的Hades游戏版本；不是Hades II新框架"): (
        "The Hades game version specified by the mod author; not the new Hades II framework"
    ),
    "按Patch生成modsettings.lsx并保留既有项目；未实现前交由BG3MM/MO2/Vortex": (
        "Generate modsettings.lsx for the relevant Patch and preserve existing "
        "entries. Use BG3MM/MO2/Vortex until this is implemented."
    ),
    ("按Starlight发布页的游戏与 MelonLoader 版本组合"): (
        "Use the game and MelonLoader version combination listed on the Starlight release page"
    ),
    ("按moddesc目标LE1/LE2/LE3生成DLC与对应游戏数据"): (
        "Generate DLC and corresponding game data for the LE1/LE2/LE3 target specified by moddesc"
    ),
    ("按作者标注的游戏版本与 BepInEx 主版本选择"): (
        "Select the game version and BepInEx major version specified by the author"
    ),
    ("按包内明确标记分类，不能仅按 .pak 扩展名猜测。"): (
        "Classify using explicit archive markers, not the .pak extension alone."
    ),
    ("按当前 MBINCompiler / AMUMSS 支持版本"): (
        "Versions supported by the current MBINCompiler / AMUMSS"
    ),
    ("按当前Hades II构建与Hell2Modding nightly精确匹配"): (
        "Precisely match the current Hades II build and Hell2Modding nightly"
    ),
    "按游戏 1.x / 2.x 架构匹配工具": "Match the tools to the game's 1.x / 2.x structure",
    ("按游戏Patch和构建；原生Linux/macOS版本另行验证"): (
        "Match the game Patch and build; verify native Linux/macOS versions separately"
    ),
    "按游戏和DLC版本": "Match game and DLC versions",
    "按游戏提供的影片文件匹配": "Match the video files supplied with the game",
    "按游戏更新/REF版本/插件ABI匹配": "Match the game update, REF version and plugin ABI",
    "排除无源码且只有“下载点击这里”的伪mod manager仓库；本项基于可读的真实MIT打包工具。": (
        "Repositories containing only a download link and no source were excluded. "
        "This entry is based on a readable, actual MIT-licensed packaging tool."
    ),
    "插件不自动运行任意modfile安装指令或Python；目前外部工具处理。": (
        "The plugin does not automatically run arbitrary modfile installation "
        "instructions or Python. Use external tools for now."
    ),
    "插件检查并合并启动项；资源包确认安装时备份并启用所需资源加载开关。": (
        "The plugin checks and merges launch options. When resource-package "
        "installation is confirmed, it backs up and enables the required "
        "resource-loading options."
    ),
    (
        "搜索缓存中的 LabX1 模板当前 GitHub API "
        "已不可访问，不作为最新开源证据；采用官方 PZwiki 路径说明。"
    ): (
        "The cached LabX1 template is no longer accessible through the current "
        "GitHub API, so it is not used as current open-source evidence. Official "
        "PZwiki path documentation is used instead."
    ),
    ("支持REDmod的游戏版本；区别于普通archive模组"): (
        "Game versions supporting REDmod; separate from ordinary archive mods"
    ),
    "支持版本由 About/About.xml supportedVersions 与 LoadFolders.xml 声明，例如 1.5/1.6": (
        "Supported versions are declared by About/About.xml supportedVersions and "
        "LoadFolders.xml, for example 1.5/1.6"
    ),
    "文件夹名称必须和.uplugin名称相同；依赖与平台二进制由SMM解决。": (
        "The folder name must match the .uplugin name. Let SMM handle dependencies "
        "and platform binaries."
    ),
    "文档Mods层": "Documents Mods layer",
    "新 REFramework.zip 统一取代旧 per-game ZIP；禁止按 latest 盲取旧资产名。": (
        "The new unified REFramework.zip replaces the old per-game ZIPs. Do not "
        "blindly request old asset names from latest."
    ),
    "新 Unity IL2CPP 引擎 MOD": "Mods for the new Unity IL2CPP engine",
    "新仓库README明确开发状态，没有正式release或功能完整UI": (
        "The new repository README explicitly identifies development status, with no "
        "formal release or complete UI."
    ),
    "新旧BA2格式、F4SE DLL与Address Library需分别匹配；更新游戏不表示旧MOD仍兼容。": (
        "Match old/new BA2 formats, F4SE DLLs and Address Library separately. "
        "Updating the game does not establish compatibility with older mods."
    ),
    ("新版fbmod；旧1.0.x须update-mod转换"): (
        "New fbmod format; legacy 1.0.x requires update-mod conversion"
    ),
    ("新目录不能静默接收旧 .pak 并假称兼容。"): (
        "Do not silently accept old .pak files in the new directory and claim compatibility."
    ),
    "旧 BepInEx MOD 不等于当前官方SDK MOD；必须按包中入口类型选择。": (
        "Legacy BepInEx mods are not current official SDK mods. Select by the "
        "package's entry-point type."
    ),
    "旧 JavaScript / Electron 引擎包": "Legacy JavaScript / Electron engine packages",
    "旧 PAK MOD 路线": "Legacy PAK mod workflow",
    ("旧 SR2E 与新 Starlight 不自动等同"): (
        "Do not automatically equate legacy SR2E with the newer Starlight"
    ),
    ("旧 Technical Test / Early Access ModImporter"): (
        "Legacy Technical Test / Early Access ModImporter"
    ),
    "旧 UE4SS 2.5.2 / 3.0.0 发行结构": "Legacy UE4SS 2.5.2 / 3.0.0 release layout",
    "旧 UE4SS 平铺 Mods 布局": "Legacy UE4SS flat Mods layout",
    "旧 per-game/TDB DLL + Lua": "Legacy per-game/TDB DLL + Lua",
    "旧Frosty1.0.6.3；按游戏profile": "Legacy Frosty 1.0.6.3; match the game profile",
    "旧archive/pc/patch教程仅供历史；XL文件需要对应ArchiveXL依赖": (
        "Old archive/pc/patch instructions are historical only. XL files require the "
        "matching ArchiveXL dependency."
    ),
    "旧式 XNB 替换包": "Legacy XNB replacement packages",
    "旧引擎完整相对路径覆盖": "Legacy-engine overrides with complete relative paths",
    "旧扩展Mods/Mods.txt布局": "Legacy extension Mods/Mods.txt layout",
    "旧扩展启用清单与新UE4SS结构不同，先读包结构和作者说明": (
        "The old extension's enablement list differs from the new UE4SS structure. "
        "Read the package layout and author instructions first."
    ),
    ("旧版0.1.x加载器；me3迁移需作者确认"): (
        "Legacy 0.1.x loader; migration to me3 requires author confirmation"
    ),
    "旧版1.10.163": "Legacy 1.10.163",
    "旧非 RT 分支加载器": "Legacy non-RT branch loader",
    ("旧非 RT 分支；RE2 TDB66 / RE3 TDB67 / RE7 TDB49"): (
        "Legacy non-RT branches; RE2 TDB66 / RE3 TDB67 / RE7 TDB49"
    ),
    "明确override文件树": "Explicitly identified override file tree",
    "明确声明 BepInEx 的包": "Packages explicitly identified as BepInEx",
    "明确游戏相对路径资源": "Resources with explicit game-relative paths",
    "明确的脚本及原生目录包": "Packages with explicit script and native directories",
    "显式nativePC目录树": "Explicit nativePC directory tree",
    "普通pak与LogicMods脚本蓝图区分；不得从文件扩展名推断完整兼容": (
        "Distinguish ordinary paks from LogicMods scripts/Blueprints. A file "
        "extension does not establish full compatibility."
    ),
    ("普通模型bnd/原始dds不可当成原生loose replacer"): (
        "Do not treat ordinary model bnd files or raw dds files as native loose-file replacements."
    ),
    "普通资源 PAK": "Ordinary resource PAKs",
    "最新stable BepInEx不等于兼容Unity6 IL2CPP；需要作者当前指定的构建。": (
        "The latest stable BepInEx does not necessarily support Unity6 IL2CPP. Use "
        "the build currently specified by the author."
    ),
    "有FOMOD安装器或多个可选版本时必须选择分支，禁止全部解压": (
        "A FOMOD installer or multiple optional variants requires choosing a branch. "
        "Do not extract every option."
    ),
    "有归档内部合并、冲突资源时使用作者指定工具；不按扩展名猜装。": (
        "Use the author's specified tool for internal archive merging or conflicting "
        "resources. Do not infer installation behavior from the extension."
    ),
    "未正式发布的master重写；不默认安装": "Unreleased master rewrite; do not install by default",
    "未进行 Steam Deck 或游戏内验证；方法记录不是跨版本兼容性保证。": (
        "No Steam Deck or in-game validation was performed. A documented method is "
        "not a guarantee of compatibility across versions."
    ),
    "本轮未找到可充分核验且可直接复用的当前开源DAIMod安装器，不自动安装": (
        "This research did not find a sufficiently verifiable current open-source "
        "DAIMod installer suitable for direct reuse. No automatic installation is "
        "provided."
    ),
    "本轮未核验可安全泛化的原生RE资源自动激活路线，保留外部工具和显式根目录预览": (
        "This research did not verify a safe general-purpose automatic activation "
        "workflow for native RE resources. Retain external tools and explicit "
        "game-root previews."
    ),
    "本项只计一款游戏，包含同AppID的Classic/Definitive方法分支。": (
        "This entry counts as one game and includes Classic/Definitive method "
        "branches sharing the same AppID."
    ),
    ("标准/VR分开；只安装与当前选定游戏运行时对应的分支"): (
        "Keep standard and VR separate. Install only the branch matching the selected game runtime."
    ),
    "标准文件名为 mod.manifest（XML）；优先解析 modid，缺失时不可猜测 ID 直接安装。": (
        "The standard filename is mod.manifest (XML). Parse modid first; do not "
        "guess an ID and install if it is absent."
    ),
    "核查日期 2026-10-19；只调研公开源码和官方 Steam 身份，未在游戏内验证。": (
        "Checked on 2026-10-19. Research used public source code and official Steam "
        "identities; no in-game validation was performed."
    ),
    "检查匹配游戏版本与 DISABLEMODS.TXT；对开关改名必须备份、可撤销。": (
        "Check the matching game version and DISABLEMODS.TXT. Back up any "
        "toggle-file rename and make it reversible."
    ),
    "次世代1.10.984": "Next-gen 1.10.984",
    "此发行版研究归入已有 divinityoriginalsin2 身份；保留原游戏 ID、Nexus 域名与 MOD 记录。": (
        "Research for this edition belongs to the existing divinityoriginalsin2 "
        "identity. Preserve the original game ID, Nexus domain and mod records."
    ),
    "此目标在用户数据目录而非游戏根目录，目前应由游戏内 MOD 菜单或专用管理器处理。": (
        "This target is in the user-data directory, not the game root. Use the "
        "in-game mod menu or a dedicated manager for now."
    ),
    "没有从README确认可直接根目录复制的统一包规范，因此不猜路径自动部署。": (
        "The README did not establish a universal package layout suitable for direct "
        "game-root copying, so no path is guessed for automatic deployment."
    ),
    "注入器、纹理和内容加载器": "Injectors, textures and content loaders",
    ("涉及归档失效、合并与特殊选项时留给外部管理器。"): (
        "Leave archive invalidation, merging and special options to an external manager."
    ),
    ("游戏内 Workshop / Resource Packs 指定目录"): (
        "Directory specified by in-game Workshop / Resource Packs"
    ),
    "游戏内效果取决于具体 MOD、游戏版本及作者前置要求。": (
        "In-game results depend on the particular mod, game version and "
        "author-specified requirements."
    ),
    "游戏内资源包系统支持的版本": "Versions supported by the in-game resource-pack system",
    "游戏分支/版本需手动核对；新单体版不支持旧 RE2/RE3/RE7 非 RT 分支。": (
        "Check the game branch/version manually. The new unified build does not "
        "support the old RE2/RE3/RE7 non-RT branches."
    ),
    ("游戏官方MOD/Workshop来源不由插件直接接管或删除"): (
        "The plugin does not directly take over or delete official game mods/Workshop sources."
    ),
    "游戏根目录 + Data": "Game root + Data",
    "游戏根目录 + Data/Scripts": "Game root + Data/Scripts",
    "游戏根目录 + mods": "Game root + mods",
    "游戏根目录及Data/Scripts": "Game root and Data/Scripts",
    ("游戏根目录或Data/SFSE/Plugins，按包类型"): (
        "Game root or Data/SFSE/Plugins, depending on the package type"
    ),
    ("游戏版本按MOD说明；WukongMM1.0.0记录布局"): (
        "Follow the mod's game-version requirements; layout documented by WukongMM 1.0.0"
    ),
    "游戏运行时与DLL版本另行核对": "Check the game runtime and DLL version separately",
    ("游戏默认 IL2CPP 与 alternate/Mono 分支需分别匹配"): (
        "Match the game's default IL2CPP and alternate/Mono branches separately"
    ),
    "源码与游戏就绪资源不同，不能把构建脚本当 MOD 直接解压启用。": (
        "Source files differ from game-ready resources. Do not extract and enable "
        "build scripts as though they were finished mods."
    ),
    "独立Cyberpunk扩展当前代码比Vortex内置stub详细；规范目录之外的可选布局不能猜。": (
        "The separate Cyberpunk extension has more detailed current code than the "
        "built-in Vortex stub. Do not guess optional layouts outside the standard "
        "directories."
    ),
    ("独立mod目录与.me3文件；不覆盖游戏原档"): (
        "Separate mod directories and .me3 files; no overwriting original game files"
    ),
    "独立配置和SKSE入口": "Separate configuration and SKSE entry point",
    "现代 BepInEx / Nautilus 插件": "Modern BepInEx / Nautilus plugins",
    "现有 UE4SS 必须检测；不同版本布局不可混装；按 mods.txt 或 enabled.txt 登记。": (
        "Detect the existing UE4SS installation first. Do not mix layouts from "
        "different versions; register mods through mods.txt or enabled.txt."
    ),
    ("现有启动项、DLL代理和Address Library必须保留并核对"): (
        "Preserve and check existing launch options, proxy DLLs and Address Library"
    ),
    "用DSR-TPUP指定含DarkSoulsRemastered.exe的目录；修改会触及原资源，需备份与Restore": (
        "Point DSR-TPUP at the directory containing DarkSoulsRemastered.exe. It "
        "modifies original resources; backups and Restore are required."
    ),
    "用户数据目录 MOD": "User-data-directory mods",
    "用户文档Override": "User Documents Override",
    "用户确认根目录下cache_pc/psarc": "cache_pc/psarc under the user-confirmed game root",
    "用户确认的游戏根目录": "User-confirmed game root",
    ("用户选择的MOD目录 + openmw.cfg 的data/content配置"): (
        "User-selected mod directory + data/content configuration in openmw.cfg"
    ),
    ("由 MOD 声明的 RoRR game build 与 Return Of Modding 版本"): (
        "The RoRR game build and Return Of Modding version specified by the mod"
    ),
    ("由 Paradox Mods 与 MOD manifest 标记的 CS2 游戏版本"): (
        "The CS2 game version identified by Paradox Mods and the mod manifest"
    ),
    "由 Steam 订阅管理；Nexus ZIP 与 Workshop 内容不是相同安装协议。": (
        "Managed through Steam subscriptions. Nexus ZIPs and Workshop content do not "
        "use the same installation procedure."
    ),
    "由MEM重打包到对应游戏资源": "MEM repacks the corresponding game resources",
    "由专用外部工具管理；不直接部署": "Managed by a dedicated external tool; no direct deployment",
    ("由作者规定的资源加载器/Fluffy部署目标决定"): (
        "Destination determined by the author-specified resource loader/Fluffy workflow"
    ),
    ("由当前版本设置及作者文档指定"): (
        "As specified by current-version settings and the author's documentation"
    ),
    ("目录型资源 + esp/esm/omwaddon/omwscripts等"): (
        "Directory-based resources + esp/esm/omwaddon/omwscripts, etc."
    ),
    "目标在游戏Proton用户目录，不在游戏根目录；解析实际用户Documents映射": (
        "The target is in the game's Proton user directory, not the game root. "
        "Resolve the actual user Documents mapping."
    ),
    "确认游戏与MOD版本匹配；保留Data相对路径；DLL/EXE不作为普通资源处理": (
        "Confirm game/mod version compatibility and preserve Data-relative paths. Do "
        "not treat DLL/EXE files as ordinary resources."
    ),
    (
        "示例上游给出 winmm=n,b 的 Proton "
        "设置，须与原启动参数合并；不能据此推定所有 MOD 都是该布局。"
    ): (
        "The upstream example specifies winmm=n,b for Proton. Merge it with existing "
        "launch options; do not infer that every mod uses this layout."
    ),
    "稳定旧版与未发布新重写必须分开；不将存在源码等同于能在SteamOS自动安装。": (
        "Keep the older stable version separate from the unreleased rewrite. "
        "Available source code does not establish automatic installation on SteamOS."
    ),
    "纹理修改会改写游戏资产，必须完整备份；安装顺序依MOD要求": (
        "Texture changes rewrite game assets, so full backups are required. Follow "
        "the mod's installation-order requirements."
    ),
    "联机与反作弊风险须按作者与游戏规则检查；不能承诺 MOD 可在联网对战使用。": (
        "Check the author and game rules for online-play and anti-cheat risks. Mod "
        "compatibility with online multiplayer cannot be promised."
    ),
    "联网时所有玩家/房间兼容要求由MOD作者说明，插件不自动修改匹配或反作弊配置。": (
        "Follow the mod author's player/lobby compatibility requirements for online "
        "play. The plugin does not automatically alter matchmaking or anti-cheat "
        "configuration."
    ),
    "脚本、菜单和配置合并": "Script, menu and configuration merging",
    "自包含资源 MOD 目录": "Self-contained resource mod directories",
    "要求唯一现存目标并备份；不能按文件名在多个目录乱猜": (
        "Require a unique existing target and a backup. Do not guess across multiple "
        "directories based on the filename."
    ),
    "识别 SubModule.xml 才路由到 Modules；名称、依赖与版本顺序不可丢失。": (
        "Route to Modules only after identifying SubModule.xml. Preserve names, "
        "dependencies and version ordering."
    ),
    "识别规范目录才能保留树部署，不能把任意Lua/DLL猜成CET/RED4ext": (
        "Identify standard directories before deploying their file tree. Do not "
        "classify arbitrary Lua/DLL files as CET/RED4ext."
    ),
    "该MO2插件仓库已归档且未检测到明确开源许可证，不复制代码": (
        "This MO2 plugin repository is archived and no explicit open-source license "
        "was found; do not copy its code."
    ),
    "该修复声明支持的 Steam 版本": "Steam versions explicitly supported by the fix",
    "语言包伴随 diff 主包、嵌套 .path 信息必须按作者说明保持。": (
        "Keep language packages with their main diff package and preserve nested "
        ".path information as the author instructs."
    ),
    "读取 .XComMod；保留文件结构。": "Read .XComMod and preserve the file layout.",
    "读取 packageId、modDependencies、loadBefore/loadAfter；复制不等于已调整游戏加载顺序。": (
        "Read packageId, modDependencies and loadBefore/loadAfter. Copying files "
        "does not adjust the game's load order."
    ),
    "资源PAK": "Resource PAKs",
    "资源包与 .tmod 不是同一类型；不要向原版根目录释放 .tmod。": (
        "Resource packs and .tmod files are different types. Do not extract .tmod "
        "files into the base game's root."
    ),
    "资源启用需Archive配置；esp/esm/esl加载顺序与SFSE另外处理": (
        "Resource enablement requires Archive configuration. Handle esp/esm/esl load "
        "order and SFSE separately."
    ),
    "运行时1.9.32→SKSE1.7.3": "Runtime 1.9.32 → SKSE 1.7.3",
    ("这些作品不是 RE Engine，不得为它们安装 REFramework。"): (
        "These games do not use RE Engine. Do not install REFramework for them."
    ),
    "选择与当前游戏版本对应的 MOD；未进行 Steam Deck 游戏内验证。": (
        "Select a mod matching the current game version. No Steam Deck in-game "
        "validation was performed."
    ),
    ("通过独立 tModLoader 管理代码 MOD"): (
        "Manage code mods through the separate tModLoader application"
    ),
    ("部分MelonLoader包需其指定版本"): (
        "Some MelonLoader packages require their specifically designated version"
    ),
    "部署不代表启用：通过兼容启动器启用模块；不能自动误称插件排序已经生效。": (
        "Deployment does not enable a module. Enable it through a compatible "
        "launcher; do not claim that plugin ordering has already taken effect."
    ),
    "部署与启用分开；兼容 Feral Linux 原生版前不可使用 Windows 路径规则。": (
        "Treat deployment and enablement separately. Do not use Windows path rules "
        "for the Feral native Linux version without implementing compatibility."
    ),
    "重制版Bethesda数据": "Remastered Bethesda data",
    "重制版UE4SS脚本": "Remastered UE4SS scripts",
    "重制版Unreal资源": "Remastered Unreal resources",
    "需REDmod DLC与部署编译，不是复制info.json即生效": (
        "Requires the REDmod DLC and deployment compilation. Copying info.json alone "
        "does not activate the mod."
    ),
    "需Script Merger或版本对应的合并器；禁止纯覆盖脚本文件解决冲突": (
        "Requires Script Merger or the merger for the matching version. Do not "
        "resolve conflicts by simply overwriting script files."
    ),
    "需依赖加载及Linux/Proton路径验证，目前使用外部安装器。": (
        "Requires dependency loading and Linux/Proton path validation. Use the "
        "external installer for now."
    ),
    "需外部 LML 解释 install.xml 和加载顺序；不能把 lml 文件任意改投 mods/。": (
        "External LML must interpret install.xml and load order. Do not arbitrarily "
        "redirect lml files into mods/."
    ),
    "需外部 Reloaded-II 注册 ffxvi.exe 和兼容 loader；不能只解压 ModConfig.json 即标记游戏可用。": (
        "Requires registering ffxvi.exe and a compatible loader in external "
        "Reloaded-II. Extracting ModConfig.json alone does not make the game ready."
    ),
    "需确认 DLC 实际存在和 MOD 分支，不能仅按相同主 AppID 猜测安装位置。": (
        "Confirm that the DLC is installed and identify the mod branch. Do not infer "
        "the installation location from the shared main AppID alone."
    ),
    "需精确原文件与备份，优先使用 Content Patcher 替代，不猜贴图路径。": (
        "Requires exact original-file matching and backups. Prefer a Content Patcher "
        "alternative; do not guess texture paths."
    ),
    ("需要 BPModLoader/作者指定加载器的版本"): (
        "Versions requiring BPModLoader or the author's specified loader"
    ),
    "需要保存用户已有启用顺序；未实现并测试配置合并前由游戏启动器确认。": (
        "Preserve the user's existing enablement order. Confirm through the game "
        "launcher until configuration merging is implemented and tested."
    ),
    "需要匹配的 ScriptHook 等外部前置；不覆盖多个 MOD 共用代理 DLL。": (
        "Requires matching external dependencies such as ScriptHook. Do not "
        "overwrite a proxy DLL shared by multiple mods."
    ),
    "需要原始资源解析与重新构建；保留外部工具，不自动修改原始 data.i。": (
        "Requires parsing and rebuilding original resources. Use external tools; do "
        "not automatically modify the original data.i."
    ),
    "需要合法 Terraria 和独立 tModLoader；版本分支、存档目录与模组必须一致。": (
        "Requires a legitimate Terraria installation and separate tModLoader. Match "
        "the version branch, save directory and mods."
    ),
    "需要在对应Profile中启用；modsettings.lsx备份合并，不能照搬BG3 Patch8格式": (
        "Enable the mod in the matching Profile. Back up and merge modsettings.lsx; "
        "do not reuse the BG3 Patch8 format."
    ),
    "需要对应版本加载器、启用登记或文本合并；不能只复制到 ~mods 即声称成功。": (
        "Requires the matching loader, enablement registration or text merging. "
        "Copying files to ~mods alone does not establish a successful installation."
    ),
    "需要对应用户配置与依赖，先识别DOCS_MOD/作者说明；不猜裸pak性质": (
        "Requires matching user configuration and dependencies. Identify DOCS_MOD or "
        "follow author instructions; do not guess the role of a bare pak."
    ),
    ("需要该游戏专用REFramework dinput8.dll，启动项保留并合并"): (
        "Requires that game's REFramework dinput8.dll. Preserve and merge launch options."
    ),
    ("需解析和合并AddIns.xml；保持已装DLC和用户清单"): (
        "Parse and merge AddIns.xml while preserving installed DLC and user manifests."
    ),
    ("非官方传统MOD；按游戏更新与MOD版本选择"): (
        "Traditional unofficial mods; select by game update and mod version"
    ),
    "顺序配置要保留非本插件条目，未实现事务化合并前只提供手动说明。": (
        "Preserve entries not managed by this plugin in load-order configuration. "
        "Provide manual instructions until transactional merging is implemented."
    ),
    "须由对应版本 LooseFileLoader 支持并开启所需开关；不推断包内命名空间。": (
        "The matching LooseFileLoader version must support the resources and have "
        "the required options enabled. Do not infer the archive's internal namespace."
    ),
}
