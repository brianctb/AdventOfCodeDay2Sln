def is_safe(report):
    diffs = [report[i+1] - report[i] for i in range(len(report)-1)]

    valid_direction = all(diff > 0 for diff in diffs) or all(diff < 0 for diff in diffs)
    valid_steps = all(1 <= abs(diff) <= 3 for diff in diffs)

    return valid_direction and valid_steps


def find_total_safe(data):
    reports = [
        list(map(int, line.split()))
        for line in data.strip().split("\n")
    ]
    reports_safety = [is_safe(report) for report in reports]
    return sum(reports_safety)

if __name__ == "__main__":
    # input.txt is copied from the advent of code
    with open("input.txt") as f:
        data_input = f.read()
    total_safe = find_total_safe(data_input)
    print(total_safe)
