# left56

这是已发布的 FnDepot 外部源 V2。索引为 [fnpack.json](fnpack.json)，包含 `netbird-fnos` 0.3.4 的 x86、arm 安装包和 Left FNUI 0.1.2 的通用包。另附 [Left FNUI 开发者组件库](developer/fnos-ui/README.md)。

## 内容

- [NetBird 应用说明](netbird/README.md)；安装包在 [packages/](packages/)，图标在 [assets/](assets/)。
- [Left FNUI](fnos-ui-demo/README.md) 提供飞牛 FPK 格式的组件演示，不是官方界面。随附示例、组件库源码、构建配置及说明。另附 [Left FNUI 构建产物](developer/fnos-ui/README.md)。

## 使用应用源

1. 在 FnDepot 客户端中添加源地址 `https://github.com/left56/FnDepot`。客户端版本需大于 0.0.7，且不支持 `file://`。
2. 客户端读取仓库默认分支根目录的 `fnpack.json`。NetBird 0.3.4 和 Left FNUI 0.1.2 的安装包、图标、说明都使用相对地址，分别对应 [packages/](packages/) 与 [assets/](assets/)。
3. 按设备架构选择 NetBird 的 x86 或 arm 包；示例包为通用包。文件大小和 SHA256 以索引为准。
4. 示例包由 fnpack `--nosign` 生成，没有开发者签名，不用于官方应用商城；它只作为这个个人源中的演示包。

相对 URL 基于 `fnpack.json` 所在 URL 解析。GitHub 仓库模式由客户端读取默认分支中的文件。真实设备上的下载、安装和运行仍需单独验证。

## 维护

应用元数据和架构以 FPK 内 manifest 为准。更新版本时应新增版本键和文件地址，重新核对 manifest、字节数和 SHA256，不要静默替换已发布的同版本文件。`run_as` 依据各包内 `config/privilege`：NetBird 为 `root`，演示为 `package`；`install_type` 为空字符串，按 V2 约定表示存储空间。本机没有开发者证书。Left FNUI 和 NetBird 0.3.4 都由官方 fnpack 使用 `--nosign` 生成，没有开发者签名，因此不进入官方应用商城。

参考：[FnDepot 外部源 V2 规范](https://github.com/EWEDLCM/FnDepot/blob/main/README.md)；[0999we/FnDepot 旧版源示例](https://github.com/0999we/FnDepot)。前者的 V2 格式和 URL 规则用于本交付，后者展示的是旧版格式，不可直接套用到 V2。
