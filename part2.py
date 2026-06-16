from part1 import is_safe

def is_safe_with_dampener(report):
    if is_safe(report):
        return True

    for i in range(len(report)):
        excluded_report = report[:i] + report[i+1:]
        if is_safe(excluded_report):
            return True

    return False


def find_total_safe(data):
    reports = [
        list(map(int, line.split()))
        for line in data.strip().split("\n")
    ]
    return sum(is_safe_with_dampener(report) for report in reports)

# input.txt is copied from the advent of code
with open("input.txt") as f:
    data_input = f.read()
total_safe = find_total_safe(data_input)
print(total_safe)