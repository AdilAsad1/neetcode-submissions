class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        a = sorted(intervals, key = lambda x: x[0])
        output = [a[0]]
        for start, end in a[1:]:
            lastend = output[-1][1]
            if start <= lastend:
                output[-1][1] = max(lastend, end)
            else:
                output.append([start,end])
        return output