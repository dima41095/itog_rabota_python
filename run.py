from src.analyzer import OrderAnalyzer
import logging
from config import (
    base_dir,
    data_dir,
    report_file,
    error_log_file,
    filter_column,
    filter_value,
    amount_column
)

def setup_logging(log_path):
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=log_path,
        level=logging.ERROR,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
    )

def main():
    setup_logging(error_log_file)

    analyzer = OrderAnalyzer(
        filter_column=filter_column,
        filter_value=filter_value,
        amount_column=amount_column,
    )

    try:
        results = analyzer.process_directory(data_dir)
    except Exception as e:
        logging.error("Ошибка при обработке директории %s: %s", data_dir, e)
        print(f"Ошибка: {e}")
        print(
            f"Обработано файлов: {analyzer.processed_count}, "
            f"ошибок: {analyzer.error_count}"
        )
        return

    if results:
        analyzer.save(results, report_file)

    print(
        f"Обработано файлов: {analyzer.processed_count}, "
        f"ошибок: {analyzer.error_count}"
    )

if __name__ == "__main__":
    main()
