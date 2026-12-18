# Backtracking


# Solve the N-Queens Problem
def solve_n_queens(size):
    """Return all solutions as lists of board rows, using Q for a queen."""
    if size < 1:
        return []

    solutions = []
    board = [-1] * size
    used_columns = set()
    used_diagonals_down = set()
    used_diagonals_up = set()

    def place_queen(row):
        if row == size:
            solution = []
            for queen_column in board:
                line = ["." for _ in range(size)]
                line[queen_column] = "Q"
                solution.append("".join(line))
            solutions.append(solution)
            return

        for column in range(size):
            diagonal_down = row - column
            diagonal_up = row + column

            if column in used_columns:
                continue
            if diagonal_down in used_diagonals_down:
                continue
            if diagonal_up in used_diagonals_up:
                continue

            board[row] = column
            used_columns.add(column)
            used_diagonals_down.add(diagonal_down)
            used_diagonals_up.add(diagonal_up)

            place_queen(row + 1)

            # Undo the choice before trying the next column.
            board[row] = -1
            used_columns.remove(column)
            used_diagonals_down.remove(diagonal_down)
            used_diagonals_up.remove(diagonal_up)

    place_queen(0)
    return solutions


# Generate All Permutations of a String
def string_permutations(text):
    """Return all distinct permutations of a string."""
    results = []
    letters = sorted(text)
    used = [False] * len(letters)
    current = []

    def build_permutation():
        if len(current) == len(letters):
            results.append("".join(current))
            return

        for index in range(len(letters)):
            if used[index]:
                continue

            # Skip repeated letters at the same position.
            if index > 0 and letters[index] == letters[index - 1] and not used[index - 1]:
                continue

            used[index] = True
            current.append(letters[index])

            build_permutation()

            current.pop()
            used[index] = False

    build_permutation()
    return results


# Generate All Subsets of an Array
def all_subsets(values):
    """Return all subsets, including the empty subset."""
    results = []
    current = []

    def build_subsets(index):
        if index == len(values):
            results.append(current.copy())
            return

        # Make subsets that leave out this value.
        build_subsets(index + 1)

        # Make subsets that include this value.
        current.append(values[index])
        build_subsets(index + 1)
        current.pop()

    build_subsets(0)
    return results


# Solve a Sudoku Puzzle
def solve_sudoku(board):
    """
    Solve a 9x9 Sudoku board in place.
    Empty cells should be represented by 0.
    Return True if a solution is found, otherwise False.
    """
    def can_place(row, column, number):
        # Check the row and column.
        for index in range(9):
            if board[row][index] == number:
                return False
            if board[index][column] == number:
                return False

        # Check the 3x3 box.
        box_row = (row // 3) * 3
        box_column = (column // 3) * 3

        for current_row in range(box_row, box_row + 3):
            for current_column in range(box_column, box_column + 3):
                if board[current_row][current_column] == number:
                    return False

        return True

    def fill_empty_cell():
        for row in range(9):
            for column in range(9):
                if board[row][column] == 0:
                    for number in range(1, 10):
                        if can_place(row, column, number):
                            board[row][column] = number

                            if fill_empty_cell():
                                return True

                            # Undo the choice if it leads to a dead end.
                            board[row][column] = 0

                    return False

        return True

    return fill_empty_cell()


# Rat in a Maze Problem
def rat_in_maze(maze):
    """
    Find a path from the top-left to the bottom-right.
    1 means open; 0 means blocked.
    Return the path as coordinates, or None if no path exists.
    """
    if not maze or not maze[0]:
        return None

    rows = len(maze)
    columns = len(maze[0])

    if maze[0][0] == 0 or maze[rows - 1][columns - 1] == 0:
        return None

    path = []
    visited = set()

    def find_path(row, column):
        if row < 0 or row >= rows or column < 0 or column >= columns:
            return False
        if maze[row][column] == 0 or (row, column) in visited:
            return False

        path.append((row, column))
        visited.add((row, column))

        if row == rows - 1 and column == columns - 1:
            return True

        # Try moving down, right, up, then left.
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        for row_step, column_step in directions:
            if find_path(row + row_step, column + column_step):
                return True

        # This cell does not lead to the exit, so backtrack.
        path.pop()
        return False

    if find_path(0, 0):
        return path

    return None


# Example usage
if __name__ == "__main__":
    queens_solutions = solve_n_queens(4)
    print("Number of 4-Queens solutions:", len(queens_solutions))
    for row in queens_solutions[0]:
        print(row)

    print("Permutations of 'cat':", string_permutations("cat"))
    print("Subsets of [1, 2, 3]:", all_subsets([1, 2, 3]))

    sudoku_board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]

    if solve_sudoku(sudoku_board):
        print("Solved Sudoku:")
        for row in sudoku_board:
            print(row)
    else:
        print("No Sudoku solution found.")

    maze = [
        [1, 1, 0, 0],
        [0, 1, 1, 0],
        [0, 0, 1, 1],
        [0, 0, 0, 1],
    ]
    print("Rat in a maze path:", rat_in_maze(maze))