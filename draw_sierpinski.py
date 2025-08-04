import penndraw
import sys
# Part B Recursive structure of Serp


def sierpinski(num_levels, half_side_len, x, y):
    """
    Input: Number of levels, Half side lenght, X, Y

    Output: Sierpinski carper

    Description: recursively draws a Sierpinski carpet using penndraw. 

    Execution: python sierpinski.py <number>
    """

    if num_levels < 1:
        return
    if half_side_len <= 0.001:
        return
    # print(num_levels)
    # print(half_side_len)

    small_half = half_side_len / 3  # saves char space
    dist = 2 * small_half

    penndraw.filled_square(x, y, half_side_len)

    # Top row
    sierpinski(num_levels - 1, small_half, x - dist, y + dist)
    sierpinski(num_levels - 1, small_half, x, y + dist)
    sierpinski(num_levels - 1, small_half, x + dist, y + dist)
    # Mid
    sierpinski(num_levels - 1, small_half, x - dist, y)
    sierpinski(num_levels - 1, small_half, x + dist, y)
    # Bottom
    sierpinski(num_levels - 1, small_half, x - dist, y - dist)
    sierpinski(num_levels - 1, small_half, x, y - dist)
    sierpinski(num_levels - 1, small_half, x + dist, y - dist)


def main():

    num_levels = float(sys.argv[1])
    # print("before s call")
    sierpinski(num_levels, 1.0 / 6.0, 0.5, 0.5)
    # print("after call")
    penndraw.run()


main()
