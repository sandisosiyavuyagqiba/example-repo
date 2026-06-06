# Pseudocode:

# Create a function that accepts a 2D list.
# The grid contains "#" symbols for mines and "-" symbols for safe spaces.
# Return a new 2D list where each "-" is replaced by the number of mines touching that position.
# Mines can touch a position horizontally, vertically, or diagonally.
# Keep every "#" unchanged in the final grid.    

# Python code:

def minesweeper(grid):
                
    # Return a grid where each "-" is replaced by number of adjacent mines
    solved_grid = []

    # Go through each row in the grid
    for row in range(len(grid)):
        solved_row = []
        
        # Go through each column in the current row
        for col in range(len(grid[row])):
            
            # If the current position is a mine, keep it as "#"
            if grid[row][col] == "#":
                solved_row.append("#")
                
            # If the current position is not a mine, count nearby mines
            else:
                mine_count = 0
                
                # Check the rows above, on and below the current row
                for row_offset in range(-1, 2):
                    
                    #Check the columns left, on and right of the current column
                    for col_offset in range(-1, 2):
                        check_row = row + row_offset
                        check_col = col + col_offset
                        
                        # Do not check the current poisiton against itself
                        if row_offset == 0 and col_offset == 0:
                            continue
                        
                        # Only check positions that are inside the grid
                        if 0 <= check_row < len(grid):
                            if 0 <= check_col < len(grid[check_row]):
                                if grid[check_row][check_col] == "#":
                                    mine_count += 1
                                    
                solved_row.append(mine_count)
            
        solved_grid.append(solved_row)
    
    return solved_grid

example_grid =[ 
        ["-", "-", "-", "#", "#"],
        ["-", "#", "-", "-", "-"],
        ["-", "-", "#", "-", "-"],
        ["-", "#", "#", "-", "-"],
        ["-", "-", "-", "-", "-"]
]

# Call function and Print 2D list
result = minesweeper(example_grid)

for row in result:
    print(row)