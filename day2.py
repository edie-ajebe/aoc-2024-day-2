from typing import List


def parse_input(text: str) -> List[List[int]]:
    return [list(map(int, line.split())) for line in text.strip().splitlines() if line.strip()]


def is_safe(report: List[int]) -> bool:
    if len(report) < 2:
        return True

    diffs = [report[i + 1] - report[i] for i in range(len(report) - 1)]

    increasing = all(1 <= d <= 3 for d in diffs)
    decreasing = all(-3 <= d <= -1 for d in diffs)

    return increasing or decreasing


def is_safe_with_dampener(report: List[int]) -> bool:
    if is_safe(report):
        return True

    for i in range(len(report)):
        candidate = report[:i] + report[i + 1:]
        if is_safe(candidate):
            return True

    return False


def solve(text: str) -> tuple[int, int]:
    reports = parse_input(text)
    part1 = sum(1 for report in reports if is_safe(report))
    part2 = sum(1 for report in reports if is_safe_with_dampener(report))
    return part1, part2


if __name__ == "__main__":
    sample = """\
7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9
"""
    p1, p2 = solve(sample)
    print("Sample Part 1:", p1)  # expected 2
    print("Sample Part 2:", p2)  # expected 4
