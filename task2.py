import math

def get_koch_points(p1, p2, order):
    if order == 0:
        return [p1, p2]
    
    # Calculate intermediate points for Koch curve
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    
    s = (p1[0] + dx / 3.0, p1[1] + dy / 3.0)
    e = (p1[0] + 2.0 * dx / 3.0, p1[1] + 2.0 * dy / 3.0)
    
    # Peak of the triangle
    v_x = s[0] + (dx / 3.0) * math.cos(math.radians(-60)) - (dy / 3.0) * math.sin(math.radians(-60))
    v_y = s[1] + (dx / 3.0) * math.sin(math.radians(-60)) + (dy / 3.0) * math.cos(math.radians(-60))
    v = (v_x, v_y)
    
    # Recursively get points for segments
    l1 = get_koch_points(p1, s, order - 1)
    l2 = get_koch_points(s, v, order - 1)
    l3 = get_koch_points(v, e, order - 1)
    l4 = get_koch_points(e, p2, order - 1)
    
    return l1[:-1] + l2[:-1] + l3[:-1] + l4

def draw_ascii_snowflake(order):
    # Base triangle vertices
    p1 = (20.0, 5.0)
    p2 = (60.0, 5.0)
    p3 = (40.0, 5.0 + 40.0 * math.sin(math.radians(60)))
    
    # Generate all points for 3 sides
    points = get_koch_points(p1, p2, order)[:-1]
    points += get_koch_points(p2, p3, order)[:-1]
    points += get_koch_points(p3, p1, order)
    
    # Render grid
    grid = [[" " for _ in range(80)] for _ in range(45)]
    for x, y in points:
        r, c = int(y), int(x)
        if 0 <= r < 45 and 0 <= c < 80:
            grid[r][c] = "*"
            
    # Print snowflake directly into VS Code terminal
    for row in grid:
        print("".join(row))

if __name__ == "__main__":
    try:
        level = int(input("Enter recursion level (0-2 recommended for terminal): "))
        if level < 0:
            raise ValueError
        draw_ascii_snowflake(level)
    except ValueError:
        print("Please enter a valid non-negative integer.")