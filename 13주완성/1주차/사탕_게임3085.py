import sys
input = sys.stdin.readline

n = int(input())
lst = []

for _ in range(n):
    lst.append(list(input().strip()))

visited = [[False for _ in range(n)]for __ in range(n)]

def swap(a,b,c,d):
    temp = lst[a][b]
    lst[a][b] = lst[c][d]
    lst[c][d] = temp

def cal(a,b):
    global ans
    cnt = 1
    ta = a
    while ta < n-1:
        ta += 1
        if lst[a][b] == lst[ta][b]:
            cnt += 1
        else:
            break
    ta = a
    while 0 < ta:
        ta -= 1
        if lst[a][b] == lst[ta][b]:
            cnt += 1
        else:
            break
    ans = max(ans, cnt)

    cnt = 1
    tb = b
    while tb < n-1:
        tb += 1
        if lst[a][b] == lst[a][tb]:
            cnt += 1
        else:
            break
    tb = b
    while 0 < tb:
        tb -= 1
        if lst[a][b] == lst[a][tb]:
            cnt += 1
        else:
            break
    ans = max(ans, cnt)

dx = [1,-1,0,0]
dy = [0,0,1,-1]

ans = 0

def dfs(x, y):
    for k in range(4):
        nx = x+dx[k]
        ny = y+dy[k]
        if 0<=nx<n and 0<=ny<n and not visited[nx][ny]:
            swap(x,y,nx,ny)
            cal(x,y)
            cal(nx,ny)
            swap(x,y,nx,ny)

for i in range(n):
    for j in range(n):
        if not visited[i][j]:
            visited[i][j] = True
            dfs(i,j)

print(ans)
