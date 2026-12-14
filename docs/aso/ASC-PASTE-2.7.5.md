# App Store Connect 粘贴清单 · Brainfool / 傻了么 · `2.7.5`

> 纯复制粘贴。iPhone-only（`supportsTablet: false`）— **不要**上传 iPad 截图。  
> 元数据可挂版本 **2.7.5**。仓库营销版本已对齐 `2.7.5`。  
> moyun-aso：http://localhost:3001/apps/cmvhl2grk000s01ocm7kyk3fw/actions

---

## 0. 行动中心（先做）

1. 打开行动中心链接（上）。
2. 找到「修复审计弱项：截图」→ **Dismiss**  
   备注：`iPhone-only, supportsTablet=false — no iPad screenshots`
3. 其余「未覆盖关键词」行动：ASC 发布后再等采集；勿为讨好工具塞整短语进 Keywords。

---

## 1. 新建 / 打开版本 `2.7.5`

App Store Connect → 傻了么 / Brainfool → **+ 版本**（或已有 `2.7.5`）

### 1.1 更新说明 · 中国区

```
· 未完成的一局可以跨天继续，通关或认怂后再迎下一题
```

### 1.2 What's New · United States

```
· Unfinished puzzles carry across days—finish or bail, then get the next one.
```

（隐私政策与权限无变更。本版相对 `2.6.x` 无变盘。）

---

## 2. 美国区（English U.S.）产品页

路径：App 信息 / 版本本地化 → **United States**

### 2.1 副标题（Subtitle · ≤30）

```
Daily logic puzzles & roast
```

### 2.2 关键词（Keywords · ≤100 · 逗号后无空格）

整段替换（**已去掉**与副标题重复的 `logic`/`puzzles`；**不含** `rust`）：

```
iq,test,brain,nonogram,picross,takuzu,binairo,slitherlink,sudoku,mind,games,training,maze,game
```

（94/100。副标题已索引 daily / logic / puzzles / roast。）

### 2.3 描述（Description）

```
Brainfool is a minimalist daily logic puzzle: one active brain game at a time.

Open the app and get a board—Sudoku, Takuzu (binary), Nonogram / Picross, or Slitherlink—chosen for you. Finish or bail, then get a sharp little send-off. Unfinished boards carry across days; the next puzzle arrives only after you clear or bail.

· One game at a time—not an endless brain-training gym
· Fully offline; progress stays on your device
· Difficulty quietly adapts—no badges, no mode picker
· Streak shields, month calendar, and gallery keep the habit gentle

No leaderboards, no friends list, no fill-in hints. Just this one logic puzzle.

Open today. One board. Finish or bail.
```

> 描述**不要**写 IQ test / official IQ / medical。

---

## 3. 中国区产品页

路径：本地化 → **中国大陆**

### 3.1 副标题

```
每天一题，毒舌收尾
```

### 3.2 关键词

```
数独,数绘,数回,二进制,益智,逻辑,脑力,每日,谜题,离线,无广告,takuzu,nonogram,picross,slitherlink
```

### 3.3 描述

```
傻了么是一款极简的每日逻辑益智：一次只开一局脑力谜题。

打开 App，系统在数独、二进制（Takuzu）、数绘（Nonogram / Picross）、数回（Slitherlink）里随机给你这一题。玩完或认怂，都会收到一句带点毒舌的收尾。未完成可以跨天继续，通关或认怂后再迎下一题。

· 一次一局，不做成刷题工具箱
· 离线也能玩，进度保存在本机
· 难度会按你的节奏悄悄调整，不做难度徽章
· 连签护盾、月历与图鉴，温和陪你养成习惯

没有排行榜，没有好友，没有填格提示。专注这一局。

打开 App，就玩今天这一局。通关或认怂，都行。
```

---

## 4. iPhone 截图（建议 · 仅 iPhone 6.1″/6.3″（Dynamic Island · medium）槽）

**禁止：** iPad 尺寸 / iPad 预览 / 任何带 `DEV 调试` 的源图。

成品已生成：[`docs/aso/screenshots/`](./screenshots/README.md)（`en/` · `zh/` · **1206×2622**，ASC 6.1″/6.3″ 灵动岛中等屏；勿用旧的 1206×2622）。  
创意审计（Cursor 代跑）：[`screenshots/CREATIVE-AUDIT.md`](./screenshots/CREATIVE-AUDIT.md)。

| # | 画面 | EN 叠字 | 中 叠字 |
| ---: | --- | --- | --- |
| 1 | 盘面 | One logic puzzle a day | 打开就是今天这一局 |
| 2 | 结果页毒舌 | Sharp send-off | 每天一题，毒舌收尾 |
| 3 | 第二种玩法 | Four logics. Still one deal. | 四种正经谜题，仍是一天一局 |
| 4 | Carry 叙事 | Cross midnight. Same board. | 未完成？跨天继续 |
| 5 | 月历 / 图鉴 | A gentle month of puzzles | 温和的一个月 |
| 6 | 离线 / 认怂 | Fully offline. Zero ads. | 全程离线，无广告 |

勿写：高难度 / 无限关卡 / 排行榜 / 提示 / 会员 / 官方智商测试。

---

## 5. 提交后核对

- [ ] 版本号 `2.7.5`；更新说明已粘
- [ ] 美区副标题 / Keywords / 描述已替换
- [ ] 中国区副标题 / 关键词 / 描述已替换
- [ ] 无 iPad 截图
- [ ] iPhone 6.1″/6.3″ 已换 `docs/aso/screenshots/` 新图（无 DEV）
- [ ] 美区叠字含 logic / puzzle(s)；中区用 `zh/`
- [ ] moyun-aso：iPad 行动已 Dismiss
- [ ] 发布后 1–3 天：搜 `logic puzzles` / `iq test` 看是否进结果

---

## 6. 与 moyun-aso OPEN 行动对照

| 行动 | 本清单 |
| --- | --- |
| `iq test` / `logic puzzles` 等 8 词 | §2 副标题 + Keywords 拆词 |
| 截图 · iPad | §0 Dismiss；§4 不做 |
| 截图 · 文案含词 | §4 叠字 |

详细说明另见 `docs/CONFIGURATION.md` →「产品页文案（ASO）」。
