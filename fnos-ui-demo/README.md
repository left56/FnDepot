# Left FNUI

这是 Left FNUI 的交互式 React 示例，包含按钮、输入、开关、标签页、筛选、表格和确认对话框。它是第三方组件演示，不是飞牛官方界面。文件列表和设置均为页面内模拟数据，刷新即重置。

包使用 `package` 用户，不需要 root、TCP 端口或常驻服务。飞牛桌面入口通过 `/cgi/ThirdParty/left-fnui/index.cgi/` 调用 CGI，只读取应用安装目录的 `www` 静态文件。资源地址固定在这个 CGI 路径下，避免桌面打开时找不到脚本和样式。官方文档说明 fnOS 在调用 CGI 前校验 NAS 用户登录态。CGI 拒绝编码路径、目录穿越和符号链接。

## 从源码构建

需要 Node.js/npm 和官方 [fnpack 1.3.3](https://developer.fnnas.com/docs/cli/fnpack/)；下载与构建机系统、架构匹配的版本并赋予执行权限。在本目录运行：

```sh
FNPACK=/绝对路径/fnpack OUTPUT_DIR=/绝对路径/输出目录 ./build.sh
```

脚本在临时目录执行 `npm ci`、TypeScript 类型检查、Vite 构建和 `fnpack build --nosign`，生成 `left-fnui-0.1.1-all.fpk`。它不修改原始组件库项目，也不需要 Go。脚本清理临时构建文件。重建后须重新计算 SHA256 和字节大小并更新上一级 `fnpack.json`；不同构建产生的包字节不一定相同。

**这是未签名的本地调试包。** fnpack 1.3.3 提醒 `--nosign` 仅用于本地调试，不应分发或发布。正式发布需按飞牛的证书要求签名，并重新验证安装包和索引。

已在本地从 FPK 提取资源，验证 manifest、权限配置、相对资源以及 CGI 首页、JS、CSS、404、非法路径和越界路径。**未在真实 fnOS 上安装或验证桌面入口**，实际 CGI 环境和未签名包的安装行为尚待设备验证。

参考：[官方 index.cgi 文档](https://developer.fnnas.com/docs/core-concepts/index-cgi/)。
