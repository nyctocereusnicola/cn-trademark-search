#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tm_search.py — 中国商标初筛辅助脚本（仅标准库，无第三方依赖）

只做两件事，都是"能直取的服务端渲染页面"：
  1) trade  : 抓取猪八戒数字市场「现成商标」搜索页（SSR），列出在售标的（名称/类别/适用范围/链接）
  2) detail : 解析标库网(tmkoo)或猪八戒(dm.zbj)的商标详情页，输出结构化字段

不能做的（别幻想它能做）：
  - 登录中国商标网、过验证码、近似算法打分
  - 抓取需要 JS 渲染/登录/风控的平台（麦汇、云葫芦商城、第一商标网、权大师、企查查正文等）

用法:
  python tm_search.py trade 生理密码 --pages 2
  python tm_search.py trade 生理密码 护垫 护理液 --pages 1     # 多个关键词批量
  python tm_search.py detail https://www.tmkoo.com/detail/0981f2c3ed88a83c967541ee3bb13223
  python tm_search.py detail https://dm.zbj.com/trademark/n7113162.html
  加 --json 输出机器可读 JSON
"""

import argparse
import gzip
import html as H
import json
import re
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")

MONTHS = {"Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04", "May": "05", "Jun": "06",
          "Jul": "07", "Aug": "08", "Sep": "09", "Oct": "10", "Nov": "11", "Dec": "12"}

CST_DATE = re.compile(r"[A-Z][a-z]{2} ([A-Z][a-z]{2}) (\d{2}) \d{2}:\d{2}:\d{2} CST (\d{4})")


def cst_to_iso(text):
    """'Fri Feb 07 00:00:00 CST 2025' -> '2025-02-07'"""
    m = CST_DATE.search(text or "")
    if not m:
        return ""
    mon, day, year = m.groups()
    return f"{year}-{MONTHS.get(mon, '01')}-{day}"


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Accept-Encoding": "gzip",
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            try:
                raw = gzip.decompress(raw)
            except OSError:
                pass
        ctype = (r.headers.get("Content-Type") or "").lower()
        enc = "utf-8"
        m = re.search(r"charset=([\w-]+)", ctype)
        if m:
            enc = m.group(1)
        elif raw[:2] in (b"\xff\xfe",):
            enc = "utf-16"
        text = raw.decode(enc, errors="ignore")
        # 标库网页面声明 charset 与实际不符时兜底
        if text.count("\ufffd") > 30:
            text = raw.decode("utf-8", errors="ignore")
        return text


def strip_tags(s):
    s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<br\s*/?>|</p>|</tr>|</div>|</li>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = H.unescape(s)
    s = re.sub(r"[ \t\u00a0]+", " ", s)
    return s


# ---------------------------------------------------------------- 猪八戒数字市场：搜索（SSR）

def parse_zbj_search(page):
    items = []
    blocks = page.split('class="goods-card"')[1:]
    for b in blocks:
        b = b[:6000]
        name = re.search(r'<img[^>]+alt="([^"]+)"', b)
        link = re.search(r'href="(/trademark/n\d+\.html)"', b)
        cat = re.search(r'title="[^"]*"[^>]*>\s*([0-9]{1,2}类)\s*-\s*([^<]+?)\s*</a>', b)
        scope = re.search(r"适用范围：\s*</div>\s*<p[^>]*>([^<]+)</p>", b)
        tag = re.search(r'class="name tag-[^"]*"[^>]*>\s*([^<]+?)\s*<', b)
        if not (name and link):
            continue
        items.append({
            "name": H.unescape(name.group(1)).strip(),
            "class_no": cat.group(1) if cat else "",
            "class_name": H.unescape(cat.group(2)).strip() if cat else "",
            "scope": H.unescape(scope.group(1)).strip() if scope else "",
            "tag": H.unescape(tag.group(1)).strip() if tag else "",
            "url": "https://dm.zbj.com" + link.group(1),
            "source": "猪八戒数字市场",
        })
    # 去重（同链接）
    seen, out = set(), []
    for it in items:
        if it["url"] in seen:
            continue
        seen.add(it["url"])
        out.append(it)
    return out


def zbj_total_pages(page):
    m = re.search(r'<span>\s*1\s*</span>\s*<span>\s*/\s*</span>\s*<span>\s*(\d+)\s*</span>', page)
    return int(m.group(1)) if m else 1


def zbj_search(keyword, pages=1):
    out, total_pages = [], 1
    for p in range(1, pages + 1):
        url = "https://dm.zbj.com/trademark/search-" + urllib.parse.quote(keyword)
        if p > 1:
            url += f"?page={p}"
        try:
            page = fetch(url)
        except Exception as e:  # noqa: BLE001
            out.append({"name": "", "url": url, "error": f"{type(e).__name__}: {e}",
                        "source": "猪八戒数字市场", "keyword": keyword})
            break
        if p == 1:
            total_pages = zbj_total_pages(page)
        got = parse_zbj_search(page)
        for it in got:
            it["keyword"] = keyword
        out.extend(got)
        if p >= total_pages:
            break
    return out, total_pages


# ---------------------------------------------------------------- 详情页解析

def parse_tmkoo_detail(page):
    """标库网详情页（服务端渲染，UTF-8）。"""
    text = strip_tags(page)
    text = re.sub(r"\s*\n\s*", "\n", text)

    def grab(label, stop_labels):
        i = text.find(label)
        if i < 0:
            return ""
        seg = text[i + len(label):]
        seg = seg.replace("：", "").strip(" :\n")
        cut = len(seg)
        for s in stop_labels:
            j = seg.find(s)
            if 0 <= j < cut:
                cut = j
        return re.sub(r"\s+", " ", seg[:cut]).strip()

    reg_no = re.search(r"注册号：\s*\n?\s*(\d{6,9})", text) or re.search(r"\b(\d{8})\b", text)
    cls = re.search(r"注册号：\s*\n?\s*\d{6,9}\s*\n?\s*第\s*\n?\s*(\d{1,2})\s*\n?\s*类", text)
    if not cls:
        cls = re.search(r"第\s*(\d{1,2})\s*类", text)

    name = grab("商标名称：", ["我要买", "我要卖"])
    applicant = grab("申请人名称(中文)：", ["查看他的所有商标", "申请人地址"])
    flat = re.sub(r"\s+", "", text)
    j = flat.find("申请人地址(中文)：")
    addr = ""
    if j >= 0:
        seg = flat[j + len("申请人地址(中文)："):]
        for stop in ["商标图片", "商品/服务", "服务列表", "初审公告"]:
            k = seg.find(stop)
            if k > 0:
                seg = seg[:k]
        addr = seg[:80]

    dates = {}
    for label in ["申请日期：", "初审公告日期：", "注册公告日期："]:
        i = text.find(label)
        if i >= 0:
            dates[label.rstrip("：")] = cst_to_iso(text[i:i + 80])

    i = text.find("专用权期限：")
    term = ""
    if i >= 0:
        seg = text[i:i + 120]
        ds = [cst_to_iso(x.group(0)) for x in CST_DATE.finditer(seg)]
        if len(ds) >= 2:
            term = f"{ds[0]} 至 {ds[1]}"

    # 公告记录（用于推断状态）
    notices = []
    for m in re.finditer(r"(\d{4}-\d{2}-\d{2})\s*\n?\s*第(\d+)期\s*\n?\s*《([^》]+)》", text):
        notices.append({"date": m.group(1), "issue": m.group(2), "type": m.group(3)})

    # 商品/服务（类似群组 + 项目）
    goods = []
    for m in re.finditer(r"\n?\s*(\d{4})\s*\n?\s*——\s*\n?\s*([^\n]+)", text):
        goods.append([m.group(1), m.group(2).strip()])

    cases = re.search(r"此商标参与案件\(\s*(\d*)\s*\)", text)

    return {
        "source": "标库网 tmkoo.com",
        "name": name,
        "reg_no": reg_no.group(1) if reg_no else "",
        "class_no": cls.group(1) if cls else "",
        "applicant": applicant,
        "address": addr,
        **dates,
        "term": term,
        "notices": notices[:12],
        "goods": goods[:40],
        "cases_count": cases.group(1) if cases and cases.group(1) else ("0" if cases else ""),
    }


def parse_zbj_detail(page):
    text = strip_tags(page)
    text = re.sub(r"[ \t]+", " ", text)

    def pick(label, nxt):
        i = text.find(label)
        if i < 0:
            return ""
        seg = text[i + len(label):]
        cut = len(seg)
        for s in nxt:
            j = seg.find(s)
            if 0 <= j < cut:
                cut = j
        return re.sub(r"\s+", " ", seg[:cut]).strip(" :：\n")

    title = re.search(r"<title>([^|_]+)", page)
    name = ""
    if title:
        name = re.sub(r"(商标购买|商标转让|商标出售|商标).*$", "", title.group(1).strip())
    cls = re.search(r"第\s*(\d{1,2})\s*类\s*-\s*([^\n<\s]+)", text)
    groups = re.search(r"商标群组[：: ]+([\d\s]+)", text)
    scope = pick("适用范围：", ["友情提示", "在线咨询", "选择分类", "立即购买"])
    scope = re.split(r"\s+(?:\d{1,2}类-[^\s]+|退\s+猪八戒|猪八戒数字市场)", scope)[0].strip()
    return {
        "source": "猪八戒数字市场",
        "name": name,
        "class_no": cls.group(1) if cls else "",
        "class_name": cls.group(2).strip() if cls else "",
        "groups": re.sub(r"\s+", " ", groups.group(1)).strip() if groups else "",
        "scope": scope,
        "type": pick("商标类型：", ["商标群组", "适用范围"]),
        "country": pick("国家/地区：", ["商标类型"]),
    }


def parse_detail(url):
    page = fetch(url)
    if "tmkoo.com" in url:
        return parse_tmkoo_detail(page)
    if "zbj.com" in url:
        return parse_zbj_detail(page)
    return {"error": "未适配的详情页域名，本脚本仅支持 tmkoo.com / dm.zbj.com", "url": url}


# ---------------------------------------------------------------- 输出

def print_trade_md(records, pages_note=""):
    ok = [r for r in records if not r.get("error")]
    bad = [r for r in records if r.get("error")]
    if not ok:
        print("（未抓到结果）")
        for b in bad:
            print(f"! {b['url']} -> {b['error']}")
        return
    print("| 商标名 | 类别 | 适用范围（截断） | 标签 | 链接 |")
    print("|---|---|---|---|---|")
    for r in ok:
        scope = r["scope"]
        scope = scope[:46] + ("…" if len(scope) > 46 else "")
        print(f"| {r['name']} | {r['class_no']} "
              f"| {scope} | {r['tag'] or '-'} | {r['url']} |")
    print(f"\n共 {len(ok)} 条在售标的{pages_note}。来源：猪八戒数字市场 dm.zbj.com（抓取日以运行日为准）。"
          "价格不在列表页，需打开详情页/询价。")


# ---------------------------------------------------------------- 按类别筛在售标（Mode E）

def pick_by_class(class_no, keywords, pages=2, match_terms=None):
    terms = [t.strip() for t in (match_terms or keywords) if t.strip()]
    seen, rows = set(), []
    for kw in keywords:
        items, _ = zbj_search(kw, pages)
        for it in items:
            if it.get("error"):
                continue
            m = re.match(r"(\d{1,2})", it.get("class_no") or "")
            if not m or int(m.group(1)) != int(class_no):
                continue
            if it["url"] in seen:
                continue
            seen.add(it["url"])
            scope = it.get("scope") or ""
            hits = [t for t in terms if t in scope]
            it["match_terms"] = hits
            it["match_score"] = len(hits)
            rows.append(it)
    rows.sort(key=lambda r: (-r["match_score"], r["name"]))
    return rows


def print_pick_md(rows, class_no, terms, pages):
    if not rows:
        print(f"（第 {class_no} 类未抓到在售标的——关键词太窄或站内搜索无结果；换品类词/放宽页数）")
        return
    print("| 商标名 | 类别 | 命中目标词 | 适用范围（截断） | 链接 |")
    print("|---|---|---|---|---|")
    for r in rows:
        scope = (r.get("scope") or "")
        scope = scope[:52] + ("…" if len(scope) > 52 else "")
        print(f"| {r['name']} | {r['class_no']} | {'/'.join(r['match_terms']) or '-'} "
              f"| {scope} | {r['url']} |")
    print(f"\n第 {class_no} 类在售候选 {len(rows)} 条（关键词：{'、'.join(terms)}；每词抓前 {pages} 页；"
          "已按类别过滤 + 按适用范围命中目标词数排序）。")
    print("来源：猪八戒数字市场（SSR 搜索页）。**站内搜索为模糊匹配**；"
          "核定商品项、群组、是否有效/可转让，需点开详情页并回查官方。")


def print_detail_md(d):
    if d.get("error"):
        print("ERROR:", d["error"])
        return
    lines = ["| 字段 | 值 |", "|---|---|"]
    for k in ["name", "reg_no", "class_no", "class_name", "applicant", "address", "申请日期",
              "初审公告日期", "注册公告日期", "term", "groups", "scope", "type", "country", "cases_count"]:
        if d.get(k):
            lines.append(f"| {k} | {str(d[k])[:200]} |")
    if d.get("notices"):
        lines.append("| 公告记录 | " + "；".join(
            f"{n['date']}《{n['type']}》第{n['issue']}期" for n in d["notices"][:8]) + " |")
    if d.get("goods"):
        lines.append("| 商品/服务(前20) | " + "；".join(f"{g[0]} {g[1]}" for g in d["goods"][:20]) + " |")
    lines.append(f"| 来源 | {d.get('source', '')} |")
    print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser(description="中国商标初筛辅助脚本（猪八戒在售标的 + 标库网详情解析）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("trade", help="搜索猪八戒数字市场现成商标")
    t.add_argument("keywords", nargs="+", help="一个或多个关键词")
    t.add_argument("--pages", type=int, default=1, help="每个关键词抓前 N 页（默认1，单页 49 条（实测））")
    t.add_argument("--json", action="store_true")

    d = sub.add_parser("detail", help="解析商标详情页（tmkoo / dm.zbj）")
    d.add_argument("urls", nargs="+")
    d.add_argument("--json", action="store_true")

    pk = sub.add_parser("pick", help="按类别筛在售商标：品类关键词搜 → 只留目标类别 → 按适用范围命中排序")
    pk.add_argument("class_no", type=int, help="尼斯类别号，如 5 / 3 / 16 / 35")
    pk.add_argument("keywords", nargs="+", help="品类/产品关键词，如 卫生巾 护垫 纸尿裤")
    pk.add_argument("--pages", type=int, default=2, help="每个关键词抓前 N 页（默认 2，每页 49 条）")
    pk.add_argument("--match", default="", help="逗号分隔的匹配词，用于算匹配度；缺省用关键词本身")
    pk.add_argument("--json", action="store_true")

    a = ap.parse_args()

    if a.cmd == "trade":
        results = {}
        with ThreadPoolExecutor(max_workers=min(4, len(a.keywords))) as ex:
            futs = {kw: ex.submit(zbj_search, kw, a.pages) for kw in a.keywords}
        for kw, f in futs.items():
            try:
                results[kw] = f.result()
            except Exception as e:  # noqa: BLE001
                results[kw] = ([{"error": f"{type(e).__name__}: {e}", "url": f"kw={kw}"}], 0)
        if a.json:
            print(json.dumps({k: {"total_pages": v[1], "items": v[0]} for k, v in results.items()},
                             ensure_ascii=False, indent=1))
        else:
            for kw, (items, total) in results.items():
                print(f"### 关键词：{kw}（站内共 {total} 页）\n")
                print_trade_md(items, f"，已抓前 {min(a.pages, total)} 页")
                print()
    elif a.cmd == "pick":
        terms = [t.strip() for t in a.match.split(",") if t.strip()] or a.keywords
        rows = pick_by_class(a.class_no, a.keywords, a.pages, terms)
        if a.json:
            print(json.dumps({"class_no": a.class_no, "keywords": a.keywords,
                              "match_terms": terms, "count": len(rows), "items": rows},
                             ensure_ascii=False, indent=1))
        else:
            print(f"### 第 {a.class_no} 类在售商标筛选\n")
            print_pick_md(rows, a.class_no, terms, a.pages)

    elif a.cmd == "detail":
        outs = []
        for u in a.urls:
            try:
                outs.append(parse_detail(u))
            except Exception as e:  # noqa: BLE001
                outs.append({"error": f"{type(e).__name__}: {e}", "url": u})
        if a.json:
            print(json.dumps(outs, ensure_ascii=False, indent=1))
        else:
            for o in outs:
                print_detail_md(o)
                print()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
