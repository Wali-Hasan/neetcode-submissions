class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)


        for i, eq in enumerate(equations):
            num = eq[0]
            den = eq[1]
            adj[num].append([den, values[i]])
            adj[den].append([num, 1.0 / values[i]])

        def bfs(src, target):
            if src not in adj or target not in adj:
                return -1 
            q = deque([[src, 1]])
            visited = set()
            while q:
                curr = q.popleft()
                if curr[0] in visited:
                    continue
                visited.add(curr[0])
                if curr[0] == target:
                    return curr[1]
                for item in adj[curr[0]]:
                    q.append([item[0], item[1]*curr[1]])
            return -1
        return [bfs(q[0], q[1]) for q in queries]
