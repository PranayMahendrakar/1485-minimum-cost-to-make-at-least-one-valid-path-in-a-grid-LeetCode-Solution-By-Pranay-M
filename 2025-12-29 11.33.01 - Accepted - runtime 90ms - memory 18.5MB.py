class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        from collections import deque
        
        m, n = len(grid), len(grid[0])
        # Directions: 1=right, 2=left, 3=down, 4=up
        dirs = {1: (0, 1), 2: (0, -1), 3: (1, 0), 4: (-1, 0)}
        
        # 0-1 BFS using deque
        dist = [[float('inf')] * n for _ in range(m)]
        dist[0][0] = 0
        dq = deque([(0, 0)])
        
        while dq:
            i, j = dq.popleft()
            
            for d, (di, dj) in dirs.items():
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n:
                    # Cost is 0 if arrow points this direction, else 1
                    cost = 0 if grid[i][j] == d else 1
                    if dist[i][j] + cost < dist[ni][nj]:
                        dist[ni][nj] = dist[i][j] + cost
                        if cost == 0:
                            dq.appendleft((ni, nj))
                        else:
                            dq.append((ni, nj))
        
        return dist[m-1][n-1]