# 推荐序言 Skill

读完长文，替读者挑一个值得点开的理由，写一条可以直接转发的中文荐语。支持 X Article、译文首发、配图重推和本地 Markdown。

[下载最新安装包](https://github.com/threerocks/article-preface/releases/latest/download/article-preface.zip) · [使用规则](SKILL.md) · [同一篇文章，两个人怎么选](references/matched.md) · [数据说明](references/method.md)

## 先看一条成品

[alexei 这篇文章](https://x.com/alexeixbt/status/2086051211271196886)写的是神经可塑性。要把它转给经常拖延的人，文中最值得挑出来的地方是，人可能把躲开难题这个动作也练得越来越熟。

> 你有没有发现，碰到一道难题，手已经把手机解锁了，脑子还没决定要看什么？
>
> 按这篇文章的说法，你每天反复练的，也可能是怎么躲开那道题。
>
> 下次手又伸过去，先停一下。刚才是哪一步让你不想往下做了？

这是独立写的示例。[Chris 本人的转发](https://x.com/ChrisHKAI/status/2131237542288912845)把同一篇文章变成一份三十天练习的请求。原文第 57 块提醒读者，习惯形成多久，改变起来需要的时间也不同。所以示例只留下一次能观察到的动作。

## 安装

用 Git 安装到 Codex 的个人技能目录。

```bash
git clone https://github.com/threerocks/article-preface.git "$HOME/.codex/skills/article-preface"
```

也可以下载上方 ZIP，解压后把整个 `article-preface` 目录放进 `~/.codex/skills/`，确认目录内直接可见 `SKILL.md`。重新打开 Codex，使用 `$article-preface`。如果已装旧版 `chris-article-preface`，可将旧目录移到技能目录以外留存，避免两个入口同时触发。v2 沿用原仓库和历史，Skill 显示名与调用名已更新。

## 怎么用

给出原文链接、本地文件或全文。只说“推荐一下”，会优先判断刷到文章的人为什么值得点开，一句话够用就收。希望读者能照着做，可以说明他手上有什么、正卡在哪儿。默认只输出一条，不代发。

```text
用 $article-preface 推荐这篇文章，发给看得懂英文却说不出口的人。
他们已经每天练十几分钟了。只给适合在 X 引用的成品。
https://x.com/Re7_AI/status/2129102757449879856
```

- 想沿用 Yooee 的思路，可以说“我想转给做企业服务的朋友，这篇里哪件事值得他们留意？”
- 想沿用 Chris 的思路，可以说“写给试过几次还卡住的人，帮他看清上回可能错在哪儿”。
- 同文再推时，把旧配文、这次的图和文章一起给出。写译文首发时，说明原作者和译者。需要看依据时补一句“附原文位置和你新增的判断”。

## 两个人读了同一篇，差别在哪儿

[一篇 Agent 指南](https://x.com/gregisenberg/status/2128546860163879229)有七个主题，文章末尾又附了一段八步的启动请求。

[Yooee](https://x.com/Yooeec3/status/2129041233855037895) 把最后那段带到中文读者面前，保留每步等人答复的条件。读者现在就能开始。[Chris](https://x.com/ChrisHKAI/status/2131577278442147968) 让读者先拿出自己每天重复最多的三件事，再决定记忆、技能、定时运行怎么配。读者先要弄清自己的哪些工作值得交出去。

再看同一篇理财文章，[Yooee](https://x.com/Yooeec3/status/2130558065540018464) 和 [Chris](https://x.com/ChrisHKAI/status/2130633563670290828) 先后用了同一道题。第二天 [Chris 又换了写法](https://x.com/ChrisHKAI/status/2130806699212579159)，读者这次可以用自己的月开销，算出能拒绝不想接的活多久。**Skill 会先判断这一次读者缺什么，再选写法。** 固定的惊叹、叠词、估价和通用提示词都不能单独承担推荐理由。

## 研究资料

| 想看什么 | 从哪里读起 |
| --- | --- |
| Yooee 如何换受众、挑出用途、在最后一句改变判断 | [从纳德拉的长文到一句商机判断](references/yooee.md) · [113 条逐帖对照](references/yooee-pairs.md) |
| Chris 怎么把一个抱怨转成判断条件，什么时候该写提问 | [同文重推与配图分工](references/chris.md) · [174 条逐帖对照](references/chris-pairs.md) |
| 同样的原文，哪些区别可以解释，哪些只是猜测 | [17 篇共同原文与 61 条引用](references/matched.md) |
| 从初稿改到成品，怎样判断有没有越过事实 | [删改示例与新题测试](references/editing.md) |
| 译文第一次发布时写什么 | [早期拆解](references/reading-to-copy.md) · [早期 23 条引用和 12 条首发](references/pairs.md) |

观察期截至 2026 年 12 月 13 日 01:59（UTC+8）。[@Yooeec3](https://x.com/Yooeec3) 两个月，[@ChrisHKAI](https://x.com/ChrisHKAI) 两周。按引用帖 ID 去重有 287 条带文字的引用，按 Article ID 去重有 145 篇。包含重复推荐和只谈互动的对照帖。旧样本不重复累加。详见[口径、时间缺口与反例](references/method.md)。

本项目依据公开作品独立整理。写作方法是从成品与原文的差异中归纳的编辑建议，不代表当事人授权、私下起草记录或流量承诺。原帖和文章归各自作者所有。
