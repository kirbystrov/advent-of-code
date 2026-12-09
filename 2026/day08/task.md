# Day 8: Word Pass

## Problem

A mountain pass is the entrance to an underground neutrino collector. The
password is generated "anticryptographically" from a **seed** (a short string)
and the parameters **password start** and **password length** (your puzzle
input).

Extension algorithm: at step `N` (starting from 1), take `N` letters starting
from the `N`-th letter of the string and append them **in reverse** to the end
of the string.

Example (seed `abcde`):

```
Step 1: abcde → abcdea
Step 2: abcdea → abcdeacb
Step 3: abcdeacb → abcdeacbedc
...
```

The password is `password length` characters starting from the
`password start`-th letter (1-based) in a sufficiently long string.

---

## Part 1

Seed, start and length are given directly. Keep extending the string until it
covers `start + length - 1`, then slice out the needed chunk.

**Answer:** jgbgqwfjgqnkfwbg

---

## Part 2

Add `100 000 000 000 000` to `password start` — a string of that length won't
fit in memory. So compute the needed characters **one by one**, recursively
tracing where each one came from: at step `k` the suffix
`reverse(s[k-1 : 2k-1])` is appended, and the length after step `k` is
`len(seed) + k(k+1)/2`. Find `k` from the position (via square root), then
the source index.

**Answer:** kfjqgbwnkffwqgbw

﻿# Day 8: Word Pass

## Условие

Горный перевал — вход в подземный коллектор нейтрино. Пароль генерируется
«антикриптографически» из **seed** (небольшая строка) и параметров
**password start** и **password length** (твой puzzle input).

Алгоритм расширения: на шаге `N` (начиная с 1) берём `N` букв, начиная
с `N`-й буквы строки, и дописываем их **в обратном порядке** в конец строки.

Пример (seed `abcde`):

```
Step 1: abcde → abcdea
Step 2: abcdea → abcdeacb
Step 3: abcdeacb → abcdeacbedc
...
```

Пароль — это `password length` символов, начиная с `password start`-й буквы
(1-based) в достаточно длинной строке.

\---

## Часть 1

Seed, start и length даны напрямую. Просто наращиваем строку, пока не
покроем `start + length - 1`, и вырезаем нужный кусок.

**Ответ:** jgbgqwfjgqnkfwbg

\---

## Часть 2

К `password start` надо прибавить `100 000 000 000 000` — строка такой длины
не поместится в память. Поэтому считаем нужные символы **по одному**, рекурсивно
восстанавливая, откуда каждый пришёл: на шаге `k` дописывается
`reverse(s[k-1 : 2k-1])`, длина после шага `k` равна `len(seed) + k(k+1)/2`.
По позиции находим `k` (через корень), затем — индекс источника.

**Ответ:** kfjqgbwnkffwqgbw
