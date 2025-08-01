print("\n=== 🎮 Welcome to the Magic Square Game! 🎮 ===\n")
print("📝 INSTRUCTIONS:")
print("- You need to enter 9 numbers (1 to 9), without repeating any.")
print("- These numbers will fill a 3x3 grid.")
print("- The goal is to arrange them so every row, column, and diagonal adds up to 15.")
print("- You have 60 seconds to complete the game!")
print("- After entering all 9 numbers, the game will tell you whether it's a magic square.\n")
print("👉 Let's begin!\n")

def to_2d(square):
    return [square[i:i+3] for i in range(0, 9, 3)]

def is_magic(grid):
    target = 15
    for row in grid:
        if sum(row) != target:
            return False
    for col in range(3):
        if sum(grid[row][col] for row in range(3)) != target:
            return False
    if sum(grid[i][i] for i in range(3)) != target:
        return False
    if sum(grid[i][2 - i] for i in range(3)) != target:
        return False
    return True

# Get user input
nums = input("Enter 9 numbers (1-9) separated by spaces: ").split()

# Convert to integers
if len(nums) != 9:
    print("Please enter exactly 9 numbers!")
else:
    try:
        square = [int(n) for n in nums]
        if sorted(square) != list(range(1, 10)):
            print("Numbers must be unique from 1 to 9.")
        else:
            grid = to_2d(square)
            for row in grid:
                print(row)
            if is_magic(grid):
                print("It is a magic square!")
            else:
                print("Not a magic square.")
    except ValueError:
        print("Please enter only numbers.")
