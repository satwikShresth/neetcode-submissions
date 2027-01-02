class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        pass
        re = math.ceil(len(weights) / days)
        lower_bound = max(weights)
        higher_bound = max([sum(weights[re * i : re * (i + 1)]) for i in range(days)])

        def check_shipment(cap):
            ships = 1
            space = cap
            for w in weights:
                if space - w < 0:
                    ships += 1
                    space = cap
                space -= w
            return ships

        l, r = lower_bound, higher_bound

        while l < r:
            mid = (l + r) // 2
            ships = check_shipment(mid)

            if ships > days:
                l = mid + 1
            else:
                r = mid

        return r