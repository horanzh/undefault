# Contributing

[中文](#参与)

**A tell that has worn out, or a new one.** Edit `skills/undefault/scripts/tells.py`, then run `python3 skills/undefault/scripts/undefault.py docs` to rebuild `references/tells.md`. A new tell needs three real pages that show it, a better choice, and a case where it is fine to keep. If it was a good idea a year ago, retire it with a date instead of deleting it.

**What counts as current.** Only `references/now.md` may name a system version or a trend. Its last section says how to refresh it. Change the date at the top when you have checked all of it.

**A page the skill made worse.** Open an issue with both HTML files, or a screenshot of each, and say what got worse. Do not post client work or anything you may not share. The best cases go into `references/judged.md`.

**Code.** Python 3.9, standard library only. Run the tests before a pull request; the second line needs Chrome:

```bash
python3 -m unittest discover -s tests -p "test_undefault.py"
```

```bash
python3 -m unittest tests.test_look tests.test_compare
```

---

# 参与

**一条过时的特征，或者一条新的。** 改 `skills/undefault/scripts/tells.py`，再运行 `python3 skills/undefault/scripts/undefault.py docs` 重新生成 `references/tells.md`。新特征要有三个真实页面作证，写明更好的做法，以及什么情况下可以留。以前是好做法、现在过时的，标上日期退役，不要直接删。

**现在流行什么。** 只有 `references/now.md` 可以写系统版本和潮流，更新办法在文件最后一节。全部核对过再改开头的日期。

**被它越改越差的页面。** 提一个 issue，附上前后两版的 HTML 或截图，说说哪里变差了。不要上传客户的页面，或者你无权公开的内容。典型的例子会收进 `references/judged.md`。

**代码。** Python 3.9，只用标准库。提交前跑一遍上面两组测试，第二组需要 Chrome。
