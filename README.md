# Chris 风格的推荐序

读完一篇长文，替读者找出一件今天就能用它解决的事，写成一条可以直接引用转发的中文推荐序。

[下载 Skill](https://github.com/threerocks/chris-article-preface/releases/latest/download/chris-article-preface.zip) · [写作规则](SKILL.md) · [原文与荐语拆解](references/reading-to-copy.md) · [35 条逐帖对照](references/pairs.md)

## 看一条成品

[alexei 的长文](https://x.com/alexeixbt/status/2086051211271196886)讲神经可塑性。里面有伦敦出租车司机、弦乐手和中风康复的故事。要把文章推荐给总爱拖延的人，最值得拿出来的是另一段。大脑会把你反复做的动作练熟，连逃避也算。

下面是用这套方法写的示例。

> 如果你一碰到难做的事，就下意识去摸手机，<br>
> 这篇一定一定要读。
>
> 你每天练得最熟的，可能恰好是拖延。
>
> 把原文贴给 GPT 或 Claude，拿昨天那一次问它👇
>
> 「先问我昨天要做什么，卡在哪儿，后来去干了什么。按文中打断旧习惯的办法，帮我写一句『下次一……，我就先……』。」
>
> 明天手又伸向手机的时候，就试这一句。

[对照 Chris 本人的转发](https://x.com/ChrisHKAI/status/2131237542288912845)。同一篇文章，他从意志力和拖延切入，给读者设计了一个 30 天练习请求。原文列了六项建议，没承诺 30 天改变大脑。这个区别决定了哪些话可以写成作者观点，哪些只能写成读者自己的请求。

## 安装到 Codex

把下面这句话发给 Codex 即可。

```text
请从 https://github.com/threerocks/chris-article-preface 安装仓库根目录的 Skill，名称为 chris-article-preface。
```

也可以在 macOS 或 Linux 终端执行以下命令。

```sh
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/threerocks/chris-article-preface.git "${CODEX_HOME:-$HOME/.codex}/skills/chris-article-preface"
```

使用压缩包时，解压后把整个 `chris-article-preface` 文件夹放入 Codex 的 `skills` 目录。确认文件夹内直接可见 `SKILL.md`。重启 Codex 后，用 `$chris-article-preface` 调用。

## 用法

直接给文章链接、本地 Markdown 文件或粘贴全文。链接受限时，提供正文才能核对细节。

```text
用 $chris-article-preface 给这篇文章写一条 Chris 风格的推荐序。
我要在 X 上引用转发，只给成品。
https://x.com/alexeixbt/status/2086051211271196886
```

文章已经发过一次，可以把上次的配文和这次的配图一起给它。

```text
用 $chris-article-preface 读完这篇译文。上次讲的是作者每天只工作两小时，
这次配了四张图，想推荐给下班后没时间做自己项目的人。
从另一段切入，写三句话，别重复首图。
```

| 你手上的材料 | Skill 会做的取舍 |
| --- | --- |
| 有方法，很难用到自己身上的长文 | 从读者最近一次真实经历切入，写出一条能直接复制的追问 |
| 已有操作步骤、模板或下载包的教程 | 找到最省时间的例子或章节，告诉读者该从哪里看 |
| 自己的译文准备首发 | 说清谁值得花时间读，选一个读完能改变判断的细节 |
| 同一篇文章带图再次分享 | 看首图已经讲了什么，从原文另找一个读者关心的问题 |

默认输出一条简体中文推荐序。不会代发帖子，也不会替你声称亲测、重读或取得了某种结果。需要检验依据时，加一句“附上原文出处、舍弃的材料和推荐人新增的内容”。

## 这套写法从哪里来

研究了 [@ChrisHKAI](https://x.com/ChrisHKAI) 在 2026 年 11 月 28 日至 12 月 12 日这两周中可核实的 35 条荐语，对应 29 篇不同的 X Article。其中 16 条引用他人的文章，7 条引用自己的文章，另有 12 条首发导语作对照。样本来自公开页面，不代表完整时间线。

最值得对照的是同一篇文章的两次推荐。Chris 在 [11 月 29 日](https://x.com/ChrisHKAI/status/2126837545317150819)讲自己为什么反复读，到 [12 月 8 日](https://x.com/ChrisHKAI/status/2130097554394435629)又给读者写了一个把文章用到工作上的提问。推荐理由随着读者要做的事变了。

- [写作规则](SKILL.md)说明如何从原文挑出一个角度，决定写到哪里停。
- [原文与荐语拆解](references/reading-to-copy.md)比较了七条带提问的转发、同文五次重推和导语套错文章的反例。
- [逐帖对照](references/pairs.md)列出每条荐语、对应原文、正文位置与具体取舍。

本项目独立整理自公开作品。文中对写作过程的解释是基于文本的分析，未经 Chris 本人确认。示例为独立撰写，原帖和原文归各自作者所有。
