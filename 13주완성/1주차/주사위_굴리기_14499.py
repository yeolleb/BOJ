# 14499
# [코드 리뷰] 정답이다. 이동할 칸이 범위 밖이면 굴리지도, 출력하지도 않고 넘어가는 처리와
#            "먼저 굴리고, 그다음 바닥면과 칸을 비교"하는 순서가 정확하다. 이 문제에서 가장 많이 틀리는 두 지점을 모두 피했다.
#
# 1. roll()의 temp 교환 4개는 정답이지만, 인덱스 하나만 바꿔 써도 예제로는 잘 안 잡힌다.
#    - 튜플 대입을 쓰면 temp 없이 한 줄로 끝나고, "굴린 뒤 각 면이 어디서 왔는가"가 한눈에 보인다.
#      동쪽: dice[0], dice[1], dice[4], dice[5] = dice[5], dice[4], dice[0], dice[1]
#    - 북쪽과 남쪽, 동쪽과 서쪽은 서로 반대 방향이므로 한쪽을 쓰고 대입 순서만 뒤집으면 된다.
#
# 2. 0~5가 어느 면인지 코드만 봐서는 알 수 없다.
#    - TOP, BOTTOM, NORTH, SOUTH, EAST, WEST = range(6) 처럼 상수로 이름을 붙이면
#      dice[BOTTOM] = mmap[x][y], print(dice[TOP])으로 읽힌다. 14891의 2와 6과 같은 문제다.
#
# 3. dx, dy의 0번 칸을 비워 두고 명령 번호(1~4)를 그대로 인덱스로 쓴 것은 좋다. 이번 주제의 핵심이 이것이다.
#    다만 0번 칸이 왜 비어 있는지 한 줄 주석을 달아 두면 나중에 읽을 때 헷갈리지 않는다.
#
# 4. x, y가 행, 열이라는 점을 놓치지 않았다. 이 문제는 x가 세로라서 dx = [0, 0, 0, -1, 1]이 북, 남이 된다.
#    다음 주 3190 뱀도 같은 좌표계이니 그대로 가져간다.
#
# 잘한 점: 지난 리뷰의 "같은 패턴 반복"을 roll() 함수 하나로 묶었고, 메인 반복문이 이동, 굴리기, 칸 처리, 출력 네 단계로 짧게 읽힌다.

# 칸 0 맞으면 -> 주사위 바닥면 숫자를 칸에 입력
# 칸 0 아니면 -> 칸의 숫자를 주사위 바닥면에 입력하고 칸은 0으로 변경
# 굴릴때 마다 주사위 윗면 출력

n, m, x, y, k = map(int, input().split())
mmap = []
for _ in range(n):
    mmap.append(list(map(int, input().split())))
cmds = list(map(int, input().split()))

# 위, 바닥, 북, 남, 동, 서
dice = [0, 0, 0, 0, 0, 0]
dx = [0, 0, 0, -1, 1]
dy = [0, 1, -1, 0, 0]

def roll(c):
    if c == 1:
        temp = dice[1]
        dice[1] = dice[4]
        dice[4] = dice[0]
        dice[0] = dice[5]
        dice[5] = temp
    elif c == 2:
        temp = dice[1]
        dice[1] = dice[5]
        dice[5] = dice[0]
        dice[0] = dice[4]
        dice[4] = temp
    elif c == 3:
        temp = dice[1]
        dice[1] = dice[2]
        dice[2] = dice[0]
        dice[0] = dice[3]
        dice[3] = temp
    elif c == 4:
        temp = dice[1]
        dice[1] = dice[3]
        dice[3] = dice[0]
        dice[0] = dice[2]
        dice[2] = temp

for cmd in cmds:
    nx = x+dx[cmd]
    ny = y+dy[cmd]
    if 0<=nx<n and 0<=ny<m:
        x = nx
        y = ny
        roll(cmd)
        if mmap[x][y] == 0:
            mmap[x][y] = dice[1]
        else:
            dice[1] = mmap[x][y]
            mmap[x][y] = 0
        print(dice[0])
