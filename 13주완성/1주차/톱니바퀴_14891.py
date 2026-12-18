# 14891
# [코드 리뷰] 정답이다. 어제보다 확실히 나아졌다. 핵심인 "모든 회전 방향을 먼저 정하고(dirs), 회전은 나중에 한꺼번에"를 정확히 지켰다.
#            이 문제에서 가장 많이 틀리는 지점을 피했다는 뜻이다. 다만 아직 코드가 길고, 같은 패턴을 반복하는 습관이 남아 있다.
#
# 1. screw()를 직접 한 칸씩 옮겨서 구현했다. 인덱스 실수가 나기 쉬운 코드다.
#    - 시계 방향: lst[:] = lst[-1:] + lst[:-1]
#    - 반시계 방향: lst[:] = lst[1:] + lst[:1]
#    - 또는 collections.deque의 rotate(dir) 한 줄이면 된다. 어제 리뷰의 "슬라이싱으로 돌리기"를 여기서 썼어야 한다.
#
# 2. 2와 6이 무엇인지 코드만 봐서는 알 수 없다.
#    - RIGHT, LEFT = 2, 6 처럼 상수로 이름을 붙이면 wlst[ln][RIGHT] == wlst[ln+1][LEFT]로 읽힌다.
#    - 시험 중에 2와 6을 바꿔 쓰는 실수는 예제로도 잘 안 잡힌다.
#
# 3. 왼쪽과 오른쪽 반복문이 거의 같다.
#    - 이 정도 길이라면 둘로 나눈 것이 읽기 쉬워서 괜찮다. 다만 prev_dir 변수는 필요 없다.
#      dirs[ln] = -dirs[ln+1], dirs[rn] = -dirs[rn-1]로 쓰면 바로 옆 톱니바퀴를 기준으로 한다는 뜻이 드러난다.
#
# 4. 점수 계산을 if문 4개로 썼다.
#    - ans = sum(wlst[i][0] << i for i in range(4)). 점수가 1, 2, 4, 8인 것은 2의 거듭제곱이라는 신호다.
#
# 5. dir은 Python 내장 함수 이름이다. 덮어쓰면 나중에 dir()을 쓸 때 오류가 난다. d나 direction을 쓴다.
#
# 잘한 점: 입력이 공백 없는 숫자라는 것을 처리했고(list(map(int, input().strip()))), 주석으로 0과 1, 1과 -1의 의미를 적었다. 계속 유지할 것.
import sys
input = sys.stdin.readline

# N극은 0, S극은 1
wlst = []
for _ in range(4):
    wlst.append(list(map(int, input().strip())))
k = int(input())

def screw(lst, dir):
    if dir == -1:
        temp = lst[0]
        for i in range(7):
            lst[i] = lst[i+1]
        lst[7] = temp
    elif dir == 1:
        temp = lst[7]
        for i in range(7, 0, -1):
            lst[i] = lst[i-1]
        lst[0] = temp

# 방향이 1인 경우는 시계 방향이고, -1인 경우는 반시계 방향
for _ in range(k):
    num, dir = map(int, input().split())
    num -= 1
    dirs = [0, 0, 0, 0]   # 각 톱니바퀴의 회전 방향 메모 (0이면 안 돌림)
    dirs[num] = dir
    
    # 왼쪽
    prev_dir = dir
    for ln in range(num-1, -1, -1):
        if wlst[ln][2] == wlst[ln+1][6]:
            break
        prev_dir = -prev_dir
        dirs[ln] = prev_dir
        
    # 오른쪽
    prev_dir = dir
    for rn in range(num+1, 4):
        if wlst[rn][6] == wlst[rn-1][2]:
            break
        prev_dir = -prev_dir
        dirs[rn] = prev_dir

    for i in range(4):
        if dirs[i] != 0:
            screw(wlst[i], dirs[i])
    
ans = 0
if wlst[0][0] == 1:
    ans += 1
if wlst[1][0] == 1:
    ans += 2
if wlst[2][0] == 1:
    ans += 4
if wlst[3][0] == 1:
    ans += 8

print(ans)
