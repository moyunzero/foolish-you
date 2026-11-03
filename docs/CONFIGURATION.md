<!-- generated-by: gsd-doc-writer -->

# Configuration

This document describes how **傻了么 (Brainfool)** is configured: Expo app metadata, EAS build profiles, TypeScript constants, local persistence keys, styling toolchain, and optional environment overrides.

## Environment variables

The app is **offline-first** and does not require environment variables for core gameplay. No `process.env` reads exist in application code today.

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| *(none in repo)* | — | — | No `EXPO_PUBLIC_*` or other env vars are defined in source. |

`.env.example` documents conventions only:

- Copy to `.env.local` for local overrides (never commit real `.env` files).
- Use **`EXPO_PUBLIC_*`** only for values safe to embed in the client bundle.
- Apple/Google signing credentials belong in **EAS Secrets** or local `~/.eas`, not in the repository.

## Expo app config (`app.json`)

Primary Expo configuration (static JSON, no `app.config.js`).

| Area | Value | Notes |
|------|-------|-------|
| Display name | 傻了么 | User-facing app name |
| Slug / scheme | `foolish-you` | Deep links and Expo project slug |
| Version | `2.7.2` | Marketing version (aligned with `package.json`) |
| UI style | `dark` | System appearance default |
| New architecture | `true` | React Native new arch enabled |
| Entry | `expo-router/entry` | Set in `package.json` `main` |
| Plugins | `expo-router`, `expo-font`, `expo-localization`, `expo-notifications`, `@react-native-community/datetimepicker` | Router, fonts, locale, local reminders |
| iOS bundle ID | `com.moyunzero.foolish-you` | `buildNumber`: `30` in `app.json` → next production build **31** (`autoIncrement`) |
| Android package | `com.moyunzero.foolishyou` | `versionCode`: `3` |
| Splash / icons | `./assets/*` | Background `#0a0a0a` (matches design canvas) |

`expo.extra.eas.projectId` links the repo to EAS project `c966dcb9-f523-46a1-aa38-00053eb7d8d4`. <!-- VERIFY: EAS project ownership and dashboard URL if documenting for a team -->

## EAS build (`eas.json`)

| Profile | Purpose | Key settings |
|---------|---------|--------------|
| `development` | Dev client | `developmentClient: true`, internal distribution |
| `preview` | Internal QA | Internal distribution; Android `buildType: apk` |
| `production` | Store builds | `autoIncrement: true` for build numbers |

CLI requires **EAS CLI >= 16.0.0**. `appVersionSource` is `local` (`ios.buildNumber` in `app.json`; production profile uses `autoIncrement`).

npm scripts:

```bash
npm run build:preview:android
npm run build:preview:ios
npm run build:production
```

Submit profile `production` is defined but empty in-repo; store credentials are configured in EAS. <!-- VERIFY: App Store Connect / Play Console linkage in EAS dashboard -->

## Store distribution

| Channel | Status | Notes |
|---------|--------|-------|
| **iOS App Store** | **Live `2.5.0`** | [App Store](https://apps.apple.com/app/id6770218110) · Bundle `com.moyunzero.foolish-you` · CN「傻了么」/ US「Brainfool」 |
| **Google Play** | Not published | Package `com.moyunzero.foolishyou` configured in `app.json` only |

### iOS build number vs App Store Connect

`eas.json` uses `appVersionSource: local` and production `autoIncrement: true`. Each production iOS build bumps `app.json` → `ios.buildNumber` before compiling.

If upload fails with **「捆绑包版本必须高于之前上传的版本 "N"」** / *build number already used*:

1. Open App Store Connect → your app → **Activity** (or the version’s build list) and note the **highest build number already uploaded** (e.g. `25`).
2. Set `app.json` → `expo.ios.buildNumber` to that number (e.g. `"25"`), save, then run a **new** production build — `autoIncrement` will produce **N+1** (e.g. `26`).
3. Submit the **new** `.ipa` from that build. Re-submitting an old artifact with the same build number always fails.

Previously `appVersionSource` was `remote`; EAS remote counter (`eas build:version:get`) can drift from App Store Connect if builds were uploaded outside EAS or counters were reset. Local source avoids that mismatch for store releases.

### App Store · 更新说明（`2.7.2` What's New · 待粘贴）

粘贴到 App Store Connect → 版本 **2.7.2** → **更新说明**（中/英各一份）。隐私政策与权限无变更。  
**一键粘贴清单：** [`docs/aso/ASC-PASTE-2.7.2.md`](./aso/ASC-PASTE-2.7.2.md)

> Carry（方案 A）：未完成的一局可跨天继续；通关或认怂后再迎下一题。  
> **本版无变盘（no board-drift）**：未改 `APP_SALT`、生成器或日题选题；日题 `STORAGE_VERSION` 仍为 **3**；Carry 为行为-only（无新 daily snapshot 字段）；未开的日期盘面与 `2.6.x` 一致。  
> `2.7.2` = 营销小版本（ASO 文案定稿 + store binary）；相对 `2.7.x` 无玩法/存储变更（no board-drift）。

**中文（傻了么 · 中国区）**

```
· 未完成的一局可以跨天继续，通关或认怂后再迎下一题
```

**English（Brainfool · United States）**

```
· Unfinished puzzles carry across days—finish or bail, then get the next one.
```

### App Store · 更新说明（`2.7.0` What's New · 归档）

曾准备挂 `2.7.0`；现以 **`2.7.2`** 为准发版粘贴（文案同 Carry 一句）。勿再新建 `2.7.0` 除非 ASC 已存在该版本草稿。

### App Store · 更新说明（`2.6.0` What's New · 待粘贴）

粘贴到 App Store Connect → 版本 **2.6.0** → **更新说明**（中/英各一份）。隐私政策与权限无变更。

> Host-Crafted Feel：Undo / 笔记 / 拖填 / 热区 / 首遇 demo / 触感为主；招牌微交互一笔带过。  
> **本版无变盘（no board-drift）**：未改 `APP_SALT`、生成器或日题选题；未开的日期盘面与 `2.5.0` 一致。

**中文（傻了么 · 中国区）**

```
· 撤销上一步编辑，填错不用重来
· 数独支持候选笔记，当日进度会保留
· 二进制与数绘可拖填；数回边线更好点
· 第一次碰到新题型，有可跳过的短演示
· 填格、冲突、通关与认怂多了轻触感
· 通关或认怂时，棋盘会有一小下招牌反馈
```

**English（Brainfool · United States）**

```
· Undo the last edit when you mis-tap
· Sudoku pencil notes, kept for the same day
· Drag-fill on Binary and Nonogram; easier Slitherlink edges
· First time on a new puzzle type: a short, skippable demo
· Light haptics on fill, conflict, clear, and bail
· A brief board signature moment when you clear or bail
```

### App Store · 更新说明（`2.5.0` What's New · 已上架）

已用于 App Store Connect → 版本 **2.5.0** → **更新说明**（中/英各一份）。隐私政策与权限无变更。

> Content Depth（原单独规划的 `2.4.2`）与 Adaptive Mastery **一并**随本版上架；未单独发布 `2.4.2`。

**中文（傻了么 · 中国区）**

```
· 数独、二进制的一周难度节奏更清楚：周一更轻松，周日更有挑战
· 数回难度梯度拉宽；数绘图案库扩充到 120
· 四种玩法会按你的掌握度悄悄调整难度，仍是一天一局
· 本机记录已玩过的盘面，减少短期内重复撞题
· 更新后，尚未游玩的日期盘面可能变化；进行中的进度会保留
```

**English（Brainfool · United States）**

```
· Clearer week rhythm for Sudoku and Binary—easier Mondays, tougher Sundays
· Wider Slitherlink stretch; Nonogram library expanded to 120
· All four puzzles quietly adapt to your mastery—still one game a day
· Local history avoids recent boards so repeats feel rarer
· After updating, boards for dates you have not opened yet may change; in-progress progress is kept
```

### App Store · 更新说明（`2.4.1` What's New · 已上架）

粘贴到 App Store Connect → 版本 **2.4.1** → **更新说明**（中/英各一份）。隐私政策与权限无变更。

**中文（傻了么 · 中国区）**

```
· 游戏页更干净：顶栏精简，放弃入口退后，确认改成底部面板
· 结果页先看 punchline，「结局」与「数据」分区更清楚
· 修复月历周六列空白等问题
```

**English（Brainfool · United States）**

```
· Cleaner play screen: slim header, quieter bail link, bottom-sheet confirm
· Results lead with the punchline; clearer outcome vs stats sections
· Calendar Saturday column fix and polish
```

### App Store · 更新说明（`2.4.0` What's New · 已上架）

粘贴到 App Store Connect → 版本 **2.4.0** → **更新说明**（中/英各一份）。隐私政策与权限无变更。

**中文（傻了么 · 中国区）**

```
· 每周日开出「周日特辑」：进游戏多一句仪式感问候，通关或认怂也更有约会感——不加压、不额外一局
· 数绘图案库大幅扩充，更多幽默小图轮着来
· 修复与体验优化
```

**English（Brainfool · United States）**

```
· Sundays get a Sunday Special: a short ritual greeting in-game, and warmer roast energy on clear or bail—still one puzzle a day, no harder rules
· More Nonogram pictures in the pool—extra cheeky 8×8 grids to rotate through
· Bug fixes and polish
```

可选截图：`docs/qa/v2.4-sunday-special/evidence/20260715/screenshots/01-sunday-game-subline.png.png`、`04-sunday-complete-roast.png.png`。

### App Store · 更新说明（`2.3.0` What's New · 已上架）

粘贴到 App Store Connect → 版本 **2.3.0** → **更新说明**（中/英各一份）。隐私政策与权限无变更。

**中文（傻了么 · 中国区）**

```
· 同一种谜题玩顺手了，偶尔会在结果页多一句「你今天格外顺」——不比较、不排行
· 还是老规矩：来得勤有近况、好久不见会欢迎，认怂不打击
· 修复与体验优化
```

**English（Brainfool · United States）**

```
· When the same puzzle type clicks, you might get a quiet “that felt smooth” line—no rankings, no speed battle
· Same gentle rules: show-up streak lines when you’re on a roll, welcome back after a break, no pile-on when you bail
· Bug fixes and polish
```

可选截图：`docs/qa/v2.3-same-type-smoother/evidence/20260629/screenshots/01-result-smoother-growth-line.png`。

### App Store · 更新说明（`2.2.0` What's New · 已上架）

粘贴到 App Store Connect → 版本 → **更新说明**（中/英各一份）。隐私政策与权限无变更。

**中文（傻了么 · 中国区）**

```
· 通关后，来得勤时会多一句「近况」——不唠叨，只在值得说的时候说
· 月历里本月总结更有人味；比上个月多坚持时，会轻轻点一下
· 好久不见再来，即使今天认怂，也会欢迎回来
· 修复与体验优化
```

**English（Brainfool · United States）**

```
· After you clear a puzzle, a gentle “you’ve been showing up” line when you’re on a roll—not every day
· Month calendar summary feels more personal; see when you’re ahead of last month
· Welcome back—even on a bail-out day after a long break
· Bug fixes and polish
```

可选截图：`docs/qa/v2.2-gentle-growth/evidence/20260620/screenshots/`（结果页成长行 02/04/06，月历 delta 05，英文 08）。

Retention and acquisition KPIs: **App Store Connect → Analytics** (no third-party analytics SDK in-app). See README § 版本与规划.

Public privacy policy URL (configure in App Store Connect): `constants/legal.ts` → `PRIVACY_POLICY_URL` (GitHub Pages under `docs/` — ensure Pages deploy is live before store review).

### App Store · 产品页文案（ASO 轻改 · 待粘贴）

**目的：** 去掉「高难度」硬预期，对齐一次一局 + Carry + 毒舌仪式 + 静默自适应；兼顾品类搜索词；不承诺多题/排行/提示。  
**操作：** App Store Connect → App 信息 → 本地化（中国区 / 美国区）→ **关键词** + 副标题 + 描述。通常**不需**重新提审二进制；若 ASC 要求随版本元数据提交，建议挂 `2.7.2`。  
**一键粘贴：** [`docs/aso/ASC-PASTE-2.7.2.md`](./aso/ASC-PASTE-2.7.2.md)（含 iPad 行动 Dismiss、美/中区全文、截图叠字）。

#### 关键词（Keywords · ≤100 characters · 逗号分隔、逗号后无空格）

Apple 会索引 App 名 + 副标题 + 本字段；字段内**不要重复**已在名/副标题出现的词（US 副标题已有 `puzzle`，故用复数 `puzzles` 与 `brain` 组合覆盖 *brain puzzle*）。

拆词可同时覆盖工具建议的：*iq test* · *logic puzzles* · *brain puzzle* · *nonogram* · *brain training* · *brain test* · *mind games* · *brain games* · *logic games* · *maze puzzle*，并补上品类真名（sudoku / picross / takuzu / slitherlink）。

**United States（94 / 100）— 整段粘贴到 ASC → Keywords**（勿与副标题重复 `logic`/`puzzles`；勿写 `rust`）

```
iq,test,brain,nonogram,picross,takuzu,binairo,slitherlink,sudoku,mind,games,training,maze,game
```

**中国区（≤100 字）— 整段粘贴**

```
数独,数绘,数回,二进制,益智,逻辑,脑力,每日,谜题,离线,无广告,takuzu,nonogram,picross,slitherlink
```

> **描述勿写「IQ test / official IQ / medical」**：关键词仅用于发现；正文保持「daily logic / brain puzzle」即可，避免审核误判为测评类 App。

#### 副标题

**副标题（≤30 字 · 中国区）**

```
每天一题，毒舌收尾
```

**副标题（≤30 characters · United States）**

```
Daily logic puzzles & roast
```

（原 `One puzzle. Sharp send-off.` 可留作备选；上句把 *daily / logic / puzzles* 放进副标题索引，毒舌仍用 *roast* 占位。）

#### 描述

**描述（中国区 · 替换「高难度」版）**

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

**Description（United States · Brainfool）**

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

#### 截图（转化 · 工具提示 3.2 → 10）

ASC 截图建议顺序（竖屏真机、少字、第一张必须像「能玩」）：

1. 盘面（数独或数绘，格线清晰）  
2. 结果页毒舌 punchline（品牌记忆）  
3. 月历四态 / 图鉴  
4. Carry「继续」首页（跨夜未完成）  
5. 可选：二进制或数回，证明四种玩法  

> **勿写：** 高难度 / 最难 / 无限关卡 / 排行榜 / 提示 / 会员福利 / 官方智商测试。与产品红线冲突。

## Application constants (`constants/config.ts`)

Central runtime constants for puzzles, persistence, and debouncing.

| Constant | Value | Role |
|----------|-------|------|
| `APP_SALT` | `foolish-you-v1` | Date-seed salt (client-visible, not a secret). Same calendar day + device → same daily puzzle. |
| `STORAGE_KEY` | `@foolish-you/daily-v1` | AsyncStorage key for daily game snapshot |
| `STREAK_STORAGE_KEY` | `@foolish-you/streak-v1` | AsyncStorage key for streak state |
| `STREAK_STORAGE_VERSION` | `3` | Streak schema (adds `freezeCount`, `lastFreezeGrantWeekKey`, `freezeConsumedSessionKey`) |
| `COMPLETION_HISTORY_STORAGE_KEY` | `@foolish-you/completion-history-v1` | Rolling completion records for stats |
| `COMPLETION_HISTORY_STORAGE_VERSION` | `3` | Completion history schema (v2 adds `outcome`; v3 adds optional `gameType`) |
| `COMPLETION_HISTORY_MAX_ENTRIES` | `90` | Cap on stored completion rows |
| `RATING_STORAGE_KEY` | `@foolish-you/rating-v1` | Rating prompt counters / last prompt date |
| `RATING_STORAGE_VERSION` | `1` | Rating state schema |
| `MASTERY_STORAGE_KEY` | `@foolish-you/mastery-v1` | Per-gameType FSRS-lite mastery blob (v2.5) |
| `MASTERY_STORAGE_VERSION` | `1` | Mastery state schema (`byType` rows) |
| `PLAYED_HASH_STORAGE_KEY` | `@foolish-you/played-hash-v1` | Per-gameType FIFO ring of recent completed puzzle hashes (v2.5 DIV-01) |
| `PLAYED_HASH_STORAGE_VERSION` | `1` | Played-hash ring schema (`version` + `byType` string arrays) |
| `FIRST_INTRO_STORAGE_KEY` | `@foolish-you/first-intro-v1` | First-type intro seen flags (own key; FEEL-05) |
| `FIRST_INTRO_STORAGE_VERSION` | `1` | First-intro schema (`version` + `seenByType`) |
| `PLAYED_HASH_RING_CAPACITY` | `200` | Max hashes retained per `gameType` (FIFO drop oldest) |
| `AVOID_HASH_MAX_ATTEMPTS` | `40` | Generate/select retries while hash is in the avoid set (DIV-02) |
| `RECOVERY_LOG_STORAGE_KEY` | `@foolish-you/snapshot-recovery-log-v1` | Ring buffer of snapshot recovery events |
| `RECOVERY_LOG_MAX_ENTRIES` | `10` | Max recovery log entries retained |
| `STORAGE_VERSION` | `3` | Persisted snapshot schema version (v2 drops legacy `puzzleStub`; v3 optional `sudokuNotes` sibling) |
| `SUDOKU_GIVEN_COUNT` | `30` | Given cells for 9×9 Sudoku |
| `SUDOKU_MAX_GEN_ATTEMPTS` | `50` | Generator retry cap |
| `BINARY_GIVEN_COUNT` | `24` | Given cells for 8×8 Takuzu (~38%) |
| `BINARY_MAX_GEN_ATTEMPTS` | `40` | Generator retry cap |
| `SLITHERLINK_MIN_CLUES` | `18` | Minimum clue cells for 7×7 Slitherlink dailies |
| `SLITHERLINK_MAX_GEN_ATTEMPTS` | `50` | Slitherlink generator retry cap |
| `SLITHERLINK_EDGE_HIT_RADIUS` | `20` | Preferred edge tap radius (px) in `lib/puzzles/slitherlink/hitTest.ts`; effective = `min(radius, cellStep/2)` so cell-center stays null on small boards (min step 32); larger preferred radius eases mid-edge taps, widens corner H/V ambiguity |
| `PLAY_STATE_DEBOUNCE_MS` | `300` | Debounce before writing play state to disk |
| `GROWTH_SMOOTHER_MIN_SAMPLES` | `3` | Same-type smoother: min prior completions (same `gameType` + `weekdayBand`) |
| `GROWTH_SMOOTHER_MEDIAN_RATIO` | `0.75` | Smoother triggers when today `elapsedMs` **<** median × ratio (strict) |

Changing `APP_SALT` or daily selection logic without product approval breaks **daily determinism** for existing users.

## Development flags (`constants/dev.ts`)

All dev-only behavior is gated by `__DEV__` (stripped from production builds).

| Export | Default | Behavior |
|--------|---------|----------|
| `DEV_TOOLS_ENABLED` | `__DEV__` | Enables dev tools panel |
| `DEV_TOOLS_BAR_HIDDEN_DEFAULT` | `false` | Dev bar visible on launch in dev builds |
| `DEV_FORCE_GAME_TYPE` | `null` | Force `sudoku` \| `binary` \| `nonogram` \| `slitherlink` when set; `null` = date-seed random (production behavior) |
| `getDevForceGameType()` | — | Returns `null` outside `__DEV__` regardless of constant |

`DEV_FORCE_GAME_TYPE` applies when creating a **new** today snapshot (e.g. after dev “reset today” or clearing storage). It does not affect release builds.

## Design tokens (`constants/design.ts` + Tailwind)

Colors are defined in three places that should stay aligned:

1. **`constants/design.ts`** — `colors` object for inline styles (ActivityIndicator, Reanimated, dynamic layout).
2. **`tailwind.config.js`** — NativeWind `className` tokens (`canvas`, `accent-sunset`, etc.).
3. **`global.css`** — CSS variables under `:root` for BEM-style utilities.

| Token | Hex | Typical use |
|-------|-----|-------------|
| `canvas` | `#0a0a0a` | App background |
| `canvasCard` / `canvas-card` | `#191919` | Cards |
| `canvasSoft` / `canvas-soft` | `#1a1c20` | Soft surfaces |
| `hairline` | `#212327` | Borders |
| `ink` | `#ffffff` | Primary text |
| `body` | `#dadbdf` | Body text |
| `muted` | `#7d8187` | Secondary text |
| `accentSunset` / `accent-sunset` | `#ff7a17` | Sudoku conflicts, accents |
| `sudokuGiven` / `sudoku-given` | `#b8bcc4` | Given digits |
| `sudokuError` / `sudoku-error` | `#f87171` | Error/conflict digits |
| `primary` / `onPrimary` | `#ffffff` / `#0a0a0a` | Buttons |

See `DESIGN.md` for product-level design rules.

## Local storage keys (AsyncStorage)

| Key | Defined in | Payload | Access |
|-----|------------|---------|--------|
| `@foolish-you/daily-v1` | `constants/config.ts` → `STORAGE_KEY` | `DailySnapshot` JSON (versioned, migrated on load) | `lib/storage/dailyStorage.ts` |
| `@foolish-you/streak-v1` | `constants/config.ts` → `STREAK_STORAGE_KEY` | `StreakState`: `{ currentStreak, lastCheckInDateKey, historicalMax, freezeCount, lastFreezeGrantWeekKey, freezeConsumedSessionKey? }` (schema v3) | `lib/storage/streakStorage.ts` |
| `@foolish-you/completion-history-v1` | `COMPLETION_HISTORY_STORAGE_KEY` | Completion records for weekly stats / backfill | `lib/storage/completionHistoryStorage.ts` |
| `@foolish-you/rating-v1` | `RATING_STORAGE_KEY` | Rating prompt state | `lib/storage/ratingStorage.ts` |
| `@foolish-you/mastery-v1` | `MASTERY_STORAGE_KEY` | Per-gameType mastery (`version` + `byType`) | `lib/storage/masteryStorage.ts` |
| `@foolish-you/played-hash-v1` | `PLAYED_HASH_STORAGE_KEY` | Per-gameType played-hash rings (`version` + `byType`) | `lib/storage/playedHashStorage.ts` |
| `@foolish-you/first-intro-v1` | `FIRST_INTRO_STORAGE_KEY` | Per-gameType first-intro seen flags | `lib/storage/firstIntroStorage.ts` |
| `@foolish-you/snapshot-recovery-log-v1` | `RECOVERY_LOG_STORAGE_KEY` | Recovery event log (dev-visible) | `lib/storage/recoveryLog.ts` |
| `@foolish-you/dev-tools-bar-visible` | `contexts/DevToolsUiContext.tsx` (local constant) | `'1'` / `'0'` for dev bar visibility | Dev builds only |

**Daily snapshot migration:** On load, `migrateSnapshot()` in `lib/storage/snapshotMigration.ts` normalizes v0/v1/v2 data to `STORAGE_VERSION` (3). Snapshots with `version > STORAGE_VERSION` are rejected with a warning. Optional `sudokuNotes` (9×9 bitmasks, bits 1–9) is whitelist-copied only for `gameType === 'sudoku'`; invalid notes are stripped without dropping `playState`. **`recoverSnapshot()`** may repair puzzle data or strip invalid `playState` when `status: 'completed'` but the board is incomplete.

**v2.7.0 ship storage disclose (Carry / SHIP-02):** Marketing `2.7.0` ships Carry as **behavior-only** — daily `STORAGE_VERSION` remains **3** (no new daily snapshot fields). **No board-drift in 2.7.0:** no `APP_SALT`, generator, or daily-selection change; unopened date boards stay identical to `2.6.x`. This is disclosure only — do not bump daily storage for Carry.

**v2.6.0 ship storage disclose (Feel / SHIP-03):** Marketing `2.6.0` ships with daily `STORAGE_VERSION` **3** — optional `sudokuNotes` sibling on the daily snapshot (same-day notes persist; never inside `playState`) — plus `FIRST_INTRO_STORAGE_KEY` / `FIRST_INTRO_STORAGE_VERSION` **1** (`seenByType` flags for FEEL-05). **No board-drift in 2.6.0:** no `APP_SALT`, generator, or daily-selection change; unopened date boards stay identical to `2.5.0`. This is disclosure only — do not invent a second schema bump for ship.

**Native modules (v1.1):** `expo-clipboard` (share card), `expo-store-review` (rating prompt) — bundled with Expo SDK 54; no extra env config.

**Required for gameplay:** None of these keys are pre-seeded; missing keys mean a fresh install flow.

## Storage version bumps

When changing persisted JSON shape, bump the version constant in `constants/config.ts` and add a read/migration path plus tests. Never ship a bump without both.

| Store | Constant | Touch on bump |
|-------|----------|---------------|
| Daily snapshot | `STORAGE_VERSION` | `lib/storage/snapshotValidate.ts`, `snapshotPrep.ts`, `snapshotMigration.ts`, `snapshotLegacy.ts`, golden fixtures in `__tests__/lib/storage/migration/` |
| Streak | `STREAK_STORAGE_VERSION` | `lib/storage/streakStorage.ts`, `__tests__/lib/storage/streakStorage.test.ts` |
| Completion history | `COMPLETION_HISTORY_STORAGE_VERSION` | `lib/storage/completionHistoryStorage.ts`, `lib/storage/backfillCompletionHistory.ts`, related tests |
| Rating prompt state | `RATING_STORAGE_VERSION` | `lib/storage/ratingStorage.ts`, related tests |
| Mastery (per gameType) | `MASTERY_STORAGE_VERSION` | `lib/storage/masteryStorage.ts`, `__tests__/lib/storage/masteryStorage.test.ts` |
| Played-hash ring (per gameType) | `PLAYED_HASH_STORAGE_VERSION` | `lib/storage/playedHashStorage.ts`, `__tests__/lib/storage/playedHashStorage.test.ts` |

Recovery log (`RECOVERY_LOG_*`) and dev-only keys do not use schema version constants — append-only / dev scope only.

Mastery lives under its own key — do **not** bump daily `STORAGE_VERSION` solely for mastery fields.

Played-hash ring lives under its own key (`playedHashStorage`) — introducing or bumping it must **not** bump daily `STORAGE_VERSION` or `MASTERY_STORAGE_VERSION` (D-12).

### Daily snapshot bump history

| Version | Change |
|---------|--------|
| 2 | Drop legacy `puzzleStub` / placeholder puzzles; full givens on disk |
| 3 | Optional `sudokuNotes` sibling on `DailySnapshot` (FEEL-02); never inside `playState` |

## Bundler and styling toolchain

### Babel (`babel.config.js`)

- Presets: `babel-preset-expo` with `jsxImportSource: 'nativewind'`, plus `nativewind/babel`.
- Plugins: `react-native-reanimated/plugin` (**must be last** in the plugins list per Reanimated docs).

### Metro (`metro.config.js`)

- Base: `expo/metro-config` default config.
- Wrapped with `nativewind/metro` and `input: './global.css'`.

### Tailwind / NativeWind (`tailwind.config.js`)

- **Content globs:** `./app/**/*`, `./components/**/*`
- **Preset:** `nativewind/preset`
- **Theme:** extended `colors` mirror `constants/design.ts`

TypeScript: `tsconfig.json` extends `expo/tsconfig.base` with `"strict": true`.

## Required vs optional settings

| Setting | Required? | Failure mode |
|---------|-----------|----------------|
| AsyncStorage | Yes (platform) | Load/save warns and returns null/false; app may start fresh |
| `.env` / `.env.local` | No | Not read by app code today |
| EAS secrets (signing) | Yes for cloud builds | Build fails on EAS without credentials |
| `APP_SALT` / `STORAGE_VERSION` | Compiled in | Changing without migration plan breaks existing installs |

## Defaults summary

- **Daily puzzle type:** Random by local date seed (`APP_SALT` + date key), unless `DEV_FORCE_GAME_TYPE` is set in dev.
- **Persist debounce:** 300 ms (`PLAY_STATE_DEBOUNCE_MS`).
- **Dev tools bar:** Visible on launch in dev (`DEV_TOOLS_BAR_HIDDEN_DEFAULT = false`); toggle via long-press on privacy policy (see dev panel docs).

## Per-environment overrides

| Environment | Mechanism |
|-------------|-----------|
| Local dev | `expo start`; optional `.env.local` with `EXPO_PUBLIC_*` (unused in code today) |
| Dev client | EAS profile `development` |
| Internal QA | EAS profile `preview` (APK on Android) |
| Production | EAS profile `production`; `autoIncrement` build numbers |

`NODE_ENV` / `__DEV__` control dev-only code paths; there are no `.env.development` / `.env.production` files in the repo.

## Related docs

| Doc | Purpose |
|-----|---------|
| [ARCHITECTURE.md](./ARCHITECTURE.md) | Layers, data flow, storage orchestration |
| [DEVELOPMENT.md](./DEVELOPMENT.md) | Verification, frontend CR, DevTools |
| [TESTING.md](./TESTING.md) | Jest layout, CI gates, manual QA |
| [AGENTS.md](../AGENTS.md) | Production invariants, layer rules |
| [README.md](../README.md) | Human onboarding |
| `DESIGN.md` | Visual contract (local, gitignored) |
