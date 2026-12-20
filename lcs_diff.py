"""Longest common subsequence and a character-level diff."""
from __future__ import annotations

from typing import List, Tuple


def _table(left: str, right: str) -> List[List[int]]:
    rows = len(left)
    cols = len(right)
    table = [[0] * (cols + 1) for _ in range(rows + 1)]
    for row in range(1, rows + 1):
        for col in range(1, cols + 1):
            if left[row - 1] == right[col - 1]:
                table[row][col] = table[row - 1][col - 1] + 1
            else:
                table[row][col] = max(table[row - 1][col], table[row][col - 1])
    return table


def lcs_length(left: str, right: str) -> int:
    """Length of the longest common subsequence."""
    return _table(left, right)[-1][-1]


def lcs(left: str, right: str) -> str:
    """One longest common subsequence (ties resolved deterministically)."""
    table = _table(left, right)
    row, col = len(left), len(right)
    characters: List[str] = []
    while row > 0 and col > 0:
        if left[row - 1] == right[col - 1]:
            characters.append(left[row - 1])
            row -= 1
            col -= 1
        elif table[row - 1][col] >= table[row][col - 1]:
            row -= 1
        else:
            col -= 1
    return "".join(reversed(characters))


def diff(left: str, right: str) -> List[Tuple[str, str]]:
    """Return merged runs of ("equal" | "insert" | "delete", text)."""
    table = _table(left, right)
    row, col = len(left), len(right)
    raw: List[Tuple[str, str]] = []
    while row > 0 or col > 0:
        if row > 0 and col > 0 and left[row - 1] == right[col - 1]:
            raw.append(("equal", left[row - 1]))
            row -= 1
            col -= 1
        elif col > 0 and (row == 0 or table[row][col - 1] >= table[row - 1][col]):
            raw.append(("insert", right[col - 1]))
            col -= 1
        else:
            raw.append(("delete", left[row - 1]))
            row -= 1
    raw.reverse()
    merged: List[Tuple[str, str]] = []
    for operation, text in raw:
        if merged and merged[-1][0] == operation:
            merged[-1] = (operation, merged[-1][1] + text)
        else:
            merged.append((operation, text))
    return merged


def similarity(left: str, right: str) -> float:
    """Ratio 2*LCS/(len(left)+len(right)); 1.0 for two empty strings."""
    total = len(left) + len(right)
    if total == 0:
        return 1.0
    return 2.0 * lcs_length(left, right) / total
