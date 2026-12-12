from src.analyzer import OrderAnalyzer
import logging
from config import (
    base_dir,
    data_dir,
    report_dir,
    error_log_file
)

def setup_logging(log_path) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=log_path,
        level=logging.ERROR,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
    )

def main():
    setup_logging(error_log_file)
    analyzer = OrderAnalyzer()
    results = []
    for csv_path in data_dir.glob("*.csv"):
        try:
            file = analyzer.read_data(csv_path)
            filtred_file = analyzer.filter(file)
            metrix = analyzer.metrix(filtred_file)

            row = {"file_name": csv_path.name, **metrix}
            results.append(row)
            analyzer.processed_count += 1
        except Exception as e:
            analyzer.error_count += 1
            logging.error("Ошибка при обработке %s: %s", csv_path.name, e)
            print(f"Ошибка: {e}")
    if results:
        analyzer.save(results, report_dir)

    print(
        f"Обработано файлов: {analyzer.processed_count}, "
        f"ошибок: {analyzer.error_count}"
    )

if __name__ == "__main__":
    main()
