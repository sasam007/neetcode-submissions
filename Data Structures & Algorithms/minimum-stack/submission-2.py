class MinStack:

    def __init__(self):
        self.stack = []
        self.mins = [math.inf]


    def push(self, val: int) -> None:
        self.stack.append(val)
        if val <= self.mins[-1]:
            self.mins.append(val)

    def pop(self) -> None:
        if self.stack[-1] == self.mins[-1]:
            self.mins = self.mins[:-1]
        self.stack = self.stack[:-1]


    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]
