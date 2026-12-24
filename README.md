# cn-trademark-search

**EN** · An agent skill for **China trademark screening** — check whether a brand name is registrable, map class / similar-group risk, scan live-for-sale marks, and pick usable names **by category**. Built for brand strategists and naming work. Works with any host that loads `SKILL.md` (WorkBuddy, Claude Code, Doubao PC 工作模式, Coze, etc.). Quick install/share guide: [`INSTALL.md`](INSTALL.md).

**中文** · 一个做**中国商标初筛**的智能体技能——判断品牌名能不能注册、映射类别/类似群组风险、扫在售现成标，以及**按品类反向选可用名**。为品牌策略与命名工作而做，任何能加载 `SKILL.md` 的宿主都能用（WorkBuddy、Claude Code、豆包电脑版工作模式、扣子等）。安装/分发指引见 [`INSTALL.md`](INSTALL.md)。全文中英对照，英文在前、中文在后。

---

## What it does · 能做什么

**EN**

| Mode | Ask | Deliverable |
|---|---|---|
| **A · Pre-filing screen** | "Can I register this name?" | Hit list + class risk matrix + verdict tier + next steps |
| **B · Watch / squatting check** | "Is anyone using a similar mark?" | Same/similar hits + applicant profile + status & expiry |
| **C · Acquisition / transfer** | "What does it cost to buy one?" | Live-for-sale table + class fit + due-diligence questions |
| **D · Batch naming screen** | "Rank these 8 names" | Per-name quick screen + keep/kill ranking with reasons |
| **E · Pick names by category** | "Give me usable names for this category" | Two lists: buy-now (live R marks) + self-created candidates, with a 6-factor score |

The verdict is always one of six tiers (never a made-up success rate): 🟢 file directly · 🟡 file after adjustment · 🟠 high risk · 🔴 do not file · 🔵 buy/transfer · ⚪ manual review. Every data point carries a source anchor and a reliability tag: `[确认]` confirmed on page · `[推断]` inferred (reasoning shown) · `[不确定]` unverified.

**中文**

| 模式 | 你问 | 交付什么 |
|---|---|---|
| **A · 注册前初筛** | 「这个名字能注册吗？」 | 命中清单 + 类别风险矩阵 + 判定档位 + 下一步动作 |
| **B · 抢注监测** | 「有没有人在用近似名？」 | 同名/近似清单 + 申请人画像 + 状态与到期 |
| **C · 收购/转让** | 「买个标多少钱？」 | 在售标的表 + 类别匹配度 + 尽调五问 |
| **D · 批量命名筛选** | 「这 8 个名帮我排个序」 | 逐名速筛 + 留/淘汰排序与原因 |
| **E · 按品类选可用名** | 「这个品类有什么能用的名字？」 | 两张清单：可买现货 + 自创候选，附 6 项评分 |

判定只给六档，不给编出来的成功率：🟢 可直接申请 · 🟡 调整后申请 · 🟠 高风险 · 🔴 不建议申请 · 🔵 建议收购/受让 · ⚪ 待人工复核。每条数据都带来源锚点与可信度标签：`[确认]` 页面明示 · `[推断]` 有推理链 · `[不确定]` 待核验。

---

## Verified channels · 实测渠道（as of · 截至 2026-12-24）

**EN**

| Channel | Domain | Status |
|---|---|---|
| CNIPA 中国商标网 (authoritative) | `sbj.cnipa.gov.cn` → `wcjs.sbj.cnipa.gov.cn` | Homepage reachable; query system **needs real-name login + captcha** (403 to scripts) → human / browser only |
| TMKOO 标库网 | `tmkoo.com/detail/<hash>` | Detail pages server-rendered ✅ (search page is a JS shell) |
| Qichacha 企查查 | `qcc.com/brandDetail/...` | Body is JS-rendered; read fields from search snippets 🟡 |
| ChaShangBiao 查商标 | `chatm.com/detail/...` | Most complete fields, rate-limited (429) 🟡 |
| Zhubajie Digital Market 猪八戒数字市场 | `dm.zbj.com/trademark/search-<kw>?page=N` | Server-rendered, **49 items / page**, script-ready ✅ (`trade` / `pick`) |
| Maihui / Yunhulu / DiYiShangBiao / BiaoTianXia / MaiZhi / QuanDaShi / CIPRUN / ZhiXie (32.cn) | — | SPA or anti-bot → browser / manual 🔴 |

Details, URL patterns and pitfalls: [`references/platforms.md`](references/platforms.md).
**No fabricated data.** If a page can't be read, the skill says so and outputs a verification checklist (reg. numbers + what to check on the official system) instead of inventing a status.

**中文**

| 渠道 | 域名 | 实测状态 |
|---|---|---|
| 中国商标网（官方，唯一有法律效力） | `sbj.cnipa.gov.cn` → `wcjs.sbj.cnipa.gov.cn` | 首页可访问；查询系统**需实名登录 + 验证码**（脚本 403）→ 人工/浏览器 |
| 标库网 | `tmkoo.com/detail/<hash>` | 详情页服务端渲染，可直取 ✅（搜索页是 JS 空壳） |
| 企查查 | `qcc.com/brandDetail/...` | 正文 JS 渲染；靠搜索摘要取字段 🟡 |
| 查商标 | `chatm.com/detail/...` | 字段最全，本次 429 限流 🟡 |
| 猪八戒数字市场 | `dm.zbj.com/trademark/search-<kw>?page=N` | 服务端渲染，**单页 49 条**，脚本可抓 ✅（`trade` / `pick`） |
| 麦汇 / 云葫芦 / 第一商标网 / 标天下 / 麦知 / 权大师 / 中细软 / 知协(32.cn) | — | SPA 或风控 → 浏览器/人工 🔴 |

入口、URL 模板与踩坑记录见 [`references/platforms.md`](references/platforms.md)。
**不编造数据。** 页面读不到就直说，并输出「官方核验清单」（注册号 + 要核的点），而不是瞎编一个状态。

---

## Host compatibility · 宿主兼容

**EN**

| Host | Loads `SKILL.md`? | Notes |
|---|---|---|
| **WorkBuddy** | ✅ | Copy to `~/.workbuddy/skills/`; uses its built-in web search/fetch + local Python |
| **Claude Code / Codex / other SKILL.md agents** | ✅ | Any dir that reads `SKILL.md` + `references/` + `scripts/` |
| **Doubao PC 豆包工作（工作模式 · 本地电脑）** | ✅ | `技能·连接器·伙伴 → 我的技能 → 上传技能`: drop the folder or a zip with `SKILL.md` at the zip root. Must be in **工作模式 · 本地电脑** (chat mode can't run scripts); needs internet + Python 3 for `tm_search.py` |
| **Coze / 扣子编程** | ✅ | Upload the folder as `.zip` / `.skill` (`SKILL.md` at root); runs in its cloud sandbox, needs internet access |
| **Doubao mobile app / web chat** | ❌ | No local script or file execution → prompt-guide use only, or ask for the checklist output |

Format notes that matter for Doubao: the folder name must equal the `name` in `SKILL.md` frontmatter (`cn-trademark-search`), and `SKILL.md` must sit at the root of the uploaded folder/zip (not nested one level down). Tool names in `SKILL.md` are host-neutral: "联网检索/网页读取" maps to whatever search/browse tool the host provides (WorkBuddy: WebSearch/WebFetch; Doubao: 联网搜索).

**中文**

| 宿主 | 能加载 `SKILL.md`？ | 说明 |
|---|---|---|
| **WorkBuddy** | ✅ | 复制到 `~/.workbuddy/skills/`；用内置联网检索/网页读取 + 本地 Python |
| **Claude Code / Codex 及其他 SKILL.md 宿主** | ✅ | 能读 `SKILL.md` + `references/` + `scripts/` 的目录都行 |
| **豆包电脑版 / 豆包工作（工作模式 · 本地电脑）** | ✅ | `技能·连接器·伙伴 → 我的技能 → 上传技能`：拖入文件夹，或 `SKILL.md` 位于根目录的 zip。必须在**工作模式 · 本地电脑**（对话模式不能跑脚本）；跑脚本需联网 + Python 3 |
| **扣子编程 / Coze** | ✅ | 以 `.zip` / `.skill` 上传（`SKILL.md` 在根目录）；在云端沙箱运行，需要联网 |
| **豆包手机 App / 网页对话版** | ❌ | 不能执行本地脚本/文件 → 只能当提示词用，或直接要核验清单类输出 |

豆包的两个格式硬要求：**目录名 = `SKILL.md` frontmatter 的 `name`**（`cn-trademark-search`）；**`SKILL.md` 必须在压缩包根目录**，不能多套一层文件夹。`SKILL.md` 里的工具措辞已做宿主中立处理：「联网检索/网页读取」= 宿主给什么就用什么（WorkBuddy 是 WebSearch/WebFetch，豆包是联网搜索）。

---

## Repo layout · 仓库结构

**EN**

```
SKILL.md                      # entry: routing, workflow, 4 non-negotiables
references/
  platforms.md                # 14 platforms: entry points, reachability, query templates
  risk-rules.md               # CN Trademark Law quick ref, status reading, similarity (sound/shape/meaning), tiers, counter-evidence
  class-map.md                # category → Nice class + similar groups (beauty, personal care, baby, food, services)
  report-template.md          # report skeleton with filled sample
  name-picking.md             # Mode E: live marks vs self-created names, root-word formula, scoring card
scripts/
  tm_search.py                # stdlib only: trade / pick / detail subcommands
examples/
  商标检索-生理密码-20261224.md            # Mode A+C sample run (third-party snippets, not official)
  品类选名-第5类卫生巾护垫-20261224.md      # Mode E sample run (live-for-sale picks, class 5)
```

**中文**

```
SKILL.md                      # 入口：路由、工作流、四条不可妥协
references/
  platforms.md                # 14 个平台：入口、实测可抓性、检索式模板
  risk-rules.md               # 商标法速查、状态解读、近似判定（音/形/义）、档位、反证清单
  class-map.md                # 品类 → 尼斯类别 + 类似群组（美妆/个护/母婴/食品/服务）
  report-template.md          # 报告骨架与填好的样例
  name-picking.md             # Mode E：现货 vs 自创、词根公式、评分卡
scripts/
  tm_search.py                # 仅标准库：trade / pick / detail 三个子命令
examples/
  商标检索-生理密码-20261224.md            # Mode A+C 实跑样例（第三方摘要，未经官方核验）
  品类选名-第5类卫生巾护垫-20261224.md      # Mode E 实跑样例（第 5 类在售候选）
```

---

## Install · 安装

**EN**

Copy this folder into your host's skills directory, or upload the zip on hosts that have an upload button.

```bash
# WorkBuddy
cp -r cn-trademark-search ~/.workbuddy/skills/

# Claude Code / other SKILL.md-based agents
cp -r cn-trademark-search ~/.claude/skills/
```

Doubao PC 工作 / Coze: upload `cn-trademark-search.zip` in the skills panel (`SKILL.md` at the zip root, folder name matches frontmatter `name`).

**中文**

把整个文件夹拷进宿主的技能目录；有上传入口的宿主（豆包、扣子）直接上传 zip。

```bash
# WorkBuddy
cp -r cn-trademark-search ~/.workbuddy/skills/

# Claude Code / 其他 SKILL.md 智能体
cp -r cn-trademark-search ~/.claude/skills/
```

豆包电脑版/豆包工作、扣子：在技能面板上传 `cn-trademark-search.zip`（`SKILL.md` 在根目录，目录名与 frontmatter `name` 一致）。

---

## Quick start · 用法

**EN**

Script: Python 3.8+ (standard library only, no `pip install`).

```bash
# Mode C: search live-for-sale marks by keyword
python scripts/tm_search.py trade 卫生巾 --pages 2

# Mode E: filter live-for-sale marks by class, ranked by scope match
python scripts/tm_search.py pick 5 卫生巾 护垫 纸尿裤 湿巾 --pages 2

# Parse a detail page (TMKOO / Zhubajie)
python scripts/tm_search.py detail https://www.tmkoo.com/detail/<hash>
python scripts/tm_search.py detail https://dm.zbj.com/trademark/n2215069.html

# Machine-readable
python scripts/tm_search.py pick 3 面膜 精华 --json
```

Then in an agent session just ask: *"Mode E: usable trademark names for class 5 sanitary pads"* — the agent follows `SKILL.md` + `references/name-picking.md`.

**中文**

脚本只依赖 Python 3.8+ 标准库，**不需要 `pip install`**。

```bash
# Mode C：按关键词搜在售现成商标
python scripts/tm_search.py trade 卫生巾 --pages 2

# Mode E：按类别筛在售标，按适用范围命中排序
python scripts/tm_search.py pick 5 卫生巾 护垫 纸尿裤 湿巾 --pages 2

# 解析详情页（标库网 / 猪八戒）
python scripts/tm_search.py detail https://www.tmkoo.com/detail/<hash>
python scripts/tm_search.py detail https://dm.zbj.com/trademark/n2215069.html

# 机器可读输出
python scripts/tm_search.py pick 3 面膜 精华 --json
```

然后在智能体会话里直接说：「按品类 E：第 5 类卫生巾有什么能用的商标名」——它会照 `SKILL.md` + `references/name-picking.md` 执行。

---

## Boundaries · 边界（用前必读）

**EN**

1. **Not legal advice.** Only CNIPA's examination has legal effect. Official similarity search (sound / shape / meaning) must be run by a human in the logged-in system.
2. **There is a blind period (盲期)** — recently filed marks may not be in any database yet. "Not found" ≠ "safe".
3. **Third-party data ≠ official status.** Statuses come from third-party detail pages / search snippets unless explicitly marked as checked on the official system.
4. **No graphic similarity search.** Text marks only.
5. **Zhubajie search is fuzzy** — results include off-target marks; always verify the approved goods list on the detail page.
6. **Prices are not on listing pages** — quote only from detail pages or written replies, otherwise mark `[不确定]`.

**中文**

1. **不是法律意见。** 只有商标局的审查结论有法律效力；官方近似查询（音/形/义）必须由人在登录后的系统里做。
2. **存在查询盲期**——刚递交的申请可能还没进任何库。「没查到」≠「没人申请」。
3. **第三方数据 ≠ 官方状态。** 状态来自第三方详情页/搜索摘要，除非明确标注「已在官方系统核对」。
4. **不做图形近似检索。** 仅文字近似。
5. **猪八戒站内搜索是模糊匹配**——会带出不对类的标，必须看详情页的核定商品项。
6. **列表页没有价格**——只能引用详情页或书面报价，否则标 `[不确定]`。

---

## License · 许可

**EN** · MIT for the code (`scripts/`). Docs are CC BY 4.0. See [`LICENSE`](LICENSE).

**中文** · 代码（`scripts/`）MIT；文档 CC BY 4.0。见 [`LICENSE`](LICENSE)。
