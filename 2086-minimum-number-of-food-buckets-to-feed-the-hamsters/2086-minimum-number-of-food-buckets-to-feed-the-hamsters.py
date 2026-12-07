class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        count = 0
        n = len(hamsters)

        for i in range(n):
            if hamsters[i] == "H":

                if i > 0 and hamsters[i-1] == "B":
                    continue

                if i < n-1 and hamsters[i+1] == ".":
                    hamsters[i+1] = "B"
                    count += 1

                elif i > 0 and hamsters[i-1] == ".":
                    hamsters[i-1] = "B"
                    count += 1

                else:
                    return -1

        return count

        