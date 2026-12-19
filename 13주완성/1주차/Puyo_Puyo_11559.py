# 11559
# [코드 리뷰] 정답이다. "이번 턴에 터진 것이 있는가(pobbed)"로 반복을 끝내고, 그룹을 모두 지운 뒤에 중력을 한 번만 적용한 흐름이 정확하다.
#            중력도 아래 행부터 처리해서 이미 정리된 칸 위로만 떨어뜨린다. 하지만 설계 단계에서 요구한 "함수 나누기"를 하지 않았다.
#
# 1. 모든 코드가 while True 하나 안에 들어 있다. 이것이 가장 큰 문제다.
#    - 탐색(그룹 찾기), 제거, 중력이 한 덩어리라서 버그가 나면 어디서 났는지 찾기 어렵다.
#    - find_groups() -> 4개 이상인 그룹 목록 반환, remove(groups), apply_gravity()로 나누면
#      메인 반복문은 "groups = find_groups(); if not groups: break; remove(groups); apply_gravity(); ans += 1" 다섯 줄이 된다.
#    - 다음 주 시뮬레이션 문제(20056, 17143)는 단계가 더 많다. 지금 습관을 고치지 않으면 그 문제들에서 2시간이 걸린다.
#
# 2. 중력 처리를 더 단순하게 할 수 있다.
#    - 지금은 뿌요마다 빈칸을 따라 내려가며 gr 플래그로 이동 여부를 확인한다. 정답이지만 생각할 거리가 많다.
#    - 열마다 '.'이 아닌 문자만 모아서 아래부터 채우고, 남은 위쪽을 '.'로 채우면 끝난다.
#      col = [lst[x][y] for x in range(12) if lst[x][y] != '.']
#      col = ['.'] * (12 - len(col)) + col
#
# 3. 이름
#    - pobbed는 popped의 오타다. 이름 오타는 나중에 같은 변수를 다른 철자로 쓰는 버그로 이어진다.
#    - bb_lst, gr, now는 의미가 드러나지 않는다. group, moved, color처럼 쓴다.
#    - 12와 6이 코드 곳곳에 있다. ROWS, COLS = 12, 6으로 한 번만 정의한다.
#
# 4. 그룹을 찾자마자 지운 것은 이 문제에서는 안전하다. 지운 칸과 같은 색이면서 연결된 칸은 이미 같은 그룹에 들어 있기 때문이다.
#    다만 왜 안전한지 설명할 수 있어야 한다. 설명이 어렵다면 그룹을 먼저 모두 모으고 나중에 지우는 편이 실수가 적다.
#
# 잘한 점: 반복 종료 조건과 연쇄 횟수를 세는 위치(터진 경우에만 ans += 1)가 정확하다. BFS도 큐에 넣는 시점에 방문 처리를 했다.
from collections import deque

lst = []
for _ in range(12):
    lst.append(list(input().strip()))

dx = [1,-1,0,0]
dy = [0,0,1,-1]

ans = 0

while True:
    visited = [[False] * 6 for _ in range(12)]
    pobbed = False
    
    for i in range(12):
        for j in range(6):
            if lst[i][j] != '.' and not visited[i][j]:
                visited[i][j] = True 
                bb_lst = [(i, j)]
                dq = deque()
                dq.append((i, j))
                now = lst[i][j]
                
                while dq:
                    x, y = dq.popleft()
                    for k in range(4):
                        nx = x+dx[k]
                        ny = y+dy[k]
                        if 0<=nx<12 and 0<=ny<6 and not visited[nx][ny] and lst[nx][ny] == now:
                            visited[nx][ny] = True
                            bb_lst.append((nx, ny))
                            dq.append((nx, ny))
                if len(bb_lst) >= 4:
                    pobbed = True
                    for x, y in bb_lst:
                        lst[x][y] = '.'
    if not pobbed:
        break
    ans += 1

    for x in range(10, -1, -1):
        for y in range(6):
            if lst[x][y] != '.':
                gr = False
                tx = x+1
                while tx < 12 and lst[tx][y] == '.':
                    gr = True
                    tx += 1
                if gr:
                    tx -= 1
                    lst[tx][y] = lst[x][y]
                    lst[x][y] = '.'
print(ans)
