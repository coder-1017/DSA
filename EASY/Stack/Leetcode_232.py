"""
Problem: 232 - Implement Queue using Stacks
Platform: LeetCode
Difficulty: Easy

Topics:
- Stack
- Queue
- Design
- Data Structures

Approach:
Two Stacks

Time Complexity:
- push: O(1)
- pop: Amortized O(1)
- peek: Amortized O(1)
- empty: O(1)

Auxiliary Space Complexity: O(n)

Key Insight:
Use two stacks to simulate queue behaviour.
One stack handles incoming elements, while the
other provides elements in FIFO order.
"""

class MyQueue:

    def __init__(self):
        self.stk1 = []
        self.stk2 = []

    def push(self, x: int) -> None:
        self.stk1.append(x)

    def pop(self) -> int:
        if len(self.stk2) == 0:
            while len(self.stk1) != 0:
                ele = self.stk1.pop()
                self.stk2.append(ele)

        return self.stk2.pop()

    def peek(self) -> int:
        if len(self.stk2) == 0:
            while len(self.stk1) != 0:
                ele = self.stk1.pop()
                self.stk2.append(ele)

        return self.stk2[-1]

    def empty(self) -> bool:
        if len(self.stk1) == 0 and len(self.stk2) == 0:
            return True

        else:
            return False


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()