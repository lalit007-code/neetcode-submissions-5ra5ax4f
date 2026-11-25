class MinStack:

    def __init__(self):
        self.stack = []
        self.mn = []

    def push(self, val: int) -> None:
        if self.mn and self.mn[-1] >= val:
            self.mn.append(val)
        elif not self.mn:
            self.mn.append(val)
        self.stack.append(val)

    def pop(self) -> None:
        if self.stack:
            popedElement = self.stack.pop()
            if self.mn and popedElement == self.mn[-1]:
                self.mn.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        # print(self.mn)
        return self.mn[-1] if self.mn else 0
