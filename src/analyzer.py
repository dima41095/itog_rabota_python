from pathlib import Path
import pandas as pd
import logging

class OrderAnalyzer:
    def __init__(self, filter_column, filter_value, amount_column):
        self.filter_column = filter_column
        self.filter_value = filter_value
        self.amount_column = amount_column
        self.processed_count = 0
        self.error_count = 0

    def read_data(self, csv_path):
        file = pd.read_csv(csv_path)
        return file

    def filter(self, file):
        if file.empty:
            raise ValueError("Файл пуст")
        if self.filter_column not in file.columns:
            print(f"Отсутствует колонка {self.filter_column}")
            raise ValueError(f"В таблице отсутствует колонка {self.filter_column}")
        else:
            filtered_file = file[file[self.filter_column] == self.filter_value]
            return filtered_file

    def metrix(self, file):
        if self.amount_column not in file.columns:
            print(f"Отсутствует колонка {self.amount_column}")
            raise ValueError(f"В таблице отсутствует колонка {self.amount_column}")
        else:
            raw_amount = file[self.amount_column]
            amount = pd.to_numeric(file[self.amount_column], errors="coerce")

            invalid_mask = raw_amount.notna() & amount.isna()
            if invalid_mask.any():
                raise ValueError(
                    f"Обнаружены нечисловые значения в колонке {self.amount_column}"
                )

            if amount.isna().all():
                raise ValueError(
                    f"Колонка {self.amount_column} не содержит корректных числовых значений"
                )

            total_amount = round(amount.sum(), 2)
            avg = round(amount.mean(), 2)
            count = len(amount)

            print(f"Общая сумма всех заказов: {total_amount}")
            print(f"Средняя сумма заказа: {avg}")
            print(f"Количество заказов: {count}")

        return {
            "total_amount": round(float(amount.sum()), 2),
            "avg_amount": round(float(amount.mean()), 2),
            "count_of_orders": int(len(amount)),
        }

    def process_file(self, csv_path):
        path = Path(csv_path)
        file = self.read_data(path)
        filtered_file = self.filter(file)
        metrics = self.metrix(filtered_file)
        return {"file_name": path.name, **metrics}

    def process_directory(self, data_dir):
        folder = Path(data_dir)
        self.processed_count = 0
        self.error_count = 0
        results = []

        if not folder.exists() or not folder.is_dir():
            raise FileNotFoundError(f"Директория не найдена: {folder}")

        for csv_path in sorted(folder.glob("*.csv")):
            try:
                row = self.process_file(csv_path)
                results.append(row)
                self.processed_count += 1
            except Exception as e:
                self.error_count += 1
                logging.error("Ошибка при обработке файла %s: %s", csv_path.name, e)
                print(f"Ошибка при обработке файла {csv_path.name}: {e}")

        return results

    def save(self, dict, path):
        target_path = Path(path)
        target_path.parent.mkdir(parents = True, exist_ok = True)

        rows = dict if isinstance(dict, list) else [dict]
        df = pd.DataFrame(rows)
        df.to_csv(target_path, index = False)
        return target_path








