# 🎄 Advent of Code

Мои решения задач [Advent of Code](https://adventofcode.com/) на **Python**.

Тут лежат все мои звёзды: условие каждого дня, рабочий код для обеих частей,
и всё это аккуратно разложено по годам и дням.

## 📁 Структура

```
advent-of-code/
└── <год>/
    └── day<NN>/
        ├── task.md      # условие задачи + ответы
        └── solution.py  # решение (части 1 и 2 в одном файле)
```

## 📊 Прогресс

| Год  | День | Название             | ⭐ | ⭐⭐ |
|-----:|-----:|----------------------|:--:|:---:|
| 2026 | 01   | Dusty Shed           | ✅ | ✅  |
| 2026 | 02   | Fulminating Farmland | ✅ | ✅  |
| 2026 | 03   | Foggy Forest         | ✅ | ✅  |
| 2026 | 04   | Perilous Pier        | ✅ | ✅  |
| 2026 | 05   | Rhythmic Factory     | ✅ | ✅  |
| 2026 | 06   | Obscured Airfield    | ✅ | ✅  |
| 2026 | 07   | Lava Flows           | ✅ | ✅  |
| 2026 | 08   | Word Pass            | ✅ | ✅  |
| 2026 | 09   | Peaceful Parlor      | ✅ | ✅  |

## ▶️ Запуск

Для любого дня:

```bash
python 2026/day01/solution.py < 2026/day01/input.txt
```

В PowerShell редирект `<` не работает, поэтому так:

```powershell
Get-Content 2026\day01\input.txt | python 2026\day01\solution.py
```

## 🔒 Про `input.txt`

Файлы `input.txt` содержат **входные данные** Advent of Code.
По правилам AoC их нельзя публиковать, поэтому они перечислены в `.gitignore`
и в репозиторий не попадают. Чтобы запустить решение, положи свой
`input.txt` рядом с `solution.py`.

---

⭐ — часть 1 решена · ⭐⭐ — обе части решены