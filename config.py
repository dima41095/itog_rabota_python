from pathlib import Path
base_dir = Path(__file__).resolve().parent
data_dir = base_dir / "data"
report_file = base_dir / "reports" / "summary_report.csv"
error_log_file = base_dir / "logs" / "errors.log"

filter_column = "status"
filter_value = "Delivered"
amount_column = "total_amount"