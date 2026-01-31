def asteroid_collision(asteroids):
    stack = []

    for ast in asteroids:
        # We only need to handle collisions when the current asteroid is moving LEFT (< 0)
        # and the top of the stack is moving RIGHT (> 0).
        while stack and ast < 0 < stack[-1]:
            if stack[-1] < abs(ast):
                # The positive asteroid is smaller; destroy it and keep checking
                stack.pop()
                continue
            elif stack[-1] == abs(ast):
                # Both are the same size; destroy both and move to next asteroid
                stack.pop()
            break 
        else:
            # This 'else' belongs to the 'while' loop. 
            # It executes if the while loop was NOT broken (no collision or current survives).
            stack.append(ast)
            
    return stack

# --- Main Function ---
if __name__ == "__main__":
    # Test Case 1: Different sizes
    input1 = [5, 10, -5]
    # Test Case 2: Equal sizes (both explode)
    input2 = [8, -8]
    # Test Case 3: Sequential destruction
    input3 = [10, 2, -5]
    
    print(f"Input: {input1} -> Output: {asteroid_collision(input1)}")
    print(f"Input: {input2} -> Output: {asteroid_collision(input2)}")
    print(f"Input: {input3} -> Output: {asteroid_collision(input3)}")