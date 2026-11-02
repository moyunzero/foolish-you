# App Store 创意素材 · 产品页标题 & 搜索结果

对齐 Apple [创意素材规范](https://developer.apple.com/cn/help/app-store-connect/reference/app-information/creative-assets-specifications/)（iOS 27+）。

## 上传用文件（无 Alpha）

| 用途 | 语言 | 文件 | 尺寸 |
|------|------|------|------|
| 产品页标题 | 中文 | `header-zh-3840x1646.jpg`（或 `.png`） | 3840×1646 · 21:9 |
| 产品页标题 | English | `header-en-3840x1646.jpg`（或 `.png`） | 同上 |
| 搜索结果 | 中文 | `search-zh-3840x2560.jpg`（或 `.png`） | 3840×2560 · 3:2 |
| 搜索结果 | English | `search-en-3840x2560.jpg`（或 `.png`） | 同上 |

推荐优先上传 **JPEG**（天然无 Alpha，ASC 不易拒）。

`_preview-safe-*.jpg` 仅本地 QA：绿框 = Apple 模板安全区，**不要上传**。

## 安全区（防真机预览截断）

| 素材 | 画布 | 安全区（居中） |
|------|------|----------------|
| 标题 | 3840×1646 | 1646×661 @ (1097, 493) |
| 搜索 | 3840×2560 | 2168×1030 @ (836, 765) |

品牌名、口号、手机 UI **全部落在安全区内**；背景橙色光晕铺满画布。上传后务必在 ASC **预览**里切 iPhone / 横竖屏看一遍。

## 文案（叠在图上）

| | 中文 | English |
|--|------|---------|
| 品牌 | 傻了么 | Brainfool |
| 标题口号 | 每天一题，毒舌收尾 | One puzzle. Sharp send-off. |
| 搜索主句 | 打开就是今天这一局 / 玩完或认怂，毒舌收尾 | Today’s one logic puzzle / Finish or bail — sharp roast |
| 副标 | 数独 · 二进制 · 数绘 · 数回 | Sudoku · Binary · Nonogram · Slitherlink |

未写价格、网址、Apple 奖项、竞品商店 Logo。

## ASC 操作

1. App → 版本 / **素材库** → 上传上述 4 张（中英可各一对）。
2. 版本页 → **产品页面信息** → **标题和搜索结果** → 分别选中文/英文本地化素材。
3. 点 **预览**，确认各机型安全区无裁切。
4. 随版本提交，或素材库单独送审；已审素材可直接换上架版本的标题/搜索图。

## 重新生成

```bash
python3 -m venv /tmp/aso-assets-venv
source /tmp/aso-assets-venv/bin/activate
pip install Pillow
python docs/aso/creative-assets/generate.py
```

截图源：Cursor 项目 assets 下 2026-10-26 真机图（数独/数绘/二进制 + 通关结局）。源图约 470×1024，合成时已放大锐化；若要更清晰，可换更高分辨率截图后重跑脚本。
