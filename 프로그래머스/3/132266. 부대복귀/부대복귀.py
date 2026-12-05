#1->2
#2->1,3
#3->2
from collections import deque
def solution(n, roads, sources, destination):
    answer = []
    # board=[[-1]*n for _ in range(n)]
    node=[[] for _ in range(n+1)]
    visited=[-1] *(n+1)
    # print(node)
    for i in range(len(roads)):
        x,y=roads[i]
        # print(x,y)
        node[x].append(y)
        node[y].append(x)
    
    q=deque()
    q.append(destination)
    visited[destination]=0
    while q:
        cur=q.popleft()
        for v in node[cur]:
            if(visited[v]!=-1):
                continue
            visited[v]=visited[cur]+1
            q.append(v)
        # print(q)
    # print(visited)
    for sour in sources:
        answer.append(visited[sour])
    return answer