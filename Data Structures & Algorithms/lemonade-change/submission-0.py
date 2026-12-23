class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        changes = {}
        changes[5] = 0
        changes[10] = 0
        # changes[20] = 0

        for bill in bills:
            if bill == 5:
                changes[5] += 1
            elif bill == 10:
                if changes[5] > 0:
                    changes[5] -= 1
                    changes[10] += 1
                else:
                    return False
            else:
                if changes[5] == 0:
                    return False
                if changes[10] == 0 and changes[5] < 3:
                    return False
                if changes[10] > 0:
                    changes[10] -= 1
                    changes[5] -= 1
                else:
                    changes[5] -= 3

        return True