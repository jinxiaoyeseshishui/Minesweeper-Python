import random
import os

board = []
mineBoard = []
visited = []

dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]
# 初始化棋盘、地雷板和访问记录
def init_board(rows,cols):
    global board, mineBoard, visited
    board = [['#' for _ in range(cols)] for _ in range(rows)]
    mineBoard = [[0 for _ in range(cols)] for _ in range(rows)]
    visited = [[False for _ in range(cols)] for _ in range(rows)]
# 放置地雷
def place_mines(rows,cols,mines):
    count = 0
    while count < mines:
        x = random.randint(0,rows-1)
        y = random.randint(0,cols-1)
        if mineBoard[x][y] != '*':
            mineBoard[x][y] = '*'
            count += 1
# 检查坐标是否在棋盘内       
def in_bounds(x, y, rows, cols):
    return 0 <= x < rows and 0 <= y < cols
# 计算坐标周围的地雷数量
def count_mines(x, y, rows, cols):
    count = 0
    for i in range(8):
        nx = x + dx[i]
        ny = y + dy[i]
        if in_bounds(nx, ny, rows, cols) and mineBoard[nx][ny] == '*':
            count += 1
    return count
# 深度优先搜索
def dfs(x,y,rows,cols):
    if not in_bounds(x,y,rows,cols) or visited[x][y] or mineBoard[x][y] != 0: return
    visited[x][y] = True
    cnt = count_mines(x,y,rows,cols)
    if cnt > 0: board[x][y] = str(cnt)
    else: board[x][y] = ' ' 
    for i in range(8):
        dfs(x + dx[i], y + dy[i], rows, cols)
# 判断是否游戏结束
def is_win(rows,cols):
    for i in range(rows):
        for j in range(cols):
            if mineBoard[i][j] != '*' and visited[i][j] == False: return False
    return True

# 显示所有地雷
def reveal_all(rows,cols):
    for i in range(rows):
        for j in range(cols):
            if mineBoard[i][j] == '*': board[i][j] = '*'
# 打印棋盘
def print_board(rows,cols):
    print("  ", end="")
    for j in range(cols):
        print(f'{j+1:2d}', end="")
    print()
    for i in range(rows):
        print(f'{i+1:2d}', end="")
        for j in range(cols):
            print(f' {board[i][j]}', end="")
        print()
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
def main():
    rows = int(input("请输入棋盘行数:"))
    cols = int(input("请输入棋盘列数:"))
    mines = int(input("请输入地雷数量:"))
    if mines <= 0 or mines >= rows * cols:
        print("地雷数量必须大于0且小于总格子数！")
        return
    init_board(rows,cols)
    place_mines(rows,cols,mines)
    while True:
        clear_screen()
        print_board(rows,cols)
        try:
            x,y = map(int, input("请输入坐标(行 列,从1开始):").split())
            x -= 1
            y -= 1
        except:
            print("输入格式错误，请输入行和列的数字！")
            continue
        if not in_bounds(x,y,rows,cols): 
            print("坐标越位!")
            continue
        if visited[x][y]: 
            print("该位置已翻开!")
            continue
        if mineBoard[x][y] == '*':
            print("游戏结束！你踩到了地雷！")
            reveal_all(rows,cols)
            print_board(rows,cols)
            break
        dfs(x,y,rows,cols)
        if is_win(rows,cols):
            reveal_all(rows,cols)
            print_board(rows,cols)
            print("恭喜你，你赢了！")
            break
if __name__ == "__main__":    main()
