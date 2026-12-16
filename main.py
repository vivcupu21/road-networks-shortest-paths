import os
from _heapq import heappop, heappush


def solve(data):
    push = heappush
    pop = heappop
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hub_end = pos + s
        dist = [-1] * n
        heap = []
        while pos < hub_end:
            h = nums[pos]
            pos += 1
            dist[h] = 0
            push(heap, h)
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            # Pack destination (13 bits cover N<=5000) above the
            # 20-bit weight (w<=10^6) into one small int per road.
            adj[nums[pos]].append((nums[pos + 1] << 20) | nums[pos + 2])
            pos += 3
        count = 0
        total = 0
        while heap:
            packed = pop(heap)
            d = packed >> 13
            u = packed & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    result = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
