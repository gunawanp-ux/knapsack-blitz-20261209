"""Exact 0/1 knapsack solver for the make.fun "Knapsack Blitz" bounty.

Reads the single batch file from an input directory and writes one answer
per case to the matching output file, as the competition rules require:

    python3 main.py            (reads /input/<id>.in, writes /output/<id>.out)

Input format: T, then per case N and W, then N lines of "weight value".
Every case meets at least one of four bounds (rules), so per case the
solver picks the cheapest exact method:

  * every usable item fits (total weight <= W): answer is the value sum;
  * DP over capacities when n * W is small;
  * DP over values when n * (total value) is small;
  * meet in the middle when n is small (<= 36).

Both DPs use list comprehensions with an inlined comparison over list
slices instead of Python inner loops (about 3x faster than a map(max, ...)
form in local benchmarks), which is what makes them fast enough for the
1-1.6 s caps.
Only the standard library is used. No input is read from stdin and
nothing is printed: answers go to the output file only.
"""

import os
from bisect import bisect_right

INF = 10 ** 30


def _dp_capacity(items, W):
    """Max value with capacity W. items: list of (weight, value)."""
    dp = [0] * (W + 1)
    for w, v in items:
        # A list comprehension with an inlined comparison beats map(max, ...)
        # here: about 3x faster in local benchmarks on the practice batch.
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def _dp_value(items, total_value, W):
    """Max value with capacity W, via min-weight per value."""
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        # Same list-comprehension form as the capacity DP, with min.
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    # Largest value whose minimum weight still fits the capacity; the
    # list comprehension runs in C and beats a generator plus max().
    return [v for v, weight in enumerate(dp) if weight <= W][-1]


def _subsets(items, W):
    """All (weight, value) pairs of subsets whose weight is at most W."""
    subs = [(0, 0)]
    for w, v in items:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    return subs


def _meet_in_middle(items, W):
    """Exact meet-in-the-middle solver for small n."""
    half = len(items) // 2
    left = _subsets(items[:half], W)
    left.sort()
    # Keep only the Pareto frontier of the left half: increasing weight
    # with strictly increasing value, so fewer bisections are needed.
    kept = []
    best = -1
    for w, v in left:
        if v > best:
            best = v
            kept.append((w, v))
    left = kept
    right = _subsets(items[half:], W)
    right.sort()
    # Prefix best values over increasing weight.
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        j = bisect_right(rw, W - w) - 1
        if j >= 0:
            total = v + rv[j]
            if total > ans:
                ans = total
    return ans


def solve_case(items, W):
    """items: list of (weight, value) with weight >= 1, value >= 0."""
    # Drop items that can never be taken, and items worth nothing.
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    # Estimated element-operation costs of each exact method.
    cap_cost = n * (W + 1) if W <= 2_000_000 else None
    val_cost = n * (total_v + 1) if total_v <= 2_000_000 else None
    mitm_cost = (1 << (n // 2 + 1)) * 4 if n <= 36 else None
    options = [(c, m) for c, m in
               ((cap_cost, 0), (val_cost, 1), (mitm_cost, 2)) if c is not None]
    # The rules guarantee at least one bound holds, so options is nonempty.
    options.sort()
    method = options[0][1]
    if method == 0:
        return _dp_capacity(usable, W)
    if method == 1:
        return _dp_value(usable, total_v, W)
    return _meet_in_middle(usable, W)


def solve_all(nums):
    """nums: flat list of ints for the whole batch. Returns answers."""
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(solve_case(items, W))
    return answers


def run(input_dir, output_dir):
    names = [f for f in os.listdir(input_dir) if f.endswith(".in")]
    if not names:
        return
    name = names[0]
    case_id = name[:-3]
    with open(os.path.join(input_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    answers = solve_all(nums)
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + ".out"), "w") as fh:
        fh.write("\n".join(map(str, answers)))
        fh.write("\n")


def main():
    run("/input", "/output")


if __name__ == "__main__":
    main()
