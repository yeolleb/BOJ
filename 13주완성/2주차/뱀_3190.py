# 3190
# [코드 리뷰] 정답이다. "X초가 끝난 뒤 회전"을 time을 올리기 전에 확인해서 회전 시점을 정확히 맞췄고,
#            머리를 먼저 늘리고 충돌 검사, 그다음 꼬리 처리 순서도 문제 규칙 그대로다. 방향 전환이 시간순으로 주어진다는 점을 이용해
#            lcnt 포인터 하나로 처리한 것도 좋다.
#
# 1. 뱀 이동을 리스트 한 칸씩 밀기로 구현했다. 사과 분기의 append + len(snake)-3 반복문은 정답이지만 한 번 읽어서는 이해하기 어렵다.
#    - 머리는 앞에 넣고, 사과가 없을 때만 꼬리를 빼면 끝난다. 두 분기가 "꼬리를 빼는가"만 다르다.
#      snake.appendleft((x, y))
#      if (x, y) in apple_set: apple_set.remove((x, y))
#      else: snake.pop()
#    - collections.deque를 쓰면 appendleft와 pop이 모두 O(1)이다. 이 문제 분류가 덱인 이유다.
#
# 2. (x, y) in snake, (x, y) in apples는 리스트라서 매번 처음부터 끝까지 훑는다(O(길이)).
#    - N이 100 이하라 통과하지만, 격자 board[x][y]에 사과(1)와 뱀(2)을 표시하면 O(1)로 확인할 수 있다.
#      격자 시뮬레이션에서는 "좌표 목록" 대신 "격자에 표시"하는 습관이 다음 주 20056, 17143에서 시간을 줄여 준다.
#
# 3. dir은 Python 내장 함수 이름이다. 14891 리뷰에서도 지적한 부분이다. d나 direction을 쓴다.
#
# 4. 몸과 부딪히는 경우의 break가 8칸이 아니라 12칸 들여쓰기 되어 있다. 동작은 같지만 들여쓰기는 항상 4칸 단위로 맞춘다.
#
# 잘한 점: dx, dy를 오른쪽부터 시계 방향(동, 남, 서, 북) 순서로 두어 'D'는 +1, 'L'은 -1로 회전을 한 줄에 처리했다.
#          이번 주제의 핵심인 "방향 번호로 회전 표현하기"를 정확히 썼다. 사과를 다 먹어도 끝나지 않는다는 점도 확인하고 while True로 둔 것이 맞다.
n = int(input())
k = int(input())

apples = []
for _ in range(k):
    x, y = map(int, input().split())
    apples.append((x-1, y-1))

l = int(input())
ls = []
for _ in range(l):
    tx, c = input().split()
    x = int(tx)
    ls.append((x, c))

dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

time = 0
snake = [(0, 0)]
dir = 0
lcnt = 0
    
while True:
    # 방향 회전하는 경우
    if lcnt < l and ls[lcnt][0] == time:
        if ls[lcnt][1] == 'D':
            dir = (dir+1) % 4
        else:
            dir = (dir-1) % 4
        lcnt += 1
    
    time += 1
    x, y = snake[0]
    x = x+dx[dir]
    y = y+dy[dir]
    
    # 벽에 부딪히는 경우
    if x<0 or x>=n or y<0 or y>=n:
        break
    # 몸과 부딪히는 경우
    if (x, y) in snake:
            break
    
    if (x, y) in apples:
        apples.remove((x, y))
        snake.append((snake[-1][0], snake[-1][1]))
        for i in range(len(snake)-3, -1, -1):
            snake[i+1] = snake[i]
        snake[0] = (x, y)
    else:
        for i in range(len(snake)-2, -1, -1):
            snake[i+1] = snake[i]
        snake[0] = (x, y)

print(time)
