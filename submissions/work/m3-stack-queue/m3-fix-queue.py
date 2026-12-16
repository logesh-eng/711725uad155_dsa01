from collections import deque

line = deque()
line.append("Asha")
line.append("Ravi")
line.append("Meena")

while line:
    print("Serving", line.popleft())