# AKM771 Jailbreak Repo

iOS 越狱插件源（APT），适用于 iOS 12~14（iPhone 5s 及以上，arm64）。

## 添加源

在 Cydia / Sileo / Zebra 中「添加软件源」：

```
https://akm771.github.io/jailbreak-repo/
```

## 包含
- **越狱杀毒防护** (`com.home.jailbreakav`) — 只读扫描越狱环境：越狱插件 tweak / hosts / APT 源 / App 与 SUID / SSH 端口 / LaunchDaemons

## 说明
- 源由 `_gen_index.py` 生成索引（Packages / Packages.gz / Packages.bz2 / Release）
- deb 放在 `debs/` 目录
