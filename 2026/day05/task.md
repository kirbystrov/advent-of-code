# Day 5: Rhythmic Factory

## Problem

The train stops at a huge factory. The Elves are struggling with a "fancy
microwave" with unusual buttons. The screen starts at `0`. Buttons are given as
a string like `[3] [*11] [/7] [1->8] [oct] [bksp]` — this is your puzzle input.

Buttons work like this (A and B are numbers):

| Button   | Effect |
|----------|--------|
| `[A]`    | Appends A to the right. If the screen shows `0`, replaces it with A. |
| `[*A]`   | Multiplies the value by A. |
| `[/A]`   | Divides the value by A, rounded down. |
| `[A->B]` | Replaces all A digits in the value with B. |
| `[oct]`  | Converts the value to its octal representation (as a number). |
| `[bksp]` | Removes the rightmost digit. If only one digit — value becomes `0`. |

---

## Part 1

Count all numbers reachable in **at most 3 presses** and sum every distinct
number once.

### Example

Buttons `[9] [*9] [/2] [1->9] [oct] [bksp]` → reachable (besides 0):
1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99, 119, 121, 143, 729, 819, 891, 999.
Sum including 0 is **4268**.

> What is the sum of every number reachable in at most three button presses?

**Answer:** 17661

---

## Part 2

Now you may press buttons **any number of times**. But the screen can show
**at most four digits** (0…9999). If a press would produce a number ≥ 10000,
it **does nothing** (the value stays the same).

Traverse the entire reachable set and sum the distinct values.

> What is the sum of every number reachable in any number of button presses?

**Answer:** 42533537

# Day 5: Rhythmic Factory

## Условие

Поезд останавливается у огромного завода. Эльфы мучают «навороченную
микроволновку» с необычными кнопками. Экран изначально показывает `0`.
Кнопки задаются строкой вида `[3] [*11] [/7] [1->8] [oct] [bksp]` — это
твой puzzle input.

Кнопки работают так (A и B — числа):

| Кнопка   | Что делает                                                       |
|----------|------------------------------------------------------------------|
| `[A]`    | Дописывает A справа. Если на экране `0` — заменяет его на A.      |
| `[*A]`   | Умножает значение на A.                                          |
| `[/A]`   | Делит значение на A с округлением вниз.                          |
| `[A->B]` | Заменяет все A в записи числа на B.                              |
| `[oct]`  | Превращает значение в его восьмеричную запись (как в число).      |
| `[bksp]` | Удаляет правую цифру. Если была одна цифра — значение `0`.        |

---

## Часть 1

Считаем все числа, достижимые **не более чем за 3 нажатия**, и суммируем
каждое уникальное число по одному разу.

### Пример

Кнопки `[9] [*9] [/2] [1->9] [oct] [bksp]` → достижимы (кроме 0):
1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99, 119, 121, 143, 729, 819, 891, 999.
Сумма всех, включая 0, равна **4268**.

> What is the sum of every number reachable in at most three button presses?

**Ответ:** 17661

---

## Часть 2

Теперь можно жать кнопки **сколько угодно раз**. Но экран может показывать
**не более четырёх цифр** (0…9999). Если нажатие привело бы к числу ≥ 10000,
оно **не срабатывает** (значение не меняется).

Нужно обойти всё достижимое множество и сложить уникальные значения.

> What is the sum of every number reachable in any number of button presses?

**Ответ:** 42533537
