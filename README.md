# 个人 FnDepot 静态应用源

这是一个尚未部署的 FnDepot 外部源 V2 目录。索引为 [fnpack.json](fnpack.json)，包含 `netbird-fnos` 0.3.3 的 x86、arm 安装包和 `fnos-ui-demo` 0.1.0 的通用静态调试包。另附 [fnos-ui 开发者组件库](developer/fnos-ui/README.md)。

## 内容

- [NetBird 应用说明](netbird/README.md)；安装包在 [packages/](packages/)，图标在 [assets/](assets/)。
- [fnOS UI 组件演示](fnos-ui-demo/README.md) 提供飞牛 FPK 格式的示例包，尚未在真实设备上验证安装；随附完整示例和组件库源码、构建配置及说明。另附 [fnos-ui 组件库构建产物](developer/fnos-ui/README.md)。

## 使用应用源

1. 将本目录的内容保持相对路径完整，托管在 fnOS 设备可以访问的 HTTP 或 HTTPS 静态服务器上。确保 JSON、图标、README 和所有 FPK 都能通过对应 URL 读取；文件大小与 SHA256 应保持不变。
2. 在支持外部源 V2 的 FnDepot 客户端中添加 `fnpack.json` 的完整 HTTP(S) 地址。V2 规范要求客户端版本大于 0.0.7，不支持 `file://` 本地路径。
3. 如果使用 GitHub 仓库地址模式，`fnpack.json` 必须位于该仓库根目录；如果它放在子目录，应添加 JSON 直链。静态托管需提供真实文件内容，而非 HTML 页面或需登录的页面。
4. 在对应架构的 fnOS 设备上分别检查同步、图标、包选择和安装，确认网络及运行条件。实际安装和运行尚未验证。

相对 URL 基于 `fnpack.json` 所在 URL 解析。建议服务器为 FPK 提供准确的 Content-Length 和字节范围请求；若使用 GitHub 等托管服务，应自行确认大文件访问和实际下载行为。本目录尚未发布，也未验证公网可访问性。

## 维护

应用元数据和架构以 FPK 内 manifest 为准。更新版本时应新增版本键和文件地址，重新核对 manifest、字节数和 SHA256，不要静默替换已发布的同版本文件。`run_as` 依据各包内 `config/privilege`：NetBird 为 `root`，演示为 `package`；`install_type` 为空字符串，按 V2 约定表示存储空间。演示包由官方 fnpack 使用 `--nosign` 生成，仅用于本地调试，不应分发或发布。

参考：[FnDepot 外部源 V2 规范](https://github.com/EWEDLCM/FnDepot/blob/main/README.md)；[0999we/FnDepot 旧版源示例](https://github.com/0999we/FnDepot)。前者的 V2 格式和 URL 规则用于本交付，后者展示的是旧版格式，不可直接套用到 V2。
