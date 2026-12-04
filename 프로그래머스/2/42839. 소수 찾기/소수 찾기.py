#먼저 모든 조합을 다 구해야함
#이때 앞에가 0이 되는건 빼고, 그리고 중복도 빼고 set으로 만들자
#이 후에 해당 수가 소수인지 구하는 것을 작성

# from itertools import permutations
def solution(numbers):
    answer=0
    N=len(numbers)
    # print(N)
    visited = [False]*N
    result=[]
    s=set()
    
    def permutation():
        if result:
            count=''
            for j in result:
                count+=j
            # print(type(count))
            if (count[0]!='0'):
                s.add(int(count))
            
        for i in range(N):
            if visited[i]:
                continue
            
            visited [i] =True
            result.append(numbers[i])
            
            permutation()
            
            result.pop()
            visited[i]=False
            
        # print(result)
            
    permutation()
    # print(s)
    
    result=0
    for j in s:
        if(j==1):
            continue
        for k in range(2,j):
            if(j%k==0):
                result+=1
                break;
        if(result==0):
            answer+=1
        result=0
    return answer