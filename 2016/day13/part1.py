from collections import deque

def wall(x,y,input):
    while x < 0 or y < 0:
        return True
    val = x*x + 3*x + 2*x*y + y + y*y + input
    return bin(val).count("1") % 2 != 0

def part1(input,tar_x,tar_y):
    queue = deque([(1,1,0)])
    visited = set([(1,1)])
    while queue:
        x, y, steps = queue.popleft()

        if x == tar_x and y == tar_y:
            return steps
        for dir_x, dir_y in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x + dir_x, y + dir_y
            if (nx, ny) not in visited and not wall(nx, ny, input):
                visited.add((nx, ny))
                queue.append((nx, ny, steps + 1))
    return -1

input = 1362
tar_x = 31
tar_y = 39

print(part1(input,tar_x,tar_y))