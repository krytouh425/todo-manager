# Модуль форматирования — красивый вывод задач в терминале
# Используется для отображения списков и отчётов

from datetime import datetime

IKONY_PRIORITETA = {"high": "🔴", "normal": "🔵", "low": "🟢"}
IKONY_STATUSA = {True: "✓", False: "○"}


class FormatterZadach:
    def __init__(self, tasks):
        self.tasks = tasks

    def odna_zadacha(self, task):
        # форматируем одну задачу для вывода
        status = IKONY_STATUSA[task.done]
        prioritet = IKONY_PRIORITETA.get(task.priority, "○")
        return f"  [{status}] {prioritet} #{task.id} {task.title}"

    def spisok(self, tasks=None):
        zadachi = tasks or self.tasks
        if not zadachi:
            print("  Задач нет")
            return

        for t in zadachi:
            print(self.odna_zadacha(t))

    def s_detalyami(self, task):
        # подробный вывод одной задачи
        status = IKONY_STATUSA[task.done]
        prioritet = IKONY_PRIORITETA.get(task.priority, "○")

        print(f"\n  {'=' * 40}")
        print(f"  [{status}] {prioritet} #{task.id} {task.title}")
        print(f"  {'=' * 40}")
        print(f"  Приоритет: {task.priority}")
        print(f"  Создано:   {task.created_at}")
        if task.done:
            print(f"  Статус:    Выполнено")
        else:
            # считаем сколько дней задача в работе
            try:
                data = datetime.strptime(task.created_at, "%Y-%m-%d %H:%M")
                dney = (datetime.now() - data).days
                print(f"  В работе:  {dney} дней")
            except ValueError:
                pass
        print(f"  {'=' * 40}\n")

    def zagolovok(self, tekst):
        print(f"\n{'=' * 45}")
        print(f"  {tekst}")
        print(f"{'=' * 45}")