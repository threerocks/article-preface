"""核对公开索引，发现同文、异版和同文同措辞。只读本地文件，Python 3.9+。"""
import argparse
import csv
from contextlib import redirect_stdout
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys

BASE = Path(__file__).resolve().parents[1] / "references"
FIELDS = "ref quote source article role body wording".split()
LINK = re.compile(r"https://x\.com/(\w+)/status/(\d+)", re.ASCII)


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def make_row(ref, post):
    q = post["quote"]
    a = q["article"]
    body = a["content"]
    text = post["text"].strip().removesuffix(q["url"]).strip()
    if post.get("replying_to") or post.get("replying_to_status") or not text or not body["blocks"]:
        raise ValueError(f"{ref} 需要有文字的非回复引用和被引正文")
    for obj in (post, q):
        match = LINK.fullmatch(obj["url"])
        if not match or match.groups() != (obj["author"]["screen_name"], str(obj["id"])):
            raise ValueError(f"{ref} 账号或帖子 ID 与链接不符")
        if not str(obj["author"]["id"]).isdigit():
            raise ValueError(f"{ref} 缺少账号编号")
    extra = sorted((str(e["key"]), e["value"]["data"]["markdown"])
                   for e in body.get("entityMap", []) if e["value"].get("data", {}).get("markdown"))
    version = json.dumps([body["blocks"], extra], sort_keys=True, ensure_ascii=False)
    return [ref, post["url"], q["url"], str(a["id"]),
            "self" if post["author"]["id"] == q["author"]["id"] else "other",
            digest(version), digest(re.sub(r"\s+", "", text))]


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as file:
        rows = csv.reader(file, delimiter="\t")
        if next(rows, None) != FIELDS:
            raise ValueError(f"{path.name} 表头错误")
        yield from rows


def check(rows, pages=None, show=False):
    refs, posts, owners, sources = set(), set(), {}, {}
    by_article, by_text = defaultdict(list), defaultdict(list)
    for ref, quote, source, article, role, body, wording in rows:
        who = re.fullmatch(r"([A-Z]+)[0-9]{3,}", ref)
        pq, ps = LINK.fullmatch(quote), LINK.fullmatch(source)
        if not who or not pq or not ps or not article.isdecimal() or role not in ("self", "other"):
            raise ValueError(f"{ref} 核对编号、链接、文章 ID 和自引标记")
        if not all(re.fullmatch("[0-9a-f]{64}", h) for h in (body, wording)):
            raise ValueError(f"{ref} 指纹格式错误")
        if ref in refs or pq[2] in posts or pq[2] == ps[2]:
            raise ValueError(f"{ref} 编号或引用帖重复，或误把原帖当引用")
        prefix = who[1]
        if owners.setdefault(prefix, pq[1].lower()) != pq[1].lower():
            raise ValueError(f"{ref} 账号变动，请先核对数字 ID 并统一用户名")
        if sources.setdefault(ps[2], article) != article:
            raise ValueError(f"{ref} 同一被引帖指向了不同文章，请核对")
        if pages is not None:
            hits = pages.get(ref, [])
            if len(hits) != 1 or f"[{ref}]({quote})" not in hits[0] or f"]({source})" not in hits[0]:
                raise ValueError(f"{ref} 缺配对行、重复或链接不一致")
        refs.add(ref)
        posts.add(pq[2])
        by_article[article].append((prefix, ref, ps[2], body))
        by_text[article, ps[2], body, wording].append(ref)
    if not refs or (pages is not None and set(pages) != refs):
        raise ValueError("数据为空，或索引有未登记的记录")
    across = versions = 0
    for key, group in by_article.items():
        changed = len({g[2:] for g in group}) > 1
        shared = len({g[0] for g in group}) > 1
        versions += changed
        across += shared
        if changed or (show and len(group) > 1):
            print("异版待分组" if changed else "同文", key, *[g[1] for g in group])
    reused = [v for v in by_text.values() if len(v) > 1]
    if show:
        for group in reused:
            print("同文同措辞", *group)
    print(f"{len(refs)} 条引用，{len(by_article)} 篇，跨来源 {across} 篇，"
          f"异版 {versions} 篇，同文同措辞 {len(reused)} 组")
    return versions


def find_article(rows, query):
    """按被引帖或文章反查，不能把引用者的帖子 ID 当作原帖。"""
    match = re.fullmatch(
        r"https://(?:(?:www|mobile)\.)?(?:x|twitter)\.com/"
        r"(?:(?:\w+|i/web)/status|i/article)/(\d+)/?(?:[?#].*)?",
        query.strip(), re.ASCII | re.IGNORECASE)
    if match:
        key = match[1]
        article = "/i/article/" in query.lower().split("?", 1)[0].split("#", 1)[0]
    elif re.fullmatch(r"[0-9]+", query.strip()):
        key, article = query.strip(), None
    else:
        raise ValueError("请提供 X 原帖链接、文章链接或数字 ID")
    hits = [r for r in rows if (article is not False and r[3] == key)
            or (article is not True and r[2].rsplit("/", 1)[1] == key)]
    if not hits:
        print("本地样本未收录这篇的引用。不能据此断言未转发，请查原帖的引用和转发列表。")
        return
    print(f"本地命中 {len(hits)} 条。请核对在线原帖、版本及附件。")
    for ref, quote, source, aid, role, body, _ in sorted(hits):
        print(ref, "自引" if role == "self" else "他引", quote, source, aid, body[:12])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--show", action="store_true", help="列出同文编号及文字重复组")
    mode.add_argument("--find", metavar="URL_OR_ID", help="按原帖链接、Article 链接或数字 ID 查本地样本")
    mode.add_argument("--stage", type=Path, help="已筛选的公开引用帖 JSON 目录，逐帖一文件")
    parser.add_argument("--prefix", help="新增来源大写编号前缀")
    parser.add_argument("--start", type=int, default=1, help="增量批次起始编号")
    opts = parser.parse_args()
    old = [row for p in sorted((BASE / "evidence").glob("*.tsv")) for row in read_rows(p)]
    pages = defaultdict(list)
    for p in BASE.glob("*-pairs.md"):
        for line in p.read_text(encoding="utf-8").splitlines():
            for ref in re.findall(r"\[([A-Z]+[0-9]{3,})\]\(https://x\.com/", line):
                pages[ref].append(line)
    if opts.find is not None:
        with redirect_stdout(sys.stderr):
            versions = check(old, pages)
        find_article(old, opts.find)
        return 2 if versions else 0
    if opts.stage:
        if not opts.prefix or opts.start < 1 or not opts.stage.is_dir():
            parser.error("--stage 需给出目录、大写 --prefix 和正整数 --start")
        raw = [json.loads(p.read_text(encoding="utf-8")) for p in opts.stage.glob("*.json")]
        records = sorted((o.get("tweet", o) for o in raw), key=lambda o: int(o["id"]))
        if not records:
            parser.error("目录中没有 JSON")
        new = [make_row(f"{opts.prefix}{i:03d}", t) for i, t in enumerate(records, opts.start)]
        with redirect_stdout(sys.stderr):
            check(old, pages)
            changes = check(old + new, show=True)
        if changes:
            return 2
        csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerows([FIELDS] + new)
        return 0
    return 2 if check(old, pages, opts.show) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, AttributeError, OSError, csv.Error) as exc:
        sys.exit(f"校验失败，检查字段或文件 {exc}")
