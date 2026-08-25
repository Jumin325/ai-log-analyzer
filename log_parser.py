def analyze_log(file_path):
    error_logs = []
    warn_logs = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:

                if "ERROR" in line:
                    error_logs.append(line.strip())

                elif "WARN" in line:
                    warn_logs.append(line.strip())

    except FileNotFoundError:
        print(f"\n파일을 찾을 수 없습니다: {file_path}")
        return None

    except PermissionError:
        print(f"\n파일을 읽을 수 없습니다: {file_path}")
        print("폴더가 아닌 실제 로그 파일 경로를 입력해주세요.")
        return None

    return error_logs, warn_logs
