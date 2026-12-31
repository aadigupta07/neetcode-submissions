class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(position[i], speed[i]) for i in range(len(position))]
        cars.sort()

        stack = []

        for i in range(len(position)):
            time = (target-cars[i][0])/cars[i][1]

            while stack and time >= stack[-1]:
                stack.pop()
            
            stack.append(time)

        return len(stack)