# 16926
# [코드 리뷰] 정답이고 시간도 충분하다(300x300, R=1000에서 0.15초). 하지만 2시간은 시험에서 불합격이다. 원인은 실력이 아니라 설계다.
#
# 1. 같은 일을 두 번 구현했다. 이것이 2시간이 걸린 가장 큰 이유다.
#    - cal()은 겹을 따라 r칸 걷고, 아래 while문은 겹을 따라 한 바퀴 걷는다. 둘 다 "경계에서 튕기고 방향을 바꾸는" 까다로운 코드다.
#    - tlst를 만든 시점에 겹의 길이 L을 알고 있으므로 nidx = r % L 이다. cal()은 통째로 필요 없다.
#    - 문제를 받으면 "이미 가진 값으로 바로 계산할 수 있는가?"부터 확인한다. 시뮬레이션은 계산할 수 없을 때만 한다.
#
# 2. 경계에서 나갔다가 되돌아오는 방식은 버그를 만든다.
#    - 한 칸 나가고, 되돌리고, 방향을 바꾸고, 다시 한 칸 가는 4단계를 매번 맞춰야 한다. 실수할 곳이 4군데다.
#    - 겹의 네 변은 좌표가 정해져 있다. 위쪽 행, 오른쪽 열, 아래쪽 행, 왼쪽 열을 for문 4개로 꺼내면 끝난다.
#      top, bottom, left, right = i, n-1-i, i, m-1-i
#      for y in range(left, right): ...   # 위쪽 변
#      ... 같은 방식으로 나머지 세 변
#    - 꺼낸 리스트는 layer[k:] + layer[:k] 슬라이싱으로 돌리고, 같은 순서로 다시 넣는다.
#
# 3. visited를 겹마다 n x m 크기로 새로 만든다.
#    - 한 겹은 2(h+w)-4칸뿐인데 매번 9만 칸을 만들어 전체 O(nm * min(n,m)) 낭비가 생긴다. 이번에는 통과했지만 제한이 크면 시간 초과다.
#    - 2번처럼 변의 길이로 반복하면 visited 자체가 필요 없다.
#
# 4. 작은 것들
#    - round(min(n, m)/2): 실수 나눗셈 후 반올림은 의도가 불분명하다. min(n, m) // 2 로 쓴다.
#    - nidx는 if문 안에서만 정의된다. 조건이 한 번도 참이 아니면 NameError가 난다. 지금은 우연히 안전할 뿐이다.
#    - tlst[(j+nidx)%len(tlst)]를 한 줄에 두 번 계산한다. 변수로 빼면 읽기 쉽다.
#    - input() 대신 sys.stdin.readline을 쓴다. 입력이 9만 개라 습관을 들여야 한다.
#
# 다음 문제부터: 10분 설계 단계에서 "어떤 값을 시뮬레이션 없이 계산할 수 있는가"와 "좌표 범위를 for문으로 바로 쓸 수 있는가"를 먼저 적는다.
# 시간 기록: 약 2시간 (목표 40분). 3일 뒤에 2번 방식으로 다시 풀 것.

n, m, r = map(int, input().split())

lst = []
for _ in range(n):
    lst.append(list(map(int, input().split())))

ans = [[0 for _ in range(m)]for __ in range(n)]

dx = [-1, 0, 1, 0]
dy = [0, 1, 0, -1]

def cal(t):
    x = t
    y = t
    k = 0
    cnt = 0
    while cnt < r:
        cnt += 1
        x = x+dx[k]
        y = y+dy[k]
        if x<0+t or x>=n-t or y<0+t or y>=m-t:
            cnt -= 1
            x = x-dx[k]
            y = y-dy[k]
            k = (k+1)%4
    return (x, y)

t = round(min(n, m)/2)
for i in range(t):
    nx, ny = cal(i)
    
    visited = [[False for _ in range(m)]for __ in range(n)]
    tlst = []
    a = i
    b = i
    c = 1
    while not visited[a][b]:
        visited[a][b] = True
        tlst.append((a, b))
        if a == nx and b == ny:
            nidx = len(tlst)-1
        a = a+dx[c]
        b = b+dy[c]
        if a<0+i or a>=n-i or b<0+i or b >=m-i:
            a = a-dx[c]
            b = b-dy[c]
            c = (c+1)%4
            a = a+dx[c]
            b = b+dy[c]
            
    for j in range(len(tlst)):
        ans[tlst[j][0]][tlst[j][1]] = lst[tlst[(j+nidx)%len(tlst)][0]][tlst[(j+nidx)%len(tlst)][1]]
    
for row in ans:
    print(*row)
