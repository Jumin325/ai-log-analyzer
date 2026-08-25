def analyze_log(file_path):

    error_logs = []
    warn_logs = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            if "ERROR" in line:
                error_logs.append(line.strip())

            elif "WARN" in line:
                warn_logs.append(line.strip())

    print("=== AI Log Analyzer ===")
    print()

    print(f"ERROR : {len(error_logs)}")
    print(f"WARN  : {len(warn_logs)}")

    print()
    print("=== ERROR LOG ===")

    for log in error_logs:
        print(log)

    print()
    print("=== WARN LOG ===")

    for log in warn_logs:
        print(log)


analyze_log("sample.log")
