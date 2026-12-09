# Homework 1
ФИО: Мозалев Артём Сергеевич
Группа: 402
## Выполненные задачи
- Reverse Complement
- Neighbors
- Frequent Words with Mismatches and Reverse Complements
## Git commands
- `git status` — посмотреть состояние файлов
- `git diff` — посмотреть изменения
- `git add FILE` — подготовить файл к коммиту
- `git commit -m "MESSAGE"` — создать коммит
- `git push` — отправить коммиты на GitHub
- `git log --oneline` — посмотреть историю
- `git branch NAME` — создать ветку
- `git switch NAME` — перейти в другую ветку
- `git switch -c NAME` — создать ветку и перейти в неё
- `git merge BRANCH` — выполнить слияние
- `git revert -m 1 HASH` — отменить merge-коммит
- `git revert HASH` — отменить обычный коммит
- `git log --oneline --graph --all` — показать историю и ветвление
- `git branch -d NAME` — удалить локальную ветку
- `git push origin --delete NAME` — удалить удалённую ветку
## Branching and revert

### Состояние после первого слияния

После первого слияния в ветке HW1 объединились изменения из двух веток:

- из HW1 — раздел Git commands в файле README.md;
- из testing — файл neighbors.py с функциями hamming_distance и neighbors.

Файл reverse_complement.py уже находился в обеих ветках и сохранился после слияния.

### Состояние после отмены слияния

Командой `git revert -m 1 HASH` были отменены изменения, внесённые первым слиянием: файл neighbors.py исчез из ветки HW1.

При этом раздел Git commands в README.md и файл reverse_complement.py сохранились. В ветке testing файл neighbors.py остался без изменений.

### Результат повторного слияния

1. **Какой результат я ожидал?**

   Я ожидал, что после повторного слияния из testing в HW1 появятся оба файла: neighbors.py и frequent_kmers.py.

2. **Что произошло на самом деле?**

   В HW1 появился frequent_kmers.py, но файл neighbors.py не восстановился.

3. **Почему файл neighbors.py не восстановился?**

   Команда git revert отменила изменения первого слияния, но сохранила сам merge-коммит в истории. Поэтому Git считал, что коммит с добавлением neighbors.py уже был объединён с HW1. При повторном слиянии были перенесены только новые изменения из testing — добавление frequent_kmers.py.

4. **Какой командой я восстановил файл?**

   Я отменил коммит, который отменял первое слияние:

   ```bash
   git revert HASH
   ```

   После этого neighbors.py восстановился. Параметр `-m` не потребовался, поскольку отменялся обычный revert-коммит, а не merge-коммит.