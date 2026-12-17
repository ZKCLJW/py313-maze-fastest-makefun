import os
import sys


def solve_maze(maze):
    rows = maze.split(b"\n")
    if rows and rows[-1] == b"":
        rows.pop()
    height = len(rows)
    width = len(rows[0])
    stride = width + 2

    start_raw = maze.find(b"S")
    exit_raw = maze.find(b"E")
    start_row, start_col = divmod(start_raw, width + 1)
    exit_row, exit_col = divmod(exit_raw, width + 1)

    if b"#" not in maze:
        return abs(start_row - exit_row) + abs(start_col - exit_col)

    grid = bytearray(b"#" * (stride * (height + 2)))
    for index, row in enumerate(rows):
        offset = (index + 1) * stride + 1
        grid[offset:offset + width] = row

    start = (start_row + 1) * stride + start_col + 1
    goal = (exit_row + 1) * stride + exit_col + 1

    size = len(grid)
    dist_a = [-1] * size
    dist_b = [-1] * size
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    wall = 35

    while front_a and front_b:
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
            depth_a, depth_b = depth_b, depth_a
        next_depth = depth_a + 1
        following = []
        append = following.append
        board = grid
        mine = dist_a
        theirs = dist_b
        for pos in front_a:
            near = pos - 1
            if board[near] != wall and mine[near] < 0:
                other = theirs[near]
                if other >= 0:
                    return next_depth + other
                mine[near] = next_depth
                append(near)
            near = pos + 1
            if board[near] != wall and mine[near] < 0:
                other = theirs[near]
                if other >= 0:
                    return next_depth + other
                mine[near] = next_depth
                append(near)
            near = pos - stride
            if board[near] != wall and mine[near] < 0:
                other = theirs[near]
                if other >= 0:
                    return next_depth + other
                mine[near] = next_depth
                append(near)
            near = pos + stride
            if board[near] != wall and mine[near] < 0:
                other = theirs[near]
                if other >= 0:
                    return next_depth + other
                mine[near] = next_depth
                append(near)
        front_a = following
        depth_a = next_depth
    return -1


def main():
    if len(sys.argv) > 2:
        input_path = sys.argv[1]
        output_path = sys.argv[2]
    else:
        names = [name for name in os.listdir("/input") if name.endswith(".in")]
        input_path = os.path.join("/input", names[0])
        output_path = os.path.join("/output", names[0][:-3] + ".out")
    with open(input_path, "rb") as handle:
        data = handle.read().strip(b"\n")
    answers = [str(solve_maze(maze)) for maze in data.split(b"\n\n") if maze]
    with open(output_path, "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
