import tkinter as tk
from tkinter import ttk, messagebox
import random
import json

class RandomQuoteGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор случайных цитат")
        self.root.geometry("500x500")

        # 1. Список предопределенных цитат
        self.quotes = [
            {"text": "Век живи — век учись.", "author": "Сенека", "topic": "Мудрость"},
            {"text": "Знание — сила.", "author": "Фрэнсис Бэкон", "topic": "Знания"},
            {"text": "Единственный способ делать великие дела — любить то, что ты делаешь.", "author": "Стив Джобс", "topic": "Мотивация"},
            {"text": "Смелость — это сопротивление страху, а не его отсутствие.", "author": "Марк Твен", "topic": "Смелость"},
            {"text": "Будущее зависит от того, что ты делаешь сегодня.", "author": "Махатма Ганди", "topic": "Будущее"}
        ]

        # История сгенерированных цитат
        self.history = []

        # --- Визуальные элементы ---

        # Текущая цитата
        ttk.Label(root, text="Цитата:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.quote_label = ttk.Label(root, text="", wraplength=350, justify="center")
        self.quote_label.grid(row=0, column=1, padx=10, pady=5, sticky="w")

        # Автор цитаты
        ttk.Label(root, text="Автор:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.author_label = ttk.Label(root, text="")
        self.author_label.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        # Кнопка генерации
        ttk.Button(root, text="Сгенерировать цитату", command=self.generate_quote).grid(row=2, column=0, columnspan=2, pady=15)

        # История (Список)
        ttk.Label(root, text="История:").grid(row=3, column=0, columnspan=2)
        self.history_listbox = tk.Listbox(root, width=60, height=10)
        self.history_listbox.grid(row=4, column=0, columnspan=2, padx=10)

        # Фильтры
        ttk.Label(root, text="Фильтр по автору:").grid(row=5, column=0, padx=(10, 0), pady=5)
        self.filter_author = ttk.Combobox(root)
        self.filter_author.grid(row=5, column=1, padx=(0, 10), pady=5)

        ttk.Label(root, text="Фильтр по теме:").grid(row=6, column=0, padx=(10, 0))
        self.filter_topic = ttk.Combobox(root)
        self.filter_topic.grid(row=6, column=1, padx=(0, 10))

        ttk.Button(root, text="Применить фильтр", command=self.apply_filter).grid(row=7, column=0, columnspan=2)

        # Кнопки JSON
        ttk.Button(root, text="Сохранить историю в JSON", command=self.save_history_json).grid(row=8, column=0)
        ttk.Button(root, text="Загрузить историю из JSON", command=self.load_history_json).grid(row=8, column=1)

         # Обновляем списки фильтров при запуске
         self.update_filters()

    def generate_quote(self):
         """Выбирает случайную цитату из основного списка и отображает её."""
         quote = random.choice(self.quotes)
         self.quote_label.config(text=f'"{quote["text"]}"')
         self.author_label.config(text=f"— {quote['author']} (Тема: {quote['topic']})")
         
         # Добавляем в историю (только если её там еще нет)
         if quote not in self.history:
             self.history.append(quote)
             self.update_history_list()

    def update_history_list(self):
         """Очищает и заново заполняет виджет списка истории."""
         self.history_listbox.delete(0, tk.END)
         for q in self.history:
             entry = f'"{q["text"]}" — {q["author"]} (Тема: {q["topic"]})'
             self.history_listbox.insert(tk.END, entry)

    def update_filters(self):
         """Собирает уникальные значения авторов и тем для выпадающих списков."""
         authors = sorted({q["author"] for q in self.quotes})
         topics = sorted({q["topic"] for q in self.quotes})
         
         self.filter_author["values"] = ["Все"] + authors
         self.filter_topic["values"] = ["Все"] + topics
         
         self.filter_author.current(0) # Устанавливаем "Все" по умолчанию
         self.filter_topic.current(0)

    def apply_filter(self):
         """Фильтрует цитаты по выбранным параметрам и выводит случайную из них."""
         author = self.filter_author.get()
         topic = self.filter_topic.get()
         
         filtered_quotes = self.quotes.copy()

         if author != "Все":
             filtered_quotes = [q for q in filtered_quotes if q["author"] == author]
         
         if topic != "Все":
             filtered_quotes = [q for q in filtered_quotes if q["topic"] == topic]
         
         if not filtered_quotes:
             messagebox.showinfo("Результат", "Нет цитат по выбранным фильтрам.")
             return

         quote = random.choice(filtered_quotes)
         self.quote_label.config(text=f'"{quote["text"]}"')
         self.author_label.config(text=f"— {quote['author']} (Тема: {quote['topic']})")
         
         if quote not in self.history:
             self.history.append(quote)
             self.update_history_list()

    def save_history_json(self):
         """Сохраняет историю сгенерированных цитат в файл JSON."""
         if not self.history:
             messagebox.showinfo("Информация", "История пуста. Нечего сохранять.")
             return

         filename = "quote_history.json"
         
         try:
             with open(filename, 'w', encoding='utf-8') as f:
                 json.dump(self.history, f, ensure_ascii=False, indent=4)
             messagebox.showinfo("Успех", f"История сохранена в файл '{filename}'")
         except Exception as e:
             messagebox.showerror("Ошибка", f"Не удалось сохранить файл: {e}")

    def load_history_json(self):
         """Загружает историю из файла JSON и отображает её."""
         filename = "quote_history.json"
         
         try:
             with open(filename, 'r', encoding='utf-8') as f:
                 loaded_history = json.load(f)
                 
                 # Проверка структуры данных (защита от битых файлов)
                 for item in loaded_history:
                     if not all(key in item for key in ['text', 'author', 'topic']):
                         raise ValueError("Неверный формат данных в файле.")
                 
                 self.history = loaded_history
                 self.update_history_list()
                 messagebox.showinfo("Успех", f"История успешно загружена из '{filename}'")
                 
         except FileNotFoundError:
             messagebox.showerror("Ошибка", f"Файл '{filename}' не найден.")
         except (json.JSONDecodeError, ValueError) as e:
             messagebox.showerror("Ошибка", f"Ошибка чтения файла: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomQuoteGenerator(root)
    root.mainloop()