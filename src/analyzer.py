from pathlib import Path
import pandas as pd

class OrderAnalyzer:
    def __init__(self) -> None:
        self.processed_count = 0
        self.error_count = 0

    def read_data(self, csv_path):
        file = pd.read_csv(csv_path)
        return file

    def filter(self, file):
        if file.empty:
            raise ValueError("Файл пуст")
        if "status" not in file.columns:
            print("Отсутствует колонка status")
            raise ValueError("В таблице отсутствует колонка 'status'")
        else:
            filtered_file = file[file["status"] == "Delivered"]
            return filtered_file

    def metrix(self, file):
        if "total_amount" not in file.columns:
            print("Отсутствует колонка total_amount")
            raise ValueError("В таблице отсутствует колонка 'total_amount'")
        else:
            amount = pd.to_numeric(file["total_amount"], errors="coerce")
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

    def save(self, dict, path):
        target_path = Path(path)
        target_path.parent.mkdir(parents = True, exist_ok = True)

        rows = dict if isinstance(dict, list) else [dict]
        df = pd.DataFrame(rows)
        df.to_csv(target_path, index = False)
        return target_path








