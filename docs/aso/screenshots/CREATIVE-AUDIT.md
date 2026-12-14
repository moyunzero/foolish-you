# Creative audit · Brainfool / 傻了么（Cursor 代跑）

> 日期：2026-12-14 · 对象：美区现网 `2.7.4` 六张 iPhone 截图 + 产品页元数据  
> 替代 moyun-aso AI creative（`OPENAI_API_KEY` 未配置，无法 `POST /audit/ai/runs`）  
> 总分语境：库内 overall **62.3 / C**，screenshots 因子 **6.0/10**（iPad fail + 多条 AI check unanswered）

## 现网截图判决

| # | OCR 叠字（库内） | 问题 | 严重度 |
|---|------------------|------|--------|
| 1 | One puzzle a day Still sharp | 画面可玩，但与「一天一局」叙事弱绑定 | medium |
| 2 | Slithe Flin | OCR 糊成乱码；Slitherlink 盘面可读性差 | high |
| 3 | No leaderboards Just today | 卖点对，但未展示四种玩法 | medium |
| 4 | Tap cells Reveal the picture | **底部露出 `DEV 调试`**（开发包泄漏） | **blocker** |
| 5 | Four puzzles One deal per day | 好方向，但与 #1/#3 叙事重复 | low |
| 6 | Bail today It'll wait tomorrow | 认怂人格对，适合保留意象 | low |

**总评：** 现网套图不能再留。DEV 条是商店合规与转化双重事故；叠字未系统覆盖 Carry / 离线 / 月历图鉴；美区第一印象缺英文盘面。

## 产品特色覆盖（对新套图）

对照 `docs/PRODUCT-NARRATIVE.md` 五大卖点：

| 卖点 | 新套图槽位 | 覆盖 |
|------|------------|------|
| 一天一局，系统分配 | 01 | ✅ |
| 毒舌主持人收尾 | 02 · 06 | ✅ |
| 四种正经谜题仍一天一局 | 03 | ✅ |
| Carry 跨天继续 | 04 | ✅ 叠字；⏳ 缺「继续」真机 CTA |
| 离线 + 温和习惯（护盾/月历/图鉴） | 05 · 06 | ✅ |
| 明确不做排行榜 | 05 叠字 | ✅ |

## Icon / 字幕启发式（无 Vision API）

- **Icon：** 未在本轮像素审；商店现网图标保持即可，AI unanswered 不影响上传截图。  
- **首图信息：** 新 01 叠字含 **logic puzzle** + **day**，利于搜索结果缩略认知。  
- **字幕关键词：** EN 叠字含 logic / puzzle(s) / daily / offline；勿写 IQ test。  
- **iPad：** 产品 `supportsTablet: false` → 继续不传 iPad；行动中心已 Dismiss。

## 相对审计分数的预期

换新截图并过审上架后（采集刷新）：

- `screenshots-ipad` 仍会 fail（可接受）  
- `screenshots-captions` / `first-message` / `consistency` 在配好 OpenAI 后应可测  
- 人工预期：screenshots 因子从 ~6 提到 **7.5–8.5**（叠字清晰、无 DEV、叙事完整）

## 下一步

1. ASC 上传 `docs/aso/screenshots/{en,zh}/`  
2. 可选：配 `OPENAI_API_KEY` 后跑正式 AI audit 复核  
3. 补拍：EN 数独/数绘/数回、Carry「继续」首页（隐藏 DEV）
