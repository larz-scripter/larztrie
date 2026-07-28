# -*- coding: utf-8 -*-
"""A trie (prefix tree) - fast prefix search and autocomplete.

A trie stores words character by character in a tree, so you can instantly check
if a word exists, whether any word starts with a prefix, and - the star feature -
list every word with a given prefix. It's the structure behind autocomplete and
spell-checkers. larztrie is a readable, classic trie. Pure Python, zero deps.

    from larztrie import Trie

    t = Trie(["cat", "car", "card", "dog"])
    t.contains("car")               # True
    t.contains("ca")                # False (a prefix, not a full word)
    t.starts_with("ca")             # True
    t.words_with_prefix("car")      # ['car', 'card']   (autocomplete!)
    len(t)                          # 4
"""

__all__ = ["Trie"]


class _Node(object):
    __slots__ = ("children", "is_word")

    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie(object):
    """A prefix tree of words, for membership and prefix queries."""

    def __init__(self, words=None):
        self.root = _Node()
        self._count = 0
        if words:
            for w in words:
                self.insert(w)

    def insert(self, word):
        """Add a word (no-op if already present)."""
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = _Node()
            node = node.children[ch]
        if not node.is_word:
            node.is_word = True
            self._count += 1

    def _find(self, prefix):
        """Return the node at the end of ``prefix``, or None."""
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def contains(self, word):
        """True if ``word`` was inserted as a complete word."""
        node = self._find(word)
        return node is not None and node.is_word

    def starts_with(self, prefix):
        """True if any inserted word starts with ``prefix``."""
        return self._find(prefix) is not None

    def words_with_prefix(self, prefix):
        """All inserted words starting with ``prefix`` (sorted) - autocomplete."""
        node = self._find(prefix)
        if node is None:
            return []
        out = []
        self._collect(node, prefix, out)
        return sorted(out)

    def all_words(self):
        """Every word in the trie (sorted)."""
        out = []
        self._collect(self.root, "", out)
        return sorted(out)

    def _collect(self, node, prefix, out):
        if node.is_word:
            out.append(prefix)
        for ch, child in node.children.items():
            self._collect(child, prefix + ch, out)

    def remove(self, word):
        """Remove a word if present; returns True if something was removed."""
        node = self._find(word)
        if node is None or not node.is_word:
            return False
        node.is_word = False
        self._count -= 1
        return True

    def __len__(self):
        return self._count

    def __contains__(self, word):
        return self.contains(word)
