import os
import sys
sys.setrecursionlimit(10000)


def solve_one(U, masks):
    full = (1 << U) - 1
    # dedupe, drop empty
    masks = list({m for m in masks if m})
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    if full in masks:
        return 1
    # keep only maximal subsets (a subset of another is never better)
    masks.sort(key=lambda m: -m.bit_count())
    maximal = []
    for m in masks:
        dominated = False
        for big in maximal:
            if m & ~big == 0:
                dominated = True
                break
        if not dominated:
            maximal.append(m)
    masks = maximal
    max_size = masks[0].bit_count()

    # greedy upper bound (deterministic, a few tie-break variants via order)
    def greedy(order):
        uncovered = full
        cnt = 0
        pool = list(order)
        while uncovered:
            best = 0
            best_gain = -1
            for m in pool:
                g = (m & uncovered).bit_count()
                if g > best_gain:
                    best_gain = g
                    best = m
            uncovered &= ~best
            cnt += 1
        return cnt

    ub = greedy(masks)
    # greedy seeded with each of the largest few subsets can improve ub cheaply
    for seed in masks[:6]:
        uncovered = full & ~seed
        cnt = 1
        while uncovered:
            best = 0
            best_gain = -1
            for m in masks:
                g = (m & uncovered).bit_count()
                if g > best_gain:
                    best_gain = g
                    best = m
            uncovered &= ~best
            cnt += 1
        if cnt < ub:
            ub = cnt

    # elements -> subsets covering them; conflict mask per element
    coverers = [[] for _ in range(U)]
    for idx, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            e = lsb.bit_length() - 1
            coverers[e].append(idx)
            mm ^= lsb
    conflict = [0] * U
    for e in range(U):
        c = 0
        for idx in coverers[e]:
            c |= masks[idx]
        conflict[e] = c

    # elements in ascending conflict size: good packing order, computed once
    pack_order = sorted(range(U), key=lambda e: conflict[e].bit_count())
    # elements in ascending coverer count: first uncovered is the branch pick
    branch_order = sorted(range(U), key=lambda e: len(coverers[e]))

    def packing_lb(uncovered):
        # greedy set of uncovered elements pairwise sharing no subset
        rest = uncovered
        cnt = 0
        for e in pack_order:
            if rest >> e & 1:
                cnt += 1
                rest &= ~conflict[e]
                if not rest:
                    break
        return cnt

    sizes_desc = sorted((m.bit_count() for m in masks), reverse=True)

    def size_lb(need):
        s = 0
        for i, sz in enumerate(sizes_desc):
            s += sz
            if s >= need:
                return i + 1
        return len(sizes_desc) + 1

    lb = max(size_lb(U), packing_lb(full))
    if lb >= ub:
        return ub

    failed = set()
    pack_bits = [(1 << e, conflict[e]) for e in pack_order]
    branch_bits = [(1 << e, coverers[e]) for e in branch_order]
    masks_t = tuple(masks)

    def dfs(uncovered, k):
        # can uncovered be covered with k subsets?
        if uncovered == 0:
            return True
        if k == 0:
            return False
        if uncovered.bit_count() > k * max_size:
            return False
        if k == 1:
            for m in masks_t:
                if uncovered & ~m == 0:
                    return True
            return False
        key = (uncovered << 6) | k
        if key in failed:
            return False
        # packing lower bound prune, with early exit
        rest = uncovered
        cnt = 0
        for bit, conf in pack_bits:
            if rest & bit:
                cnt += 1
                if cnt > k:
                    failed.add(key)
                    return False
                rest &= ~conf
                if not rest:
                    break
        # branch on uncovered element with fewest covering subsets
        best_opts = None
        for bit, opts in branch_bits:
            if uncovered & bit:
                best_opts = opts
                break
        # options by descending gain, dropping gain-dominated ones
        gains = [masks_t[i] & uncovered for i in best_opts]
        gains.sort(key=int.bit_count, reverse=True)
        cand_masks = []
        for g in gains:
            dominated = False
            for kept in cand_masks:
                if g & ~kept == 0:
                    dominated = True
                    break
            if not dominated:
                cand_masks.append(g)
        for m in cand_masks:
            if dfs(uncovered & ~m, k - 1):
                return True
        failed.add(key)
        return False

    # search downward from ub-1: one unsatisfiable proof ends it when
    # the greedy bound is already optimal
    for k in range(ub - 1, lb - 1, -1):
        if not dfs(full, k):
            return k + 1
    return lb


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        U = nums[pos]
        M = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(M):
            k = nums[pos]
            pos += 1
            mask = 0
            for _ in range(k):
                mask |= 1 << nums[pos]
                pos += 1
            masks.append(mask)
        out.append(str(solve_one(U, masks)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
