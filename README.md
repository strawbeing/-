# 波士顿科学电生理 · AI 战略与 AD 平台

> 波士顿科学（Boston Scientific）电生理业务中国区 AI 全链路战略规划与商业化运营平台（AD Platform）从 0 到 1 完整交付物。

---

## 目录

- [项目简介](#项目简介)
- [核心功能](#核心功能)
- [技术栈](#技术栈)
- [启动步骤](#启动步骤)
- [目录结构](#目录结构)
- [截图占位](#截图占位)
- [开源声明](#开源声明)

---

## 项目简介

本项目围绕波士顿科学电生理业务（中国区），以 FARAPULSE 脉冲电场消融（PFA）技术为核心增长引擎，构建了一套完整的「AI 战略规划 → 场景优先级评估 → 产品画布设计 → 系统架构 → 本体建模 → 测试用例 → MVP 原型」九阶段交付体系。

### 业务背景

- **市场爆发**：FARAPULSE 作为中国首款 NMPA 获批的外资 PFA 产品，上市一年内全球销售额突破 10 亿美元，带动电生理业务 2024 年同比增长 138%。
- **双渠道模式**：采用「直销临床专员 + 多级区域经销商」覆盖全国三甲心内科医院，2025 年中国心脏电生理手术量预计达 57 万例。
- **核心痛点**：临床端术者稀缺、非结构化病历数据未资产化；渠道端库存预测、招投标材料、学术会议内容极度依赖人工流转。

### 战略目标

通过 AI 全方位提升三大效率，抢占国内房颤消融手术市场份额：

1. **临床手术诊疗效率** — 缩短医生培养周期，提升手术安全性与一致性
2. **渠道商业化运营效率** — 经销商库存周转、招投标自动化、学术内容智能生成
3. **临床数据资产化效率** — 非结构化影像、心电、随访数据的结构化解析与沉淀

---

## 核心功能

### 阶段一：业务诊断与战略推导

| 交付物 | 说明 |
|---|---|
| 北极星指标推导（NSM） | 以「房颤消融手术量市占率」为北极星，拆解 OSM 战略地图 |
| SWOT × TOWS 交叉策略 | 形成 SO/ST/WO/WT 四条战略主线 |
| 业务流程分析（价值流） | 端到端梳理临床路径与渠道运营流程 |

### 阶段二：AI 场景挖掘与优先级

| 交付物 | 说明 |
|---|---|
| AI 机会地图 | 覆盖临床、渠道、数据三大域的 20+ AI 场景全景 |
| 5×5 优先级矩阵 | 从业务价值 × 实现难度双维度筛选 Top 场景 |
| 经销商全生命周期服务蓝图 | 可视化渠道服务触点与 AI 注入点 |

### 阶段三：产品设计与架构

| 交付物 | 说明 |
|---|---|
| 产品画布（Canvas 10 要素） | Top 4 高优场景的完整产品定义 |
| C4 系统架构图 | 明确 AI 能力边界与确定性系统边界 |
| 本体建模（对象/关系/行动/状态） | A1/A3/A6 三大核心场景语义结构 |

### 阶段四：MVP 交付

| 交付物 | 说明 |
|---|---|
| 黄金测试用例集（532 分布） | 覆盖正向/边界/异常的全方位测试矩阵 |
| AD 平台前端原型（React 18 + TS） | 3 个核心页面：渠道驾驶舱、智能招投标、库存 AI 预测 |
| 里程碑路线图 | 分阶段产品落地计划 |

---

## 技术栈

### 前端原型（AD Platform）

| 类别 | 技术 | 版本 |
|---|---|---|
| 框架 | React | ^18.3.1 |
| 语言 | TypeScript | ^5.5.3（strict 模式） |
| 构建工具 | Vite | ^5.4.0 |
| 状态/数据层 | TanStack React Query | ^5.51.23 |
| HTTP 客户端 | Axios | ^1.7.3 |
| 模块规范 | ES Modules | — |

### 分析与可视化交付物

| 类别 | 技术 |
|---|---|
| 高可视化报告 | 零依赖原生 HTML + CSS + SVG/Canvas |
| 结构化元数据 | YAML |
| 业务分析脚本 | Python 3（辅助生成报告） |

---

## 启动步骤

### 前置依赖

- Node.js ≥ 18
- npm ≥ 9

### 1. 安装依赖

```bash
cd "波士顿科学电生理/ad-platform"
npm install
```

### 2. 本地开发

```bash
npm run dev
```

启动后访问：`http://localhost:5173`

### 3. 类型检查

```bash
npm run typecheck
```

### 4. 生产构建

```bash
npm run build
```

构建产物位于 `dist/` 目录。

### 5. 预览生产构建

```bash
npm run preview
```

### 6. 查看业务报告

直接在浏览器中打开 `波士顿科学电生理/` 目录下任意 `*.html` 文件即可查看高可视化报告（零依赖，无需构建）。

---

## 目录结构

```
波士顿科学 - 副本/
├── README.md                          # 项目说明文档
├── .gitignore                         # Git 忽略规则
├── LICENSE                            # MIT 开源协议
├── package-lock.json                  # 根级锁定文件
├── .vscode/
│   └── settings.json                  # VSCode 项目级配置
└── 波士顿科学电生理/
    ├── phase1_business_research.md    # 阶段一：业务调研报告
    ├── phase2_swot_analysis.md        # 阶段二：SWOT 分析报告
    │
    ├── _run_osm.py                    # OSM 战略地图生成脚本
    ├── _run_milestone.py              # 里程碑路线图生成脚本
    │
    ├── v2-波士顿科学电生理-业务流程分析报告.html        # 业务流程可视化
    ├── v2-波士顿科学电生理-业务流程分析报告.yaml
    ├── v2-波士顿科学电生理-北极星指标及战略推导.html    # NSM + 战略推导
    ├── v2-波士顿科学电生理-北极星指标及战略推导.yaml
    ├── v2-波士顿科学电生理-渠道AI场景评估矩阵.html      # 5×5 优先级矩阵
    ├── v2-波士顿科学电生理-渠道AI场景评估矩阵.yaml
    ├── v2-波士顿科学电生理-渠道AI机会地图.html           # AI 机会全景
    ├── v2-波士顿科学电生理-经销商全生命周期服务蓝图.html  # Service Blueprint
    ├── v2-波士顿科学电生理-经销商全生命周期服务蓝图.yaml
    │
    ├── v3-波士顿科学电生理-OSM战略地图.yaml             # OSM 目标-策略-度量
    ├── v3-波士顿科学电生理-C4系统架构容器图.html         # 系统架构（AI vs 确定性边界）
    ├── v3-波士顿科学电生理-Top4高优场景产品画布.html     # Canvas 10 要素
    ├── v3-波士顿科学电生理-三大核心场景本体建模.yaml     # 本体 Ontology
    ├── v3-波士顿科学电生理-里程碑路线图.yaml             # 产品落地路线图
    ├── v3-波士顿科学电生理-黄金测试用例集+MVP自动化测试报告.html  # 测试报告
    ├── v3-波士顿科学电生理-黄金测试用例集+MVP自动化测试报告.yaml
    ├── v4-波士顿科学电生理-AD平台从0到1完整项目介绍.html  # 完整介绍 Deck
    │
    └── ad-platform/                   # AD 平台 MVP 前端原型
        ├── index.html                 # Vite 入口
        ├── package.json               # 前端依赖配置
        ├── package-lock.json
        ├── tsconfig.json              # TS 配置（strict）
        ├── tsconfig.node.json
        ├── vite.config.ts             # Vite 配置
        └── dist/                      # 构建产物（已构建）
            ├── index.html
            └── assets/
                ├── index-Bi9Jddfy.js
                └── index-HHsU8ufb.js
```

---

## 截图占位

> 以下为项目核心交付物截图占位区域，可后续替换为实际截图。

### 1. 北极星指标与战略推导

![北极星指标战略推导截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=professional%20dashboard%20showing%20north%20star%20metric%20tree%20diagram%20with%20OSM%20strategy%20map%20dark%20theme%20medical%20device%20industry&image_size=landscape_16_9)

### 2. AI 机会地图（高度可视化）

![AI机会地图截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=heatmap%20style%20AI%20opportunity%20map%20with%20multiple%20quadrants%20clinical%20operations%20channel%20data%20axes%20professional%20dark%20blue&image_size=landscape_16_9)

### 3. 5×5 场景优先级矩阵

![优先级矩阵截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=5x5%20priority%20matrix%20scatter%20plot%20business%20value%20vs%20implementation%20difficulty%20bubble%20chart%20professional%20consulting%20style&image_size=landscape_16_9)

### 4. 经销商全生命周期服务蓝图

![服务蓝图截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=service%20blueprint%20swimlane%20diagram%20customer%20journey%20frontstage%20backstage%20support%20processes%20medical%20device%20distributor&image_size=landscape_16_9)

### 5. C4 系统架构容器图

![C4架构图截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=C4%20architecture%20container%20diagram%20showing%20AI%20module%20boundary%20vs%20deterministic%20systems%20boxes%20and%20arrows%20tech%20architecture%20dark&image_size=landscape_16_9)

### 6. Top 4 高优场景产品画布

![产品画布截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=product%20canvas%2010%20elements%20layout%20problem%20solution%20value%20proposition%20customer%20segment%20professional%20grid%20layout&image_size=landscape_16_9)

### 7. AD 平台前端原型 — 渠道驾驶舱

![渠道驾驶舱截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=modern%20BI%20dashboard%20channel%20operations%20cockpit%20KPI%20cards%20line%20charts%20inventory%20metrics%20dark%20theme%20enterprise%20SaaS&image_size=landscape_16_9)

### 8. 里程碑路线图

![里程碑路线图截图](https://coresg-normal.trae.ai/api/ide/v1/text_to_image?prompt=product%20milestone%20roadmap%20timeline%20Gantt%20style%20phases%20swimlanes%20quarterly%20deliverables%20professional%20dark%20blue&image_size=landscape_16_9)

---

## 开源声明

本项目以 **MIT License** 开源，详见 [LICENSE](./LICENSE) 文件。

### 免责声明

1. 本项目所含业务数据、战略推导、产品设计均为 **演示性质的参考示例**，不代表波士顿科学（Boston Scientific Corporation）或其任何关联公司的真实策略、产品或官方立场。
2. FARAPULSE™、POLARx™、OPAL HDx™ 等商标归其各自所有者所有。
3. 使用者应自行判断内容适用性，本项目作者不对因使用本项目内容而产生的任何直接或间接损失承担责任。

### 贡献

欢迎通过 Issue / Pull Request 参与贡献。

---

<p align="center">
  <sub>Built with ❤️ for 波士顿科学电生理 AI 战略落地</sub>
</p>
