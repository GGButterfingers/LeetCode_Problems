def dfs(grid, i, j, rows, cols):
    # Boundary check and check if the current cell is water ('0')
    if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] == '0':
        return
    
    # Mark the current cell as visited by "sinking" it (turning it to '0')
    grid[i][j] = '0'
    
    # Explore all 4 cardinal directions
    dfs(grid, i + 1, j, rows, cols) # Down
    dfs(grid, i - 1, j, rows, cols) # Up
    dfs(grid, i, j + 1, rows, cols) # Right
    dfs(grid, i, j - 1, rows, cols) # Left

def num_islands(grid):
    if not grid:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    
    for i in range(rows):
        for j in range(cols):
            # When we find land ('1'), it's the start of a new island
            if grid[i][j] == '1':
                count += 1
                # Use DFS to "sink" the entire island
                dfs(grid, i, j, rows, cols)
                
    return count

# --- Main Function ---
if __name__ == "__main__":
    # Test Case 1: Three distinct islands
    grid1 = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    
    # Test Case 2: One giant island
    grid2 = [
        ["1", "1", "1"],
        ["0", "1", "0"],
        ["1", "1", "1"]
    ]

    # Note: The function modifies the grid in-place (sinks it)
    print(f"Number of islands in Grid 1: {num_islands(grid1)}")
    print(f"Number of islands in Grid 2: {num_islands(grid2)}")