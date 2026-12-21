# 13주 완성: 백준 코딩 테스트 커리큘럼

코드트리 Trail 4~6의 목차 순서를 따르는 13주 계획입니다. 기간은 2026년 12월 14일부터 2027년 3월 14일까지입니다.

| 주차 | 날짜 | 범위 | 필수 | 복습 |
|---:|---|---|---:|---:|
| 1 | 12/14~12/20 | Trail 4 Ch 1. Simulation | 5 | 4 |
| 2 | 12/21~12/27 | Trail 4 Ch 1. Simulation, Trail 4 Ch 2. Backtracking | 5 | 1 |
| 3 | 12/28~1/3 | Trail 4 Ch 2. Backtracking, Trail 4 Ch 3. DFS, Trail 4 Ch 4. BFS | 5 | 4 |
| 4 | 1/4~1/10 | Trail 4 Ch 4. BFS, Trail 4 Ch 5. DP I | 5 | 2 |
| 5 | 1/11~1/17 | Trail 4 Ch 5. DP I, Trail 4 Ch 6. DP II | 5 | 1 |
| 6 | 1/18~1/24 | Trail 5 Ch 1. 중급 자료구조 | 5 | 1 |
| 7 | 1/25~1/31 | Trail 5 Ch 1. 중급 자료구조, Trail 5 Ch 2. Shorten time Technique | 5 | 1 |
| 8 | 2/1~2/7 | Trail 5 Ch 2. Shorten time Technique, Trail 5 Ch 3. Parametric Search | 5 | 2 |
| 9 | 2/8~2/14 | Trail 5 Ch 3. Parametric Search, Trail 5 Ch 4. Greedy, Trail 5 Ch 5. Shortest Path | 5 | 2 |
| 10 | 2/15~2/21 | Trail 5 Ch 5. Shortest Path, Trail 6 Ch 1. Tree, Trail 6 Ch 2. MST | 5 | 4 |
| 11 | 2/22~2/28 | Trail 6 Ch 2. MST, Trail 6 Ch 3. 위상정렬 | 5 | 3 |
| 12 | 3/1~3/7 | Trail 6 Ch 4. String, Trail 6 Ch 5. Advanced DP | 5 | 2 |
| 13 | 3/8~3/14 | 모의고사 3회 | 5 | - |

## 진행 방법

- **평일**: 하루에 필수 문제를 1개씩, 주 5개를 풉니다.
- **토요일**: 그 주의 복습 문제를 풉니다. 이 저장소에 풀이가 있는 문제이므로, 기존 코드를 보지 않고 문제당 30분 안에 구현합니다.
- **일요일**: 그 주에 풀이를 참고한 문제를 다시 풉니다. 밀린 문제가 없으면 쉽니다.

필수 문제는 10분 동안 시간 복잡도와 풀이를 글로 적고, 40분 동안 구현합니다(시뮬레이션은 90분). 시간 안에 풀지 못하면 풀이를 읽고, 코드를 닫은 뒤 처음부터 다시 작성합니다.

일정이 밀리면 복습 문제를 먼저 줄이고, 필수 문제의 순서는 유지합니다. Python으로 시간 초과가 발생하면 같은 코드를 PyPy3로도 제출하여 원인을 구분합니다.

## 1주차 (12/14~12/20)

### 1. 격자 안에서 완전탐색
핵심: 모든 시작 칸을 기준으로 검사하고, 범위 검사를 함수로 분리하기

- [x] **필수** [3085 사탕 게임](https://acmicpc.net/problem/3085)
- [ ] 복습 [14500 테트로미노](https://acmicpc.net/problem/14500)

### 2. 격자 안에서 밀고 당기기
핵심: 한 줄을 1차원 배열로 꺼내서 회전시킨 뒤 다시 넣기

- [x] **필수** [16926 배열 돌리기 1](https://acmicpc.net/problem/16926)
- [x] **필수** [14891 톱니바퀴](https://acmicpc.net/problem/14891)
- [ ] 복습 [20055 컨베이어 벨트 위의 로봇](https://acmicpc.net/problem/20055)

### 3. 격자 안에서 터지고 떨어지는 경우
핵심: 탐색, 제거, 중력을 각각 함수로 나누고 변화가 없을 때까지 반복하기

- [x] **필수** [11559 Puyo Puyo](https://acmicpc.net/problem/11559)
- [ ] 복습 [12100 2048 (Easy)](https://acmicpc.net/problem/12100)

### 4. 격자 안에서 단일 객체를 이동
핵심: dx, dy 배열과 방향 번호로 이동과 회전 표현하기

- [x] **필수** [14499 주사위 굴리기](https://acmicpc.net/problem/14499)
- [ ] 복습 [14503 로봇 청소기](https://acmicpc.net/problem/14503)

## 2주차 (12/21~12/27)

### 4. 격자 안에서 단일 객체를 이동
핵심: dx, dy 배열과 방향 번호로 이동과 회전 표현하기

- [x] **필수** [3190 뱀](https://acmicpc.net/problem/3190)

### 5. 격자 안에서 여러 객체를 이동
핵심: 이동 전 격자와 이동 후 격자를 분리해서 동시 이동 처리하기

- [ ] **필수** [20056 마법사 상어와 파이어볼](https://acmicpc.net/problem/20056)
- [ ] **필수** [17143 낚시왕](https://acmicpc.net/problem/17143)

### 6. K개 중 하나를 N번 선택하기(Simple)
핵심: 재귀 깊이를 선택 횟수로 두고 중복 순열 만들기

- [ ] **필수** [15683 감시](https://acmicpc.net/problem/15683)
- [ ] 복습 [14888 연산자 끼워넣기](https://acmicpc.net/problem/14888)

### 7. K개 중 하나를 N번 선택하기(Conditional)
핵심: 조건을 위반한 즉시 중단하는 가지치기

- [ ] **필수** [2661 좋은수열](https://acmicpc.net/problem/2661)

## 3주차 (12/28~1/3)

### 8. N개 중에 M개 고르기(Simple)
핵심: 현재 원소를 고르는 경우와 고르지 않는 경우로 나누기

- [ ] **필수** [1759 암호 만들기](https://acmicpc.net/problem/1759)
- [ ] 복습 [14889 스타트와 링크](https://acmicpc.net/problem/14889)

### 9. 순열 만들기
핵심: visited 배열로 사용한 원소를 표시하고 복구하기

- [ ] **필수** [10971 외판원 순회 2](https://acmicpc.net/problem/10971)
- [ ] 복습 [9663 N-Queen](https://acmicpc.net/problem/9663)

### 10. DFS
핵심: 연결 요소의 개수와 크기 구하기, 재귀 한도 설정하기

- [ ] **필수** [2468 안전 영역](https://acmicpc.net/problem/2468)

### 11. BFS 탐색
핵심: 큐에 넣는 시점에 방문 처리하고, 한 번의 탐색으로 영역 묶기

- [ ] **필수** [16234 인구 이동](https://acmicpc.net/problem/16234)
- [ ] 복습 [14502 연구소](https://acmicpc.net/problem/14502)

### 12. 가중치가 동일한 그래프에서의 BFS
핵심: 거리 배열로 최단 거리를 구하고, 필요하면 방문 배열에 상태 추가하기

- [ ] **필수** [7562 나이트의 이동](https://acmicpc.net/problem/7562)
- [ ] 복습 [2206 벽 부수고 이동하기](https://acmicpc.net/problem/2206)

## 4주차 (1/4~1/10)

### 12. 가중치가 동일한 그래프에서의 BFS
핵심: 거리 배열로 최단 거리를 구하고, 필요하면 방문 배열에 상태 추가하기

- [ ] **필수** [3055 탈출](https://acmicpc.net/problem/3055)

### 13. subproblem을 그대로 합치면 되는 DP
핵심: dp[i]의 의미를 문장으로 먼저 적고 점화식 세우기

- [ ] **필수** [11727 2×n 타일링 2](https://acmicpc.net/problem/11727)

### 14. 격자 안에서 한 칸씩 전진하는 DP
핵심: 어느 칸에서 올 수 있는지를 기준으로 계산 순서 정하기

- [ ] **필수** [1520 내리막 길](https://acmicpc.net/problem/1520)

### 15. 조건에 맞게 선택적으로 전진하는 DP
핵심: LIS 형태: 앞선 모든 j 중에서 조건을 만족하는 값만 이어 붙이기

- [ ] **필수** [2565 전깃줄](https://acmicpc.net/problem/2565)
- [ ] 복습 [11053 가장 긴 증가하는 부분 수열](https://acmicpc.net/problem/11053)

### 16. 아이템을 적절히 고르는 문제
핵심: 배낭 형태: 아이템을 한 번만 쓰는지 여러 번 쓰는지에 따라 순회 방향 정하기

- [ ] **필수** [2293 동전 1](https://acmicpc.net/problem/2293)
- [ ] 복습 [12865 평범한 배낭](https://acmicpc.net/problem/12865)

## 5주차 (1/11~1/17)

### 16. 아이템을 적절히 고르는 문제
핵심: 배낭 형태: 아이템을 한 번만 쓰는지 여러 번 쓰는지에 따라 순회 방향 정하기

- [ ] **필수** [2294 동전 2](https://acmicpc.net/problem/2294)

### 17. 원하는 State를 정의하여 한 칸씩 나아가는 DP
핵심: 마지막 선택을 상태에 추가하기

- [ ] **필수** [1309 동물원](https://acmicpc.net/problem/1309)
- [ ] 복습 [1149 RGB거리](https://acmicpc.net/problem/1149)

### 18. 연속적이지만 직전 상황에 영향을 받는 DP
핵심: 연속 횟수나 남은 횟수를 상태에 추가하기

- [ ] **필수** [2156 포도주 시식](https://acmicpc.net/problem/2156)
- [ ] **필수** [2240 자두나무](https://acmicpc.net/problem/2240)

### 19. String Matching
핵심: 두 문자열의 접두사 길이를 축으로 하는 2차원 DP

- [ ] **필수** [5582 공통 부분 문자열](https://acmicpc.net/problem/5582)

## 6주차 (1/18~1/24)

### 20. HashMap
핵심: dict, Counter, defaultdict로 O(1) 조회하기

- [ ] **필수** [9375 패션왕 신해빈](https://acmicpc.net/problem/9375)

### 21. TreeMap
핵심: Python에는 TreeMap이 없으므로 dict와 정렬 또는 힙과 지연 삭제로 대체하기

- [ ] **필수** [4358 생태학](https://acmicpc.net/problem/4358)
- [ ] 복습 [7662 이중 우선순위 큐](https://acmicpc.net/problem/7662)

### 22. HashSet
핵심: 중복 제거와 집합 연산하기

- [ ] **필수** [1269 대칭 차집합](https://acmicpc.net/problem/1269)

### 23. TreeSet
핵심: 정렬 상태에서 최솟값과 최댓값 관리하기(힙과 지연 삭제)

- [ ] **필수** [21939 문제 추천 시스템 Version 1](https://acmicpc.net/problem/21939)

### 24. Priority Queue
핵심: heapq의 부호 반전과 두 개의 힙으로 중앙값 유지하기

- [ ] **필수** [1655 가운데를 말해요](https://acmicpc.net/problem/1655)

## 7주차 (1/25~1/31)

### 25. Doubly-LinkedList
핵심: 커서 좌우의 스택 두 개, 그리고 prev와 next 배열로 구현하기

- [ ] **필수** [1406 에디터](https://acmicpc.net/problem/1406)

### 26. Prefix Sum
핵심: 구간 합을 O(1)에 구하고 dict와 결합하기

- [ ] **필수** [2015 수들의 합 4](https://acmicpc.net/problem/2015)
- [ ] 복습 [11660 구간 합 구하기 5](https://acmicpc.net/problem/11660)

### 27. Grid Compression
핵심: 큰 좌표를 순위로 바꾸어 작은 격자로 줄이기

- [ ] **필수** [2672 여러 직사각형의 전체 면적 구하기](https://acmicpc.net/problem/2672)

### 28. LR Technique
핵심: 왼쪽 누적 정보와 오른쪽 누적 정보를 미리 구해서 결합하기

- [ ] **필수** [14719 빗물](https://acmicpc.net/problem/14719)

### 29. +1-1 technique
핵심: 시작점에 +1, 끝점에 -1을 두고 정렬하여 훑기

- [ ] **필수** [19598 최소 회의실 개수](https://acmicpc.net/problem/19598)

## 8주차 (2/1~2/7)

### 30. 전처리
핵심: 질의나 반복 계산에 쓸 값을 미리 배열로 만들어 두기

- [ ] **필수** [20159 동작 그만. 밑장 빼기냐?](https://acmicpc.net/problem/20159)

### 31. Two Pointer
핵심: 두 포인터가 되돌아가지 않는 조건 확인하기

- [ ] **필수** [2531 회전 초밥](https://acmicpc.net/problem/2531)
- [ ] **필수** [20922 겹치는 건 싫어](https://acmicpc.net/problem/20922)
- [ ] 복습 [1806 부분합](https://acmicpc.net/problem/1806)

### 32. 이진탐색
핵심: lower bound와 upper bound를 직접 구현하기

- [ ] **필수** [10816 숫자 카드 2](https://acmicpc.net/problem/10816)

### 33. Parametric Search
핵심: 최적화 문제를 "x일 때 가능한가?"라는 결정 문제로 바꾸기

- [ ] **필수** [2805 나무 자르기](https://acmicpc.net/problem/2805)
- [ ] 복습 [2343 기타 레슨](https://acmicpc.net/problem/2343)

## 9주차 (2/8~2/14)

### 33. Parametric Search
핵심: 최적화 문제를 "x일 때 가능한가?"라는 결정 문제로 바꾸기

- [ ] **필수** [2110 공유기 설치](https://acmicpc.net/problem/2110)

### 34. Greedy Algorithm
핵심: 정렬 기준을 세우고, 그 선택이 손해가 아닌 이유를 설명하기

- [ ] **필수** [13164 행복 유치원](https://acmicpc.net/problem/13164)
- [ ] **필수** [13904 과제](https://acmicpc.net/problem/13904)
- [ ] 복습 [1202 보석 도둑](https://acmicpc.net/problem/1202)

### 35. 상태 반전이 가능한 문제
핵심: 앞에서부터 확정하여 뒤집기의 선택지 없애기

- [ ] **필수** [2138 전구와 스위치](https://acmicpc.net/problem/2138)

### 36. Dijkstra
핵심: 힙에서 꺼낸 거리가 기존 거리보다 크면 건너뛰기

- [ ] **필수** [4485 녹색 옷 입은 애가 젤다지?](https://acmicpc.net/problem/4485)
- [ ] 복습 [1753 최단경로](https://acmicpc.net/problem/1753)

## 10주차 (2/15~2/21)

### 37. Floyd Warshall
핵심: 경유지 k를 가장 바깥 반복문에 두기

- [ ] **필수** [2458 키 순서](https://acmicpc.net/problem/2458)
- [ ] 복습 [11404 플로이드](https://acmicpc.net/problem/11404)

### 38. 트리
핵심: 간선 수와 사이클 여부로 트리를 판별하고 부모 배열 만들기

- [ ] **필수** [4803 트리](https://acmicpc.net/problem/4803)

### 39. 이진 트리와 탐색
핵심: 전위, 중위, 후위 순회의 성질 이용하기

- [ ] **필수** [2250 트리의 높이와 너비](https://acmicpc.net/problem/2250)
- [ ] 복습 [5639 이진 검색 트리](https://acmicpc.net/problem/5639)

### 40. Tree DP
핵심: 자식의 결과를 모아서 부모의 dp[노드][선택 여부] 계산하기

- [ ] **필수** [2533 사회망 서비스(SNS)](https://acmicpc.net/problem/2533)
- [ ] 복습 [15681 트리와 쿼리](https://acmicpc.net/problem/15681)

### 41. LCA
핵심: 깊이를 맞춘 뒤 함께 올라가기, 희소 배열로 가속하기

- [ ] 복습 [11438 LCA 2](https://acmicpc.net/problem/11438)

### 42. Disjoint Set (Union Find)
핵심: 경로 압축과 집합별 부가 정보(크기, 비용) 관리하기

- [ ] **필수** [16562 친구비](https://acmicpc.net/problem/16562)

## 11주차 (2/22~2/28)

### 42. Disjoint Set (Union Find)
핵심: 경로 압축과 집합별 부가 정보(크기, 비용) 관리하기

- [ ] **필수** [4195 친구 네트워크](https://acmicpc.net/problem/4195)

### 43. Kruskal
핵심: 간선을 정렬하고 사이클이 생기지 않는 간선만 선택하기

- [ ] **필수** [4386 별자리 만들기](https://acmicpc.net/problem/4386)
- [ ] 복습 [1197 최소 스패닝 트리](https://acmicpc.net/problem/1197)

### 44. Prim
핵심: 방문한 집합에서 나가는 최소 간선을 힙으로 고르기

- [ ] **필수** [1922 네트워크 연결](https://acmicpc.net/problem/1922)

### 45. Topological Sort
핵심: 진입 차수가 0인 정점부터 큐로 처리하기

- [ ] **필수** [9470 Strahler 순서](https://acmicpc.net/problem/9470)
- [ ] 복습 [1766 문제집](https://acmicpc.net/problem/1766)

### 46. Graph DP
핵심: 위상 순서나 메모이제이션 순서로 dp 값 전파하기

- [ ] **필수** [1937 욕심쟁이 판다](https://acmicpc.net/problem/1937)
- [ ] 복습 [1005 ACM Craft](https://acmicpc.net/problem/1005)

## 12주차 (3/1~3/7)

### 50. Trie
핵심: dict를 중첩하여 접두사 트리 만들기

- [ ] **필수** [5052 전화번호 목록](https://acmicpc.net/problem/5052)
- [ ] **필수** [14725 개미굴](https://acmicpc.net/problem/14725)

### 52. 작은 구간에서 큰 구간으로 확장되는 DP
핵심: 구간 길이를 가장 바깥 반복문에 두기

- [ ] **필수** [11066 파일 합치기](https://acmicpc.net/problem/11066)
- [ ] 복습 [11049 행렬 곱셈 순서](https://acmicpc.net/problem/11049)

### 53. Bitmask
핵심: 집합을 정수로 표현하고 비트 연산으로 조작하기

- [ ] **필수** [1062 가르침](https://acmicpc.net/problem/1062)

### 54. Bitmask DP
핵심: 방문한 집합을 상태로 하는 dp[mask] 세우기

- [ ] **필수** [1311 할 일 정하기 1](https://acmicpc.net/problem/1311)
- [ ] 복습 [2098 외판원 순회](https://acmicpc.net/problem/2098)

## 13주차 (3/8~3/14): 모의고사

### 1회
2문제를 이어서 3시간 안에 풀기

- [ ] [15685 드래곤 커브](https://acmicpc.net/problem/15685)
- [ ] [17140 이차원 배열과 연산](https://acmicpc.net/problem/17140)

### 2회
2문제를 이어서 2시간 30분 안에 풀기

- [ ] [17135 캐슬 디펜스](https://acmicpc.net/problem/17135)
- [ ] [11000 강의실 배정](https://acmicpc.net/problem/11000)

### 3회
단독 문제로 2시간 안에 풀기

- [ ] [17779 게리맨더링 2](https://acmicpc.net/problem/17779)

## 추가 문제

3개월 계획에는 포함하지 않은 문제입니다. 특정 주제가 약하다고 느낄 때 골라서 풉니다. **(선택 주제)** 는 일정에서 제외한 주제입니다.

- 1. 격자 안에서 완전탐색: [2563 색종이](https://acmicpc.net/problem/2563), [1018 체스판 다시 칠하기](https://acmicpc.net/problem/1018)
- 2. 격자 안에서 밀고 당기기: [17406 배열 돌리기 4](https://acmicpc.net/problem/17406)
- 3. 격자 안에서 터지고 떨어지는 경우: [2933 미네랄](https://acmicpc.net/problem/2933), [21609 상어 중학교](https://acmicpc.net/problem/21609)
- 4. 격자 안에서 단일 객체를 이동: [20057 마법사 상어와 토네이도](https://acmicpc.net/problem/20057)
- 5. 격자 안에서 여러 객체를 이동: [19237 어른 상어](https://acmicpc.net/problem/19237)
- 6. K개 중 하나를 N번 선택하기(Simple): [15651 N과 M (3)](https://acmicpc.net/problem/15651)
- 7. K개 중 하나를 N번 선택하기(Conditional): [15684 사다리 조작](https://acmicpc.net/problem/15684)
- 8. N개 중에 M개 고르기(Simple): [6603 로또](https://acmicpc.net/problem/6603), [2961 도영이가 만든 맛있는 음식](https://acmicpc.net/problem/2961), [15686 치킨 배달](https://acmicpc.net/problem/15686)
- 9. 순열 만들기: [10819 차이를 최대로](https://acmicpc.net/problem/10819), [17281 ⚾](https://acmicpc.net/problem/17281)
- 10. DFS: [4963 섬의 개수](https://acmicpc.net/problem/4963), [2573 빙산](https://acmicpc.net/problem/2573), [2667 단지번호붙이기](https://acmicpc.net/problem/2667)
- 11. BFS 탐색: [2636 치즈](https://acmicpc.net/problem/2636)
- 12. 가중치가 동일한 그래프에서의 BFS: [2644 촌수계산](https://acmicpc.net/problem/2644), [1600 말이 되고픈 원숭이](https://acmicpc.net/problem/1600), [7576 토마토](https://acmicpc.net/problem/7576)
- 13. subproblem을 그대로 합치면 되는 DP: [9461 파도반 수열](https://acmicpc.net/problem/9461), [2133 타일 채우기](https://acmicpc.net/problem/2133), [11726 2×n 타일링](https://acmicpc.net/problem/11726)
- 14. 격자 안에서 한 칸씩 전진하는 DP: [11048 이동하기](https://acmicpc.net/problem/11048), [2169 로봇 조종하기](https://acmicpc.net/problem/2169), [1932 정수 삼각형](https://acmicpc.net/problem/1932)
- 15. 조건에 맞게 선택적으로 전진하는 DP: [11055 가장 큰 증가하는 부분 수열](https://acmicpc.net/problem/11055)
- 16. 아이템을 적절히 고르는 문제: [7579 앱](https://acmicpc.net/problem/7579)
- 17. 원하는 State를 정의하여 한 칸씩 나아가는 DP: [15990 1, 2, 3 더하기 5](https://acmicpc.net/problem/15990), [2096 내려가기](https://acmicpc.net/problem/2096)
- 18. 연속적이지만 직전 상황에 영향을 받는 DP: [10844 쉬운 계단 수](https://acmicpc.net/problem/10844), [17404 RGB거리 2](https://acmicpc.net/problem/17404)
- 19. String Matching: [15483 최소 편집](https://acmicpc.net/problem/15483), [1958 LCS 3](https://acmicpc.net/problem/1958), [9251 LCS](https://acmicpc.net/problem/9251)
- 20. HashMap: [1620 나는야 포켓몬 마스터 이다솜](https://acmicpc.net/problem/1620), [20920 영단어 암기는 괴로워](https://acmicpc.net/problem/20920)
- 21. TreeMap: [1302 베스트셀러](https://acmicpc.net/problem/1302)
- 22. HashSet: [7785 회사에 있는 사람](https://acmicpc.net/problem/7785), [11478 서로 다른 부분 문자열의 개수](https://acmicpc.net/problem/11478)
- 23. TreeSet: [21944 문제 추천 시스템 Version 2](https://acmicpc.net/problem/21944)
- 24. Priority Queue: [11279 최대 힙](https://acmicpc.net/problem/11279), [11286 절댓값 힙](https://acmicpc.net/problem/11286)
- 25. Doubly-LinkedList: [5397 키로거](https://acmicpc.net/problem/5397), [23309 철도 공사](https://acmicpc.net/problem/23309)
- 26. Prefix Sum: [16139 인간-컴퓨터 상호작용](https://acmicpc.net/problem/16139), [25682 체스판 다시 칠하기 2](https://acmicpc.net/problem/25682)
- 27. Grid Compression: [18869 멀티버스 Ⅱ](https://acmicpc.net/problem/18869), [18870 좌표 압축](https://acmicpc.net/problem/18870)
- 28. LR Technique: [2304 창고 다각형](https://acmicpc.net/problem/2304), [14476 최대공약수 하나 빼기](https://acmicpc.net/problem/14476), [13398 연속합 2](https://acmicpc.net/problem/13398)
- 29. +1-1 technique: [1689 겹치는 선분](https://acmicpc.net/problem/1689), [20440 🎵니가 싫어 싫어 너무 싫어 싫어 오지 마 내게 찝쩍대지마🎵 - 1](https://acmicpc.net/problem/20440)
- 30. 전처리: [17425 약수의 합](https://acmicpc.net/problem/17425)
- 31. Two Pointer: [2470 두 용액](https://acmicpc.net/problem/2470)
- 32. 이진탐색: [7795 먹을 것인가 먹힐 것인가](https://acmicpc.net/problem/7795), [14921 용액 합성하기](https://acmicpc.net/problem/14921), [1920 수 찾기](https://acmicpc.net/problem/1920)
- 33. Parametric Search: [1939 중량제한](https://acmicpc.net/problem/1939)
- 34. Greedy Algorithm: [1700 멀티탭 스케줄링](https://acmicpc.net/problem/1700)
- 35. 상태 반전이 가능한 문제: [1439 뒤집기](https://acmicpc.net/problem/1439), [1080 행렬](https://acmicpc.net/problem/1080), [1285 동전 뒤집기](https://acmicpc.net/problem/1285)
- 36. Dijkstra: [1261 알고스팟](https://acmicpc.net/problem/1261), [9370 미확인 도착지](https://acmicpc.net/problem/9370)
- 37. Floyd Warshall: [1956 운동](https://acmicpc.net/problem/1956), [11562 백양로 브레이크](https://acmicpc.net/problem/11562)
- 38. 트리: [1240 노드사이의 거리](https://acmicpc.net/problem/1240), [1068 트리](https://acmicpc.net/problem/1068)
- 39. 이진 트리와 탐색: [9934 완전 이진 트리](https://acmicpc.net/problem/9934), [1991 트리 순회](https://acmicpc.net/problem/1991)
- 40. Tree DP: [1949 우수 마을](https://acmicpc.net/problem/1949)
- 41. LCA: [3584 가장 가까운 공통 조상](https://acmicpc.net/problem/3584), [1761 정점들의 거리](https://acmicpc.net/problem/1761)
- 42. Disjoint Set (Union Find): [1717 집합의 표현](https://acmicpc.net/problem/1717), [10775 공항](https://acmicpc.net/problem/10775)
- 43. Kruskal: [6497 전력난](https://acmicpc.net/problem/6497), [14621 나만 안되는 연애](https://acmicpc.net/problem/14621), [1647 도시 분할 계획](https://acmicpc.net/problem/1647)
- 44. Prim: [16398 행성 연결](https://acmicpc.net/problem/16398)
- 45. Topological Sort: [14567 선수과목 (Prerequisite)](https://acmicpc.net/problem/14567), [3665 최종 순위](https://acmicpc.net/problem/3665), [2252 줄 세우기](https://acmicpc.net/problem/2252)
- 46. Graph DP: [2056 작업](https://acmicpc.net/problem/2056), [2637 장난감 조립](https://acmicpc.net/problem/2637)
- 47. Manacher's algorithm **(선택 주제)**: [14444 가장 긴 팰린드롬 부분 문자열](https://acmicpc.net/problem/14444), [10942 팰린드롬?](https://acmicpc.net/problem/10942)
- 48. String Hashing **(선택 주제)**: [15829 Hashing](https://acmicpc.net/problem/15829), [3033 가장 긴 문자열](https://acmicpc.net/problem/3033)
- 49. KMP **(선택 주제)**: [16916 부분 문자열](https://acmicpc.net/problem/16916), [1786 찾기](https://acmicpc.net/problem/1786), [1701 Cubeditor](https://acmicpc.net/problem/1701), [4354 문자열 제곱](https://acmicpc.net/problem/4354)
- 50. Trie: [14426 접두사 찾기](https://acmicpc.net/problem/14426), [5670 휴대폰 자판](https://acmicpc.net/problem/5670)
- 51. Bitonic Cycle **(선택 주제)**: [10272 현상금 사냥꾼 김정은](https://acmicpc.net/problem/10272), [2618 경찰차](https://acmicpc.net/problem/2618)
- 52. 작은 구간에서 큰 구간으로 확장되는 DP: [10714 케이크 자르기 2](https://acmicpc.net/problem/10714), [1509 팰린드롬 분할](https://acmicpc.net/problem/1509)
- 53. Bitmask: [15787 기차가 어둠을 헤치고 은하수를](https://acmicpc.net/problem/15787), [11723 집합](https://acmicpc.net/problem/11723)
- 54. Bitmask DP: [1102 발전소](https://acmicpc.net/problem/1102), [1562 계단 수](https://acmicpc.net/problem/1562)
