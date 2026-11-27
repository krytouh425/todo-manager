# Модуль экспорта в текстовый PDF-подобный формат
# Формирует красивый отчёт для печати и отправки руководству

from datetime import datetime

RAZDELITEL = "=" * 55


class ExporterOtcheta:
    def __init__(self, tasks):
        self.tasks = tasks
        self.vremya = datetime.now()

    def _shapka(self):
        stroki = [
            RAZDELITEL,
            f"  ОТЧЁТ ПО ЗАДАЧАМ КОМАНДЫ",
            f"  Дата формирования: {self.vremya.strftime('%d.%m.%Y %H:%M')}",
            f"  Всего задач: {len(self.tasks)}",
            RAZDELITEL,
            ""
        ]
        return "\n".join(stroki)

    def _blok_prioriteta(self, prioritet, nazvanie):
        zadachi = [t for t in self.tasks if t.priority == prioritet]
        if not zadachi:
            return ""

        stroki = [f"  [ {nazvanie} ]", "-" * 45]
        for t in zadachi:
            status = "✓" if t.done else "○"
            stroki.append(f"  [{status}] #{t.id} {t.title}")
            stroki.append(f"       Создано: {t.created_at}")
        stroki.append("")
        return "\n".join(stroki)

    def _podval(self):
        vypolneno = len([t for t in self.tasks if t.done])
        v_rabote = len(self.tasks) - vypolneno
        protsent = round(vypolneno / len(self.tasks) * 100) if self.tasks else 0

        stroki = [
            RAZDELITEL,
            f"  ИТОГО:",
            f"  Выполнено: {vypolneno} ({protsent}%)",
            f"  В работе:  {v_rabote}",
            RAZDELITEL
        ]
        return "\n".join(stroki)

    def sohranit(self, filepath=None):
        if not filepath:
            vremya_str = self.vremya.strftime("%Y%m%d_%H%M")
            filepath = f"otchet_{vremya_str}.txt"

        soderzhimoe = "\n".join([
            self._shapka(),
            self._blok_prioriteta("high", "ВЫСОКИЙ ПРИОРИТЕТ"),
            self._blok_prioriteta("normal", "ОБЫЧНЫЙ ПРИОРИТЕТ"),
            self._blok_prioriteta("low", "НИЗКИЙ ПРИОРИТЕТ"),
            self._podval()
        ])

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(soderzhimoe)

        print(f"✓ Отчёт сохранён: {filepath}")
        return filepath