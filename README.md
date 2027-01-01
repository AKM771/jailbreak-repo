# AKM771 Jailbreak Repo

iOS 越狱插件源（APT），适用于 iOS 12~14（iPhone 5s 及以上，arm64）。

## 添加源

在 Cydia / Sileo / Zebra 中「添加软件源」：

```
https://akm771.github.io/jailbreak-repo/
```

网页版（含 iOS 版本检测 / 下载 / 反馈邮箱）：
- https://akm771.github.io/jailbreak-repo/index.html
- https://akm771.github.io/jailbreak-repo/page.html?pkg=com.home.jailbreakav

## 包含
- **免签名安装** `com.home.ipainstaller` v1.0 — 选择本地 IPA 直接安装（配合 AppSync Unified 装未签名 IPA）
- **越狱杀毒防护** `com.home.jailbreakav` v1.2 — 只读扫描：系统环境(rootful/rootless 自动适配) / 越狱插件 / 注入框架(frida等) / 已装插件包 / hosts / APT 源 / SUID & App / SSH 端口 / LaunchDaemons / 描述文件 / 可疑临时文件
- **HeySiri 随时唤醒** `com.home.heysirialways` v1.0 — 让 Hey Siri 不用插电也能用

下载页：`page.html?pkg=com.home.ipainstaller`（含 iOS 版本兼容性检测 + 反馈邮箱）

## 反馈
邮箱：1431212150@qq.com