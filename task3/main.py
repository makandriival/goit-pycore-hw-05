import sys


LOG_LEVELS = ("INFO", "DEBUG", "ERROR", "WARNING")


def parse_log_line(line: str) -> dict:
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        return {}

    date, time, level, message = parts
    level = level.upper()

    if level not in LOG_LEVELS:
        return {}

    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message,
    }


def load_logs(file_path: str) -> list:
    logs = []
    with open(file_path, "r", encoding="utf-8") as file:
        for raw_line in file:
            if not raw_line.strip():
                continue

            parsed = parse_log_line(raw_line)
            if parsed:
                logs.append(parsed)

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    target_level = level.upper()
    return list(filter(lambda log: log.get("level") == target_level, logs))


def count_logs_by_level(logs: list) -> dict:
    counts = {level: 0 for level in LOG_LEVELS}
    for log in logs:
        level = log.get("level")
        if level in counts:
            counts[level] += 1
    return counts


def display_log_counts(counts: dict) -> None:
    print("Log Level        | Count")
    print("-----------------|----------")
    for level in LOG_LEVELS:
        print(f"{level:<16} | {counts.get(level, 0)}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_log_file> [log_level]")
        return

    file_path = sys.argv[1]
    filter_level = sys.argv[2].upper() if len(sys.argv) > 2 else None

    if filter_level and filter_level not in LOG_LEVELS:
        print(f"Unknown log level: {filter_level}")
        print(f"Available levels: {', '.join(LOG_LEVELS)}")
        return

    try:
        logs = load_logs(file_path)
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return
    except OSError as error:
        print(f"Error reading file: {error}")
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if filter_level:
        filtered_logs = filter_logs_by_level(logs, filter_level)
        print(f"\nLog details for level '{filter_level}':")
        if not filtered_logs:
            print("No records found for this level.")
            return

        for log in filtered_logs:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()