class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        time = 0
        pairs = sorted(zip(position, speed))
        position, speed = [x for x, _ in pairs], [y for _, y in pairs]

        for i in range(len(position)):
            temp_time = (target - position.pop()) / speed.pop()
            if temp_time > time:
                time = temp_time
                fleets += 1
        return fleets
                