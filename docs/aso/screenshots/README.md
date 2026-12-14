# App Store 截图 · iPhone 6.1″/6.3″（1206×2622）

替代线上带 **`DEV 调试`** 的旧截图。暗色画布 + 橙色叠字 + 无 DEV 源图。

> **ASC 槽位：**「带灵动岛的 iPhone（中等显示屏）」/ 6.1″ 或 6.3″。  
> 合法尺寸：**1206×2622**（或 1179×2556）。**1290×2796 会被拒**（那是旧 6.5″/6.7″）。

## 上传文件

| 槽位 | 卖点 | English | 中文 |
| ---: | --- | --- | --- |
| 1 | 一天一局 | `en/01-board-en-1206x2622.jpg` | `zh/01-board-zh-1206x2622.jpg` |
| 2 | 毒舌收尾 | `en/02-roast-en-*.jpg` | `zh/02-roast-zh-*.jpg` |
| 3 | 四种谜题 | `en/03-four-types-en-*.jpg` | `zh/03-four-types-zh-*.jpg` |
| 4 | Carry 跨天 | `en/04-carry-en-*.jpg` | `zh/04-carry-zh-*.jpg` |
| 5 | 月历 / 图鉴 | `en/05-calendar-en-*.jpg` | `zh/05-calendar-zh-*.jpg` |
| 6 | 离线 / 认怂 | `en/06-offline-bail-en-*.jpg` | `zh/06-offline-bail-zh-*.jpg` |

`_contact-en.jpg` / `_contact-zh.jpg` 仅本地 QA，**不要上传**。

## 叠字文案

### English（含 ASO 友好词：logic / puzzle / daily）

1. **One logic puzzle a day** — Open the app. The board is already waiting.  
2. **Sharp send-off** — Finish or bail — then a roast with personality.  
3. **Four logics. Still one deal.** — Sudoku · Takuzu · Nonogram · Slitherlink  
4. **Cross midnight. Same board.** — Unfinished puzzles carry — no silent swap.  
5. **A gentle month of puzzles** — Streak shields · calendar · gallery. No leaderboards.  
6. **Fully offline. Zero ads.** — Progress stays on device. Bail today — it waits.

### 中文

1. **打开就是今天这一局** — 系统替你选题 · 不用翻关卡海  
2. **每天一题，毒舌收尾** — 通关或认怂，都有一句带刺的收场  
3. **四种正经谜题，仍是一天一局** — 数独 · 二进制 · 数绘 · 数回  
4. **未完成？跨天继续** — 同一盘、同一进度 · 通关后再迎新题  
5. **温和的一个月** — 连签护盾 · 月历四态 · 生成本月图鉴  
6. **全程离线，无广告** — 进度本机保存 · 认怂也算认真过今天  

**勿写：** 高难度 / 无限关卡 / 排行榜 / 提示 / 会员 / 官方智商测试。

## ASC 操作

1. App Store Connect → 版本 → **iPhone** → 选 **带灵动岛的 iPhone（中等显示屏）** / **6.1″ 或 6.3″**（不要误传进 6.7″ 旧槽，也不要 iPad / Watch）。  
2. 美区用 `en/`，中国区用 `zh/`，按 01→06 顺序拖入（文件名含 `1206x2622`）。  
3. 预览确认叠字未被刘海裁切。  
4. 创意审计备忘：`CREATIVE-AUDIT.md`（Cursor 代跑，因 moyun-aso 未配 `OPENAI_API_KEY`）。

## 重新生成

```bash
# 1) iPhone 17 sim + Metro dev-client（勿 clearState）
export MAESTRO_DRIVER_STARTUP_TIMEOUT=180000
maestro test .maestro/flows/aso/aso-en-clean-capture.yaml \
  --device "<UDID>" \
  --test-output-dir docs/aso/screenshots/sources-en/clean

# 2) 合成 1206×2622（EN + ZH）
python3 docs/aso/screenshots/generate_screenshots.py
```

依赖：本机 `Pillow`（或 `python3 -m venv /tmp/aso-shots-venv && pip install Pillow`）。

## 源图（EN · 2026-12-14）

| 槽 | 文件 | 说明 |
| ---: | --- | --- |
| 1 | `sources-en/clean/01-board-binary.png` | 二进制盘面 |
| 2 | `sources-en/clean/02-roast.png` | Cleared 结果页 |
| 3 | `sources-en/clean/03-sudoku.png` | 数独 |
| 4 | `sources-en/clean/04-nonogram.png` | 数绘（Carry 叠字叙事） |
| 5 | `sources-en/clean/05-calendar.png` | 月历 sheet |
| 6 | `sources-en/clean/06-bail.png` | Bailed 结果页 |

截前用 Dev **隐藏**（`dev-hide-bar`）；在结果页长按 **Privacy policy** 可再唤出 Dev。勿 `clearState`（会掉 Metro）。

### 截图卫生（勿入画）

| 元素 | 处理 |
| --- | --- |
| **DEV 调试** 条 | Maestro `dev-hide-bar` 或 Dev「隐藏」 |
| **Expo 右上角齿轮**（dev-client FAB） | 截前写偏好并重启：`xcrun simctl spawn "$UDID" defaults write com.moyunzero.foolish-you EXDevMenuShowFloatingActionButton -bool false`，再 `terminate` + `launch` |
| **题型旁 `?` 规则钮** | 产品 UI；营销源图不要带——截前临时关 `showRules` 或截后只用已校对的 `sources-en/clean/` |

Maestro driver 偶发超时时，可用 `simctl io screenshot` + 写 AsyncStorage 换题型（见会话备忘）；仍以 `aso-en-clean-capture.yaml` 为首选。
