# Intuition: Each timer value or range directly maps to a specific traffic signal color, with anything else falling under "Invalid".
# Approach: Use simple conditional checks (if-elif-else) matching the exact rules in order and return the corresponding color string.
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"