from log_parser import analyze_log
from ai_analyzer import analyze_with_ai

from log_parser import analyze_log


file_path = input("분석할 로그 파일 경로를 입력하세요: ")

result = analyze_log(file_path)

if result is not None:

    error_logs, warn_logs = result

    print("\n=== AI Log Analyzer ===\n")

    print(f"ERROR : {len(error_logs)}")
    print(f"WARN  : {len(warn_logs)}")

    print("\n=== ERROR LOG ===")

    for log in error_logs:
        print(log)

    print("\n=== WARN LOG ===")

    for log in warn_logs:
        print(log)

    if error_logs or warn_logs:

        print("\n=== AI ANALYSIS ===\n")

        ai_result = analyze_with_ai(error_logs, warn_logs)

        print(ai_result)
