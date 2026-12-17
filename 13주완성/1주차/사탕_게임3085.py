# 3085
# [코드 리뷰] 정답은 맞지만, 면접관 앞에서 설명하기에는 부족한 코드다.
#
# 1. 정답인 이유를 설명할 수 있는가?
#    - 원래 보드의 최댓값을 따로 계산하지 않았는데도 맞는 이유는 같은 색끼리의 교환(변화 없음)도 시도하기 때문이다.
#      의도한 것이 아니라 우연히 맞았다면 위험하다. 면접에서 "교환 없이 이미 최대인 경우는?"이라고 물으면 바로 답해야 한다.
#    - 교환한 두 칸을 지나는 행과 열만 검사해도 되는 이유(바뀐 구간은 반드시 두 칸 중 하나를 지난다)를 주석으로 남겼어야 한다.
# 2. 이름이 동작과 다르다.
#    - dfs는 재귀도 탐색도 하지 않는다. 인접한 칸과 교환을 시도할 뿐이므로 try_swaps가 맞다.
#    - lst, cal, ta, tb는 의미가 없다. board, count_run, r, c처럼 읽는 사람이 바로 이해하는 이름을 쓴다.
# 3. 필요 없는 코드가 있다.
#    - 오른쪽과 아래쪽 칸만 교환하면 같은 쌍을 두 번 보지 않으므로 visited 배열과 4방향 반복이 필요 없다.
#    - swap은 board[a][b], board[c][d] = board[c][d], board[a][b] 한 줄이면 된다.
# 4. cal 함수가 같은 while문을 4번 복사했다.
#    - 방향만 다른 코드는 (dr, dc) 반복으로 합친다. 복사한 코드는 한 곳만 고치고 나머지를 잊는 버그의 원인이 된다.
# 5. global ans로 결과를 바꾼다.
#    - cal이 길이를 return하고 호출한 쪽에서 max를 구하면, 함수를 따로 테스트할 수 있고 흐름도 명확해진다.
#
# 다음 문제부터: 풀이를 쓰기 전에 "왜 맞는가"를 한 줄로 적고, 함수 하나는 일 하나만 하도록 나눈다.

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
