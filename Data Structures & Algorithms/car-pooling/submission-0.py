class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        pickup = []
        drop = []

        for trip in trips:
            num = trip[0]
            fr = trip[1]
            to = trip[2]

            heapq.heappush(pickup, (fr, num))
            heapq.heappush(drop, (to, num))
        
        cur = 0

        while pickup:
            if pickup[0][0] < drop[0][0]:
                stuff = heapq.heappop(pickup)
                cur += stuff[1]
                if cur > capacity:
                    return False
            else:
                stuff = heapq.heappop(drop)
                cur -= stuff[1]
        
        return True