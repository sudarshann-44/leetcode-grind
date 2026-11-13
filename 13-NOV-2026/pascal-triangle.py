# Problem : https://leetcode.com/problems/pascals-triangle/?envType=problem-list-v2&envId=array
# beats 100% yeahhhhhhh first try

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans = [[] for i in range(numRows)]
        for data in range(numRows):
            if data == 0:
                ans[0] = [1]
            elif data == 1:
                ans[1] = [1, 1]
            else:
                local_ans = [1]
                prev = ans[data - 1]
                start = 0
                while start + 1 < len(prev):
                    end = start + 1
                    local_ans.append(prev[start] + prev[end])
                    start += 1
                local_ans.append(1)
                ans[data] = local_ans                
        return ans