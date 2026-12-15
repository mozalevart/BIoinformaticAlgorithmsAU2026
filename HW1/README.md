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
- `git revert -m 1 HASH` — отменить merge-коммит относительно первого родителя
- `git revert HASH` — отменить обычный коммит
- `git log --oneline --graph --all` — показать историю и ветвление
- `git branch -d NAME` — удалить локальную ветку
- `git push origin --delete NAME` — удалить ветку на GitHub

## Branching and revert

### Состояние после первого слияния

После слияния `5696919` в ветке `HW1` сохранился раздел Git commands и появился файл `HW1/neighbors.py` из ветки `testing`. Файл `HW1/reverse_complement.py` уже был в обеих ветках.

### Состояние после отмены слияния

Командой `git revert -m 1 5696919` я отменил изменения первого слияния. Коммит `84e8257` удалил `neighbors.py` из `HW1`. В ветке `testing` файл сохранился.

### Результат повторного слияния

1. Я ожидал, что в `HW1` появятся оба файла: `frequent_kmers.py` и `neighbors.py`.
2. После слияния `8b4f3f6` появился `frequent_kmers.py`. Файл `neighbors.py` по-прежнему отсутствовал.
3. Первый merge остался в истории `HW1`, поэтому Git уже считал коммит с `neighbors.py` слитым. Повторное слияние добавило только изменения, сделанные в `testing` после первого слияния.
4. Я выполнил `git revert 84e8257`. Коммит `b15e883` отменил предыдущий revert и восстановил `neighbors.py`.

### Коммиты слияния, отмены и восстановления

| Коммит | Что произошло |
| --- | --- |
| `4c6cb05` | В ветке `HW1` добавлен раздел `Git commands` в README. |
| `29d658d` | В ветке `testing` добавлен файл `HW1/neighbors.py`. |
| `5696919` | Первое слияние `testing` в `HW1`. В `HW1` появился `neighbors.py`. |
| `84e8257` | Команда `git revert -m 1 5696919` отменила изменения первого слияния. `neighbors.py` исчез из `HW1` и остался в `testing`. |
| `bc7f8ab` | В ветке `testing` добавлен файл `HW1/frequent_kmers.py`. |
| `8b4f3f6` | Повторное слияние `testing` в `HW1` добавило `frequent_kmers.py`. Файл `neighbors.py` всё ещё отсутствовал, поскольку коммит с его добавлением уже входил в историю `HW1`. |
| `b15e883` | Команда `git revert 84e8257` отменила предыдущий revert и восстановила `neighbors.py` в `HW1`. |