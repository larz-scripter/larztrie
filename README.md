# larztrie

**A trie (prefix tree) — fast prefix search and autocomplete.**

A trie stores words character by character in a tree, so you can instantly check if
a word exists, whether any word starts with a prefix, and — the star feature — list
every word with a given prefix. It's the structure behind autocomplete and
spell-checkers. larztrie is a readable, classic trie. Zero dependencies.

## Install

```bash
pip install larztrie
```

## Use

```python
from larztrie import Trie

t = Trie(["cat", "car", "card", "dog"])
t.contains("car")               # True
t.contains("ca")                # False (a prefix, not a full word)
t.starts_with("ca")             # True
t.words_with_prefix("car")      # ['car', 'card']   (autocomplete!)
```

## Learn to code with Larz

Part of the **learn-to-code toolkit** in the [Larz stack](https://github.com/larz-scripter) —
see the [Learn to Code platform](https://larzos.com/learn/). Pairs with
[larztree](https://github.com/larz-scripter/larztree) and
[larzheap](https://github.com/larz-scripter/larzheap).

## Tests

```bash
python -m unittest discover -s tests -v   # 5 tests
```

## License

MIT (c) larz-scripter
