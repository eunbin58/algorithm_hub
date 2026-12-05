#10동안 자격이있음
#그럼 discount의 처음부터 10개를 끊고 안에 무엇이 몇개 있는지 한다음에
#다음 한칸으로 갔을때는 앞에꺼 빼고 뒤에꺼 넣고 하는 식으로 하면 되는거 아닐까?
#그리고 매 순간 want랑 number수 보다 curDiscount에 있는것이 더 큰지 계산 해야하는건가?
#=> 더 효율적인 방법이 있을 것 같은데..
def solution(want, number, discount):
    answer = 0
    turn=len(discount)-10
    # print(turn)
    curDiscount=discount[:10]
    dic={}
    # print(curDiscount)
    for i in curDiscount:
        dic[i]=dic.get(i,0)+1
    flag=0
    for j in range(len(want)):
        if(dic.get(want[j],0)<number[j]):
            flag+=1
    if(flag==0):
        answer+=1
    for i in range(turn):
        dic[discount[i]]=dic[discount[i]]-1
        dic[discount[10+i]]=dic.get(discount[10+i],0)+1
        for j in range(len(want)):
            # print(j,dic)
            if(dic.get(want[j],0)<number[j]):
                flag+=1
        if(flag==0):
            answer+=1
        flag=0
    return answer