# Install & Share · 安装与分发指南

**EN** · Three ways to give this skill to someone else, depending on what they use. Everything is in one public repo: <https://github.com/nyctocereusnicola/cn-trademark-search>

**中文** · 把这个 skill 给别人用，看对方用什么宿主，三选一。全部内容都在一个公开仓库里：<https://github.com/nyctocereusnicola/cn-trademark-search>

---

## 1. Quick share — send the link · 最省事：直接发链接

**EN** · Send the repo link. The recipient installs from it in the way that matches their host (sections 2–4). If they are not technical, send the zip instead (section 3).

**中文** · 把仓库链接发过去，对方按自己的宿主对号入座安装（见下面 2–4 节）。如果对方不熟悉电脑操作，直接发 zip（第 3 节）。

Copy-paste message · 可直接复制的转发文案：

```
This is an agent skill for China trademark screening (checking if a brand name is registrable, class risk, live-for-sale marks, picking names by category).
Repo: https://github.com/nyctocereusnicola/cn-trademark-search
How to install: see INSTALL.md in the repo (English + 中文).
It works on WorkBuddy, Claude Code, Doubao PC 工作模式, Coze. Mobile Doubao chat can't run it.

这是一个「中国商标初筛」的智能体技能：查名字能不能注册、类别风险、在售可转让标、按品类选名。
仓库：https://github.com/nyctocereusnicola/cn-trademark-search
安装方法见仓库里的 INSTALL.md（中英双语）。
支持 WorkBuddy、Claude Code、豆包电脑版工作模式、扣子；手机豆包对话版装不了。
```

---

## 2. Command line · 命令行安装（WorkBuddy / Claude Code 等）

**EN**

```bash
git clone https://github.com/nyctocereusnicola/cn-trademark-search.git
# WorkBuddy
cp -r cn-trademark-search ~/.workbuddy/skills/
# Claude Code / Codex / other SKILL.md agents
cp -r cn-trademark-search ~/.claude/skills/
```

Then start a new session and ask, e.g. "查一下「XX」在第 3 类能不能注册".

**中文**

```bash
git clone https://github.com/nyctocereusnicola/cn-trademark-search.git
# WorkBuddy
cp -r cn-trademark-search ~/.workbuddy/skills/
# Claude Code / Codex / 其他 SKILL.md 智能体
cp -r cn-trademark-search ~/.claude/skills/
```

装完新开一个会话，直接说「查一下『XX』在第 3 类能不能注册」。

---

## 3. No command line — send the zip · 不会命令行：发 zip

**EN**

1. Download the repo zip: on GitHub → Code → **Download ZIP**, or use the packaged `cn-trademark-search.zip` (SKILL.md is at the zip root — do **not** re-zip a folder inside a folder).
2. Recipient uploads it in their host:
   - **WorkBuddy**: unzip, then put the folder into `~/.workbuddy/skills/` (or drag/import via the skill panel if available).
   - **Doubao PC 豆包工作**: switch to **工作模式 · 本地电脑** → `技能·连接器·伙伴 → 我的技能 → 上传技能` → drop the folder or zip.
   - **Coze / 扣子编程**: 技能页签 → 上传技能包（`.zip` / `.skill`）→ 部署。
3. Requirements: internet (the script fetches public pages) + **Python 3.8+** for `scripts/tm_search.py` (standard library only, no `pip install`).

**中文**

1. 在 GitHub 上 → Code → **Download ZIP**，或者直接发打包好的 `cn-trademark-search.zip`（`SKILL.md` 在压缩包根目录——**不要**再套一层文件夹）。
2. 对方按宿主上传：
   - **WorkBuddy**：解压后把文件夹放进 `~/.workbuddy/skills/`（有技能面板的版本也可以导入/拖入）。
   - **豆包电脑版 / 豆包工作**：切到**工作模式 · 本地电脑** → `技能·连接器·伙伴 → 我的技能 → 上传技能` → 拖入文件夹或 zip。
   - **扣子 / Coze**：技能页签 → 上传技能包（`.zip` / `.skill`）→ 部署。
3. 前提：能联网（脚本要抓公开页面）+ 跑脚本要 **Python 3.8+**（只用标准库，不用 `pip install`）。

---

## 4. By host · 各宿主对照

| Host / 宿主 | What to give them / 给什么 | Note / 备注 |
|---|---|---|
| WorkBuddy | repo link or folder in `~/.workbuddy/skills/` | 自带联网检索 + 本地 Python，最省事 |
| Claude Code / Codex | repo link or `~/.claude/skills/` | 需要能读文件 + 跑命令 |
| Doubao PC 豆包工作 | zip / folder via 上传技能 | 必须**工作模式 · 本地电脑**；需装 Python 3 |
| Coze / 扣子编程 | zip / `.skill` 上传 | 云端沙箱，需要联网 |
| Doubao mobile app / web | ✘ 不能装 | 只能把 `SKILL.md` 当提示词参考；不能跑脚本 |
| ChatGPT / others | ✘ 非 SKILL.md 宿主 | 可让对方读 `SKILL.md` 当提示词用，但脚本要自己跑 |

---

## 5. If something breaks · 常见问题

**EN**

- **Skill not triggering** → say the mode explicitly: "用 cn-trademark-search，Mode A：查「XX」在第 3 类"。
- **No "pick" results** → the host may lack Python or outbound access; check with `python --version`, or ask the agent to use its web search + detail-page path only.
- **Data looks old** → statuses/prices are as-of the crawl date; always verify on CNIPA (中国商标网) before filing or paying.
- **Updates** → `git pull` in the repo folder (or re-upload the zip). Version: tag `v1.0.0`.

**中文**

- **技能不触发** → 明确说：「用 cn-trademark-search，Mode A：查『XX』在第 3 类」。
- **`pick` 没有结果** → 可能缺 Python 或无法访问外网；先看 `python --version`，或让智能体只走「联网搜索 + 详情页」路径。
- **数据过期** → 状态/价格是抓取日快照；递交或付款前一律回中国商标网核验。
- **升级** → 在仓库目录 `git pull`（或重传 zip）。版本：tag `v1.0.0`。

---

## 6. License & credit · 许可与署名

**EN** · Code MIT, docs CC BY 4.0. If you fork, modify or repackage, keep the `LICENSE` file and credit the repo.  ·  **中文** · 代码 MIT、文档 CC BY 4.0。二次分发/改版请保留 `LICENSE` 并注明来源仓库。
