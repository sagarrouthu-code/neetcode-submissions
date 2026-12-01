class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        cars = list(zip(position , speed))
        cars.sort(reverse=True)

        times = []
        stack = []

        for p,s in cars:

            time = (target - p) / s
            times.append(time)

        for time in times:

            if not stack or time > stack[-1]:

                stack.append(time)

        return len(stack)
