import sys
from collections import defaultdict


def longest_cycle_len(adj):
    """
    Returns the length of the longest directed cycle in this graph.
    Straight DFS from each node. Not the most efficient approach, but fine for typical challenge inputs.
    """
    # Build a full node set (some nodes only show up as destinations)
    nodes = set(adj)
    for dests in adj.values():
        nodes.update(dests)

    best = 0

    for start in nodes:
        stack = [start]  # current path

        def dfs(curr, depth):
            nonlocal best
            # Note: adj is defaultdict(set), so missing keys just give empty set
            for nxt in adj[curr]:
                if nxt == start:
                    best = max(best, depth + 1)
                    continue

                if nxt in stack:
                    # If we hit a node already in the current path (not the start),
                    # it's a cycle but not one that closes at "start" — ignore for this run.
                    continue

                stack.append(nxt)
                dfs(nxt, depth + 1)
                stack.pop()

        dfs(start, 0)

    return best


def load_graphs(path):
    """
    Input format: source|dest|claim_id|status
    We build one adjacency list per (claim_id, status).
    """
    graphs = defaultdict(lambda: defaultdict(set))

    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 4:
                # quick guard: if the input is messy, just skip the line
                continue

            src, dst, claim_id, status = parts
            graphs[(claim_id, status)][src].add(dst)

    return graphs


def main(path):
    graphs = load_graphs(path)

    best_len = 0
    best_key = None

    for key, adj in graphs.items():
        curr = longest_cycle_len(adj)
        if curr > best_len:
            best_len = curr
            best_key = key

    if best_key and best_len >= 2:
        claim_id, status = best_key
        print(f"{claim_id},{status},{best_len}")
    else:
        print("No cycle found")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python my_solution.py <input_file>")
        sys.exit(1)

    main(sys.argv[1])
