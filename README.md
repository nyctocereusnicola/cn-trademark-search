# cn-trademark-search

An agent skill for **China trademark screening** — check whether a brand name is registrable, map class / similar-group risk, scan live-for-sale marks, and pick usable names **by category**.

Built for brand strategists and naming work. Bilingual docs (EN / 中文). Works with any agent that loads `SKILL.md` (WorkBuddy, Claude Code, etc.).

---

## What it does (5 modes)

| Mode | Ask | Deliverable |
|---|---|---|
| **A · Pre-filing screen** | "Can I register this name?" | Hit list + class risk matrix + verdict tier + next steps |
| **B · Watch / squatting check** | "Is anyone using a similar mark?" | Same/similar hits + applicant profile + status & expiry |
| **C · Acquisition / transfer** | "What does it cost to buy one?" | Live-for-sale table + class fit + due-diligence questions |
| **D · Batch naming screen** | "Rank these 8 names" | Per-name quick screen + keep/kill ranking with reasons |
| **E · Pick names by category** | "Give me usable names for this category" | Two lists: buy-now (live R marks) + self-created candidates, with a 6-factor score |

The verdict is always one of six tiers (no fake success percentages): 🟢 file directly · 🟡 file after adjustment · 🟠 high risk · 🔴 do not file · 🔵 buy/transfer · ⚪ manual review.

Every data point carries a source anchor and a reliability tag: `[确认]` confirmed on page · `[推断]` inferred (reasoning shown) · `[不确定]` unverified.

---

## Verified channels (as of 2026-12-24)

| Channel | Domain | Status |
|---|---|---|
| CNIPA 中国商标网 (authoritative) | `sbj.cnipa.gov.cn` → `wcjs.sbj.cnipa.gov.cn` | Homepage reachable; query system **needs real-name login + captcha** (403 to scripts) → human / browser only |
| TMKOO 标库网 | `tmkoo.com/detail/<hash>` | Detail pages server-rendered ✅ (search page is JS/empty shell) |
| Qichacha 企查查 | `qcc.com/brandDetail/...` | Body is JS-rendered; use search snippets 🟡 |
| ChaShangBiao 查商标 | `chatm.com/detail/...` | Fields complete, rate-limited (429) 🟡 |
| Zhubajie Digital Market 猪八戒数字市场 | `dm.zbj.com/trademark/search-<kw>?page=N` | Server-rendered, **49 items / page**, script-ready ✅ (`trade` / `pick`) |
| Maihui / Yunhulu / DiYiShangBiao / BiaoTianXia / MaiZhi / QuanDaShi / CIPRUN / ZhiXie (32.cn) | — | SPA or anti-bot → browser / manual 🔴 |

Details, URL patterns and pitfalls: [`references/platforms.md`](references/platforms.md).

> **No fabricated data.** If a page can't be read, the skill says so and outputs a verification checklist (reg. numbers + what to check on the official system) instead of inventing a status.

---

## Host compatibility

| Host | Loads `SKILL.md`? | Notes |
|---|---|---|
| **WorkBuddy** | ✅ | Copy to `~/.workbuddy/skills/`; uses WebSearch/WebFetch + local Python |
| **Claude Code / Codex / other SKILL.md agents** | ✅ | Any dir that reads `SKILL.md` + `references/` + `scripts/` |
| **Doubao PC 豆包工作 (工作模式 · 本地电脑)** | ✅ | `技能·连接器·伙伴 → 我的技能 → 上传技能`: drop the folder or a zip with `SKILL.md` at the zip root. Must be in **工作模式 · 本地电脑** (对话模式 can't run scripts); needs 联网 + Python 3 to run `tm_search.py` |
| **Coze / 扣子编程** | ✅ | Upload the folder as `.zip` / `.skill` (SKILL.md at root); runs in its cloud sandbox — internet access required for the script |
| **Doubao mobile app / web chat** | ❌ | No local script or file execution → use as a prompt guide only, or ask for the checklist output |

Format notes that matter for Doubao: folder name must equal the `name` in `SKILL.md` frontmatter (`cn-trademark-search`), and `SKILL.md` must sit at the root of the uploaded folder/zip (not nested one level down). Tool names in `SKILL.md` are host-neutral: "联网检索/网页读取" maps to whatever search/browse tool the host provides.

## Repo layout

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

## Install

Copy this folder into your agent's skills directory:

```bash
# WorkBuddy
cp -r cn-trademark-search ~/.workbuddy/skills/

# Claude Code / other SKILL.md-based agents
cp -r cn-trademark-search ~/.claude/skills/
```

## Quick start (script)

Requires Python 3.8+ (standard library only, no pip install).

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

Then use it inside an agent session: *"按品类 E：第 5 类卫生巾有什么可用商标名"* → the agent follows `SKILL.md` + `references/name-picking.md`.

---

## Boundaries (read before relying on it)

1. **Not legal advice.** Only CNIPA's examination carries legal effect. Official similarity search (sound / shape / meaning) must be run by a human in the logged-in system.
2. **Blind period (盲期) exists** — recently filed marks may not be in any database yet. "Not found" ≠ "safe".
3. **Third-party data ≠ official status.** Statuses come from third-party detail pages / search snippets unless explicitly marked as checked on the official system.
4. **No graphic similarity search.** Text marks only.
5. **Zhubajie search is fuzzy** — results include off-target marks; always verify the approved goods list on the detail page.
6. **Prices are not in listing pages** — quote only from detail pages or written replies, otherwise mark `[不确定]`.

## License

MIT for the code (`scripts/`). Docs are CC BY 4.0. See [`LICENSE`](LICENSE).

## 中文速览

**中国商标检索与类别风险评估 skill**：输入品牌名 + 品类 → 命中清单（同名/近似/在售）、类别风险矩阵、判定档位、行动建议、官方核验清单。
- 5 种模式：A 注册前初筛 · B 抢注监测 · C 收购询价 · D 批量筛选 · E 按品类选可用名
- 仅 `dm.zbj.com`（在售标的）与 `tmkoo.com` 详情页可脚本直取；中国商标网查询需实名登录（人工）
- 所有结论带来源锚点与 `[确认]/[推断]/[不确定]` 标注；不编造注册号，不承诺成功率
- 免责：初筛意见，非法律意见；以商标局审查结论为准
