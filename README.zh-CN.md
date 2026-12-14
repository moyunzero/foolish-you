# 傻了么 (Brainfool)

[English](./README.md) | **简体中文**

> 一款极简的**每日益智**移动应用：打开后，系统会在 **数独**、**8×8 二进制谜题（Takuzu / Binairo）**、**8×8 数绘（Nonogram / Picross）** 与 **7×7 数回（Slitherlink）** 中随机分配一局。玩完或认怂后，用带点毒舌的文案收尾。仍是一次一局；未完成的盘面可**跨过本地 0 点继续**，通关或认怂后再迎下一题。

<p>
  <img alt="version" src="https://img.shields.io/badge/version-2.7.5-blue" />
  <img alt="platform" src="https://img.shields.io/badge/platform-iOS%20%7C%20Android-lightgrey" />
  <img alt="expo" src="https://img.shields.io/badge/Expo-SDK%2054-000020?logo=expo" />
  <img alt="tests" src="https://img.shields.io/badge/tests-1131%20passing-success" />
</p>

无社交、无排行榜、无填格提示——专注「这一局」（未完成时可跨夜续玩）。

**iOS App Store：** 仓库营销版本 **`2.7.5`**（Carry + ASO 产品页粘贴）。商店页目前仍显示线上 [`2.5.0`](https://apps.apple.com/app/id6770218110)，待更新过审后切换。Android Google Play 尚未发布。

**给 AI / 协作者：** 生产约束与分层规则见 [`AGENTS.md`](./AGENTS.md)；验证、CR、手测清单见 [`docs/DEVELOPMENT.md`](./docs/DEVELOPMENT.md) 与 [`docs/TESTING.md`](./docs/TESTING.md)；GSD 工作流见 [`CLAUDE.md`](./CLAUDE.md)。

---

## 目录

- [功能概览](#功能概览)
- [技术栈](#技术栈)
- [环境要求](#环境要求)
- [快速开始](#快速开始)
- [常用命令](#常用命令)
- [项目结构](#项目结构)
- [开发调试](#开发调试)
- [测试](#测试)
- [构建与发布](#构建与发布)
- [版本与规划](#版本与规划)
- [使用示例](#使用示例)
- [许可证](#许可证)
- [文档](#文档)

---

## 功能概览

| 能力 | 说明 |
|------|------|
| 每日一题 | 按本地自然日 + 种子确定题型与盘面；同一开局日多次打开内容一致 |
| 数独 | 9×9 标准数独，冲突高亮，候选笔记（当日保留），完成 / 认怂 |
| 二进制谜题 | 8×8，每行每列各 4 个 0 与 4 个 1，禁止三连、行列不重复；支持拖填 |
| 数绘 | 8×8 Nonogram，行列提示填格，支持拖填，完成后校验，结果页揭示图案 |
| 数回 | 7×7 Slitherlink，点边画闭合单环，边线热区更大，冲突高亮，结果页揭示回路 |
| 离线优先 | 谜题在设备端生成与校验，无需联网 |
| 进度持久化 | AsyncStorage 保存进行中盘面；杀进程可续玩；未完成的 `playing` 可**跨 0 点 Carry**，直至通关/认怂 |
| 结果页 | 随机搞笑文案 + Reanimated 入场动效、「明天再来」提示 |
| 本局计时 | 游戏页显示 `MM:SS` 用时；前后台切换与系统时间校正（防计时回跳） |
| 规则说明 | 游戏页标题旁 `?` 弹窗查看玩法 |
| **v1.1** emoji 战报 | 结果页「拷贝战报」：emoji 网格 + 用时/连签，写入剪贴板（`expo-clipboard`） |
| **v1.1** 结果统计卡 | 今日用时、本周完成天数、历史最长连签（三列小卡） |
| **v1.1** 评分引导 | 通关后按门槛延迟唤起系统应用商店评分（`expo-store-review`，可关闭、不阻塞流程） |
| **v1.1** 防御性保障 | 每日选题可解性校验 + 内置 fallback；快照损坏修复；`completed` 与残缺棋盘矛盾时剥离 `playState` |
| **v1.2** 系统语言 | 跟随设备 `zh` / `en`（英文品牌 **Brainfool**）；双语隐私政策；**无**正式版应用内语言设置 |
| **v2.0** 数回 | 7×7 Slitherlink 加入每日随机；边线三态画环、冲突高亮、结果页揭示回路（无剧透战报） |
| **v2.0** 连签护盾 | 每周自动发放 1 张护盾（最多堆叠 2）；漏玩 1 天时打开 App 自动消耗护盾续连签 |
| **v2.0** 昨日错过召回 | 漏玩且未触发护盾时，游戏页标题下显示召回副文案（与护盾生效文案互斥） |
| **v2.1** 周节奏难度 | 周一→周日同题型内渐难（无 UI 难度标签）；`APP_SALT` / 题型选择不变 |
| **v2.1** 本月月历 | 结果页「查看本月」→ Bottom Sheet 四态（通关/认怂/错过/护盾）+ 连签/本月通关摘要 |
| **v2.1** 每日提醒 | 首次通关 soft ask + 20:00 游戏页 banner + ReminderSheet；本地 1 条 routine 推送 |
| **v2.1** 月度图鉴 | 月历底「生成本月图鉴」→ 竖版 PNG 系统分享 |
| **v2.2** 温和成长 | 结果页近况行 + 月历成长摘要；永不负反馈 |
| **v2.3** 同类更顺 | 同玩法明显更快时结果页多一句正向彩蛋（样本 + 中位数门槛）；不做速度 PK |
| **v2.4** 周日特辑 | 周日游戏页仪式感问候 + 更有约会感的结果文案；数绘图案库大幅扩充；仍一次一局 |
| **v2.5** 内容 + 掌握度 | 更清晰的周节奏难度带；数绘库至 120；分题型 Adaptive Mastery + 本机去重（`2.5.0` 已上架） |
| **v2.6** Host-Crafted Feel | 撤销、数独笔记、拖填、首遇可跳过演示、轻触感、通关/认怂时的招牌微反馈 |
| **v2.7** Carry | 未完成盘面跨自然日保留（`shouldKeepOnHydrate`）；通关或认怂后再铸新日题；Carry 感知的 CTA / 提醒 / 推送文案 |

**仍不包含：** 登录账号、**个人统计 Dashboard**（摘要已合并进月历）、填格提示、社交/排行榜/好友（见 [版本与规划](#版本与规划)）。

---

## 技术栈

- [Expo SDK 54](https://docs.expo.dev/) + [expo-router](https://docs.expo.dev/router/introduction/)（文件路由）
- React Native 0.81 · React 19 · TypeScript（严格模式）
- [NativeWind v4](https://www.nativewind.dev/)（Tailwind CSS）
- [react-native-reanimated](https://docs.swmansion.com/react-native-reanimated/)（结果页动效）
- [@react-native-async-storage/async-storage](https://react-native-async-storage.github.io/async-storage/)（本地存储）
- 谜题逻辑：纯 TypeScript（`lib/puzzles/`），含生成器、求解器与校验

支持 **iOS**、**Android**（托管工作流，未提交 `ios/` / `android/` 原生目录）。

---

## 环境要求

- **Node.js** 22 LTS（与 CI 一致；仓库根目录 `.nvmrc` 为 `22`）
- **npm** 11+（与 CI 一致；本项目以 `package-lock.json` 为准，请用 `npm ci` 安装）
- **iOS**：Xcode + 模拟器（仅 macOS），或 [Expo Go](https://expo.dev/go)
- **Android**：Android Studio 模拟器，或真机 + Expo Go

---

## 快速开始

```bash
# 克隆仓库
git clone https://github.com/moyunzero/foolish-you.git
cd foolish-you

# 安装依赖
npm install

# 启动开发服务器
npm start
```

在终端按 `i` 打开 iOS 模拟器，按 `a` 打开 Android 模拟器，或扫码用 **Expo Go** 连接。

若修改过 `babel.config.js`（如 Reanimated 插件）或原生依赖，请清缓存后启动：

```bash
npx expo start -c
```

---

## 常用命令

| 命令 | 说明 |
|------|------|
| `npm start` | 启动 Expo 开发服务器 |
| `npm run ios` | 在 iOS 模拟器/设备上运行（需预构建或 dev client） |
| `npm run android` | 在 Android 上运行 |
| `npm run web` | Web 预览（非主要目标平台） |
| `npm test` | 运行 Jest 单元 + RTL 测试（谜题、存储、Context、屏幕） |
| `npm run test:migration` | 仅跑存储迁移黄金样例（与 CI 一致） |
| `npm run typecheck` | TypeScript 严格检查（`tsc --noEmit`） |
| `npm run lint` | ESLint（`expo lint`） |

---

## 项目结构

完整目录与「新代码放哪」见 [`docs/DEVELOPMENT.md` § Code layout](./docs/DEVELOPMENT.md#code-layout)。架构与数据流见 [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md)。

```
foolish-you/
├── app/                    # expo-router 页面（无谜题算法）
├── components/
│   ├── grid/               # SudokuGrid、BinaryGrid、NonogramGrid、SudokuNumpad
│   ├── slitherlink/        # SlitherlinkBoard（边三态交互）
│   ├── game/               # 各题型 Section、Header/Footer、规则弹窗
│   ├── result/             # 徽章、统计卡、战报、数绘/数回揭示卡
│   ├── ui/ · legal/ · dev/
├── contexts/               # DailyGameContext、DevToolsUiContext
├── hooks/                  # 各题型 board hooks、useGameBoardSession、useElapsedTimer
├── lib/
│   ├── date/ · daily/ · puzzles/ · storage/ · streak/ · completion/
│   ├── share/ · stats/ · rating/ · time/ · copy/ · i18n/ · dev/ · platform/
├── locales/                # zh / en
├── constants/              # config、design、dev、legal
└── __tests__/              # lib/ · contexts/ · hooks/ · components/ · screens/
```

### 核心流程

1. **启动** → `DailyGameContext` 读取或创建「今日档案」（`dateKey` + `seed` + `gameType` + 盘面）。
2. **选题** → `lib/puzzles/dailySelectorSafe.ts`（可解性校验 + 必要时 fallback）根据日期种子在数独 / 二进制 / 数绘 / 数回间稳定随机，并生成可解盘面。
3. **游玩** → `app/game.tsx` 根据 `gameType` 渲染对应网格与底栏；进度防抖写入本地。
4. **结束 / Carry** → 完成或认怂 → `app/result.tsx` 展示文案与动效。只要状态仍是 `playing`，跨过 0 点 hydrate 仍**保留**该盘（`lib/daily/carryState.ts`）；仅在终局（或无可保留快照）后，下一自然日才铸新题。

---

## 开发调试

开发模式下（`__DEV__`）可在首页使用 **开发者面板**（重开今日、强制题型、注入连签/护盾场景、假下一天做 Carry QA、**设置占位**预览语言等），见 `constants/dev.ts` / `components/dev/DevToolsPanel.tsx`。

```ts
// constants/dev.ts
export const DEV_FORCE_GAME_TYPE: GameType | null = 'sudoku'; // null = 与线上一致随机；可选 'binary' | 'nonogram' | 'slitherlink'
```

正式 Release 构建不会包含该面板。

---

## 测试

```bash
npm test
```

当前覆盖：日期工具、RNG、每日选题与 safe 选题、数独/二进制/数绘/数回生成与校验、存储迁移/恢复、Carry hydrate 保留、掌握度/去重、完成历史、战报与统计、评分门槛、连签、通知、i18n（含 `en-smoke`）、Context 与主要屏幕 RTL（**1131** 项）。另含 `npm run test:migration` 迁移黄金样例。UI 动效与真机布局以手测为主。

---

## 构建与发布

使用 [EAS Build](https://docs.expo.dev/build/introduction/) 或本地预构建：

```bash
# 需先安装 eas-cli 并登录 Expo 账号（npm install -g eas-cli && eas login）
eas build --platform ios
eas build --platform android

# 或使用项目脚本（preview profile）
npm run build:preview:ios
npm run build:preview:android
```

`app.json` 中已配置应用名 **傻了么**、Bundle ID `com.moyunzero.foolish-you`、深色界面。仓库营销版本为 **`2.7.5`**（EAS `production`；`ios.buildNumber` 自动递增）。商店更新说明 / ASO 文案见 [`docs/CONFIGURATION.md`](./docs/CONFIGURATION.md) · 粘贴清单 [`docs/aso/ASC-PASTE-2.7.5.md`](./docs/aso/ASC-PASTE-2.7.5.md)。留存 KPI 见 App Store Connect Analytics（应用内无第三方 analytics SDK）。

---

## 版本与规划

> 详见内部 `.planning/ROADMAP.md`。

### 设计宪法（红线 · 不可破）

- **离线优先**：`dateKey + seed` 决定盘面，永不远程下发
- **一次一局**：不变成「每日 3 题」——唯一性仍在；Carry 只允许未完成盘面跨过 0 点继续
- **不做**：排行榜、好友、IM、IAP、广告、提示按钮、可堆叠超过 2 的护盾
- **毒舌幽默**是品牌护城河，所有文案都要过这一关

### 北极星与节奏

| 阶段 | D1 | D7 | D30 | 评分 | 完成 → 分享率 |
|------|----|----|-----|------|----------------|
| v1.0（已上架基线） | — | — | — | 已公测 | 0%（无入口） |
| v1.1 目标（≈ 3 月） | 32% | 12% | 5% | ≥ 4.4 | ≥ 3% |
| **当前 v2.7（`2.7.5` 待发；商店可能仍显示 `2.5.0`）** | 待 ASC | 待 ASC | 待 ASC | 目标 ≥ 4.5 | 目标 ≥ 5% |
| v2.0 后 ≈ 6 月 | **35%+** | **15%+** | **7%+** | **≥ 4.5** | ≥ 5% |
| 12 月目标 | 38% | 18% | 9% | 4.6 | 7% |

> 目标是把「傻了么」从 Puzzle 子类中位推进到 Top 25%（行业 35/15/5 基准）。

### 版本路线

| 版本 | 状态 | 范围 | 关键押注（数据锚点） |
|------|------|------|------------------------|
| **v1.0** | 已发布 | 每日数独 / 二进制 / 数绘（**不含数回**）、本地进度、连签、结果动效、计时、规则弹窗 | — |
| **v1.1** | 已发布（`1.1.x`） | ① 结果页 emoji 战报拷贝（`lib/share/` + `expo-clipboard`）；② 评分引导（通关 + 完成局数等门槛，`expo-store-review`）；③ 结果页三数据小卡（今日用时 / 本周完成 / 历史最长连签，`historicalMax`）；④ 防御：`selectDailyGameSafe`、快照 `recoverSnapshot`、计时校正、迁移 + recovery 单测、Dev 恢复日志 | Wordle 90→300K DAU 来自一键 emoji 分享 |
| **v1.2** | 已发布（`1.2.0`） | 系统语言 zh/en（`expo-localization`）；英文品牌 **Brainfool**；`locales/` + `useI18n`；双语隐私；DevTools **设置占位**（不写存储，Release 无入口） | 海外可读性 + 商店合规 |
| **v2.0** | 已上架（含于 `2.1.0`） | ✅ 数回 7×7；✅ Streak Freeze；✅ 昨日错过召回 | Duolingo：streak 寿命 +48% |
| **v2.1** | **已上架**（`2.1.0`；App Store 2026-06-09） | ✅ 周节奏难度；✅ 本月月历 + 摘要；✅ 每日提醒 A+D；✅ 月度图鉴 PNG | NYT Mini/Midi 节奏 · D1→D2 |
| **v2.2** | **已上架**（`2.2.0`） | ✅ 温和成长：结果页近况行 + 月历成长摘要；永不负反馈 | 掌控感 · 非竞争留存 |
| **v2.3** | **已上架**（`2.3.0`） | ✅ 同类更顺彩蛋：同玩法明显更快时多一句正向彩蛋；节奏优先；永不负反馈 | 纵向掌控感，不做速度 PK |
| **v2.4** | **已上架**（`2.4.1`） | ✅ 周日特辑 + ✅ 数绘扩充；✅ Composition 版式；内容加深（周节奏 + 数绘 120）已随 `2.5.0` 上架 | 周日约会感（D7）+ 补内容短板 + 主持感版式 |
| **v2.5** | **已上架**（`2.5.0`） | ✅ 内容加深（周节奏 + 数绘 120）+ ✅ Adaptive Mastery（分题型掌握度档 + 本机去重）；第五玩法仍挂起 | 无徽章的个人难度适配 · 诚实披露未玩日期可能变盘 |
| **v2.6** | 随 `2.7.x` 二进制（Feel） | ✅ 撤销 / 数独笔记 / 拖填 / 首遇演示 / 触感 / 招牌微反馈；相对 `2.5.0` 无变盘 | 主持感手感，不改日题盘面 |
| **v2.7** | **待发**（`2.7.5`） | ✅ Carry：未完成 `playing` 跨 0 点保留；通关/认怂后再铸新日题；Carry 感知 CTA / 提醒 / 推送；相对 `2.6.x` 无变盘 | 降低隔夜未完成导致的放弃 |
| **v3.0** | 挂起 | QR 备份/恢复（进度 + 连签 + 月历）；可与 Android 首发同周期 | 换机无账号 |
| **v3.1** | 规划中 | **Year in 傻了么** 年终长图（复用月度图鉴管线） | Wrapped 式传播；Q4 前排期 |
| **v4.0** | 规划中 | 匿名挑战码（「来玩我那天」）；可选聚合社交证明 | 朋友间话题，无好友列表 |

完整决策依据、AB 实验设计与对照取舍见 `.planning/ROADMAP.md`（已加入 `.gitignore`，不随仓库公开）。

---

## 使用示例

### 玩家：完成今日一局

1. 启动 App → `app/index.tsx` 根据今日档案跳转到 `app/game.tsx`。
2. 游戏页顶栏 `GameScreenHeader` 显示日期、本局用时、题型标题、连签副文案（`streakLine`），以及可选的护盾/召回副行（`GameStreakSubline`，护盾生效与昨日错过互斥）。
3. 填完盘面后点底栏 **完成今日**（`GameScreenFooter`）→ 校验通过则进入结果页；**认怂**不计入连签。
4. 结果页可点 **拷贝战报**（需保留有效 `playState`；恢复后若棋盘已剥离则仅展示文案与统计）。
5. 若盘面未完成，下一自然日会**续玩同一局**（Carry）。仅在通关/认怂（或无可保留快照）后才会铸新题。

### 连签与护盾（通关入账）

- **仅通关计入连签**，认怂不调用 `applyCheckIn`（见 `contexts/DailyGameContext.tsx`）。
- 逻辑：`lib/streak/streakLogic.ts`（连续自然日 +1，断档归零）；持久化：`lib/storage/streakStorage.ts`（键 `@foolish-you/streak-v1`，schema v3，含 `historicalMax`、`freezeCount` 等）。
- **护盾（Streak Freeze）**：`lib/streak/freezeLogic.ts` — 每周 ISO 周首次打开发放 1 张（上限 2）；若距上次入账恰好漏 1 天且无真实完成记录，hydrate 时自动消耗 1 张续连签。
- **昨日错过召回**：`lib/streak/missedYesterdayBanner.ts` — 漏玩且未消耗护盾时，游戏页标题下显示召回文案（与护盾生效行互斥）。
- 文案：顶栏连签 `lib/copy/streak.ts`；护盾/召回 `lib/copy/freeze.ts`、`lib/copy/missedYesterday.ts`；结果统计卡护盾后缀见 `locales/*/copy.ts`。

### 开发者：提交前本地检查（与 CI 一致）

GitHub Actions 工作流 `.github/workflows/ci.yml` 在 `main` / `master` 的 push 与 PR 上执行：

```bash
npm run typecheck            # tsc --noEmit
npm test                     # Jest：unit（*.test.ts）+ rtl（*.test.tsx）
npm run test:migration       # 存储迁移黄金样例
npm run lint                 # expo lint
npm run lockfile:verify-eas  # npm 10 ci，EAS 构建前建议跑
```

可选拆分：

```bash
npm run test:unit   # 谜题、存储、连签等纯逻辑
npm run test:rtl    # Context 与屏幕级 RTL 测试
```

---

## 许可证

尚未指定开源许可证。若你 fork 或二次发布，请先与仓库维护者确认授权。

---

## 致谢

谜题算法与产品灵感来自经典数独与 Takuzu/Binairo 规则；由 Expo 与 React Native 生态驱动交付。

---

## 文档

| 文档 | 说明 |
|------|------|
| [AGENTS.md](./AGENTS.md) | AI/协作者：生产约束、分层规则、验证入口 |
| [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) | 架构、数据流、离线优先与持久化 |
| [docs/GETTING-STARTED.md](./docs/GETTING-STARTED.md) | 安装与首次运行 |
| [docs/DEVELOPMENT.md](./docs/DEVELOPMENT.md) | 日常开发、CI 校验、DevTools |
| [docs/TESTING.md](./docs/TESTING.md) | Jest 双项目与手测清单 |
| [docs/CONFIGURATION.md](./docs/CONFIGURATION.md) | app.json、EAS、常量与存储键 |
