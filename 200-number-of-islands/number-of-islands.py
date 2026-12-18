class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def solve(r,c):
            if r<0 or c<0 or r>n-1 or c>m-1 or grid[r][c]!='1':
                return 
            grid[r][c]='2'
            solve(r+1,c)
            solve(r-1,c)
            solve(r,c+1)
            solve(r,c-1)


        n=len(grid)
        m=len(grid[0])
        count=0
        for i in range(n):
            for j in range(m):
                if grid[i][j]=='1':
                    count+=1
                    solve(i,j)
        return (count)
    
        