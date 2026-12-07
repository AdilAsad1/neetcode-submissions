class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if intervals is None or not isinstance(intervals, list):
            raise ValueError("intervals must be a list")

        cleaned = []
        for interval in intervals:
            if not isinstance(interval, (list, tuple)) or len(interval) != 2:
                raise ValueError("each interval must be a [start, end] pair")
            start = interval[0]
            end = interval[1]
            if isinstance(start, bool) or not isinstance(start, (int, float)):
                raise ValueError("interval bounds must be numbers")
            if isinstance(end, bool) or not isinstance(end, (int, float)):
                raise ValueError("interval bounds must be numbers")
            if end < start:
                raise ValueError("interval end must not be before start")
            cleaned.append([start, end])

        cleaned = sorted(cleaned)  # sorts by start, then by end

        merged = []
        for interval in cleaned:
            start = interval[0]
            end = interval[1]
            if len(merged) == 0:
                merged.append([start, end])
            else:
                last = merged[len(merged) - 1]
                if start <= last[1]:
                    if end > last[1]:
                        last[1] = end
                else:
                    merged.append([start, end])
        return merged