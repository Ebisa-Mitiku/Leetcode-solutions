class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        road = [0] * (n + 1)

        # Mark coverage of existing bulbs using difference array
        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])

                road[l] += 1
                road[r + 1] -= 1

        ans = 0
        count = 0

        # Check coverage and install additional bulbs
        for i in range(n):
            count += road[i]

            if count == 0:
                ans += 1

                # Install bulb at i + 1 (or n - 1)
                r = min(n - 1, i + 2)

                # This bulb covers the current position
                count += 1

                # Schedule the end of its coverage
                road[r + 1] -= 1

        return ans