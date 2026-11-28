class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        count = defaultdict(int)

        
        for i in range(k):
            heapq.heappush_max(heap, nums[i])
            count[nums[i]] += 1

        sol = [heap[0]]

        for i in range(1, len(nums) - k + 1):
            count[nums[i-1]] -= 1

            old_right = i-1 + k-1
            if old_right < i:
                count[ nums[old_right]] -= 1

                count[i] += 1
                heapq.heappush_max(heap, nums[i])

            heapq.heappush_max(heap, nums[i + k -1])
            count[nums[i + k -1]] += 1

            while heap != []:
                if count[heap[0]] < 1:
                    heapq.heappop_max(heap)

                else:
                    sol.append(heap[0])
                    break

        return sol