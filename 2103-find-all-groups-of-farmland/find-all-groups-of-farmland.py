
class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m = len(land)
        n = len(land[0])

        ans = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:

                    c2 = j
                    while c2 < n and land[i][c2] == 1:
                        c2 += 1

                    r2 = i
                    while r2 < m and land[r2][j] == 1:
                        r2 += 1

                    ans.append([i, j, r2-1, c2-1])
                    for x in range(i, r2):
                        for y in range(j, c2):
                            land[x][y] = 0

        return ans
