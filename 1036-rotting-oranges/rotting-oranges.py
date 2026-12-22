class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        queue = deque()
        fresh = 0
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        minutes = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1
        if fresh == 0:
            return 0
        while queue and fresh > 0:
            minutes += 1
            for _ in range(len(queue)):
                curr_r, curr_c = queue.popleft()
                for dr, dc in directions:
                    nr = dr + curr_r
                    nc = dc + curr_c
                    if 0 <= nr < rows and 0<= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh-=1
                        queue.append((nr, nc))
        if fresh == 0:
            return minutes
        else:
            return -1