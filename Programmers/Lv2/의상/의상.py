def solution(clothes):
    dict_clothes= {}
    answer = 1
    for i in clothes:
        key = i[1]
        dict_clothes[key] = dict_clothes.get(key, 0) + 1
    
    for key, val in dict_clothes.items():
        answer *= val+1
    answer -= 1
    return answer

# 의상은 겹치지 않아야하는데
# 각각 입는다와 안입는다. 전체에서 다 안입는다는 없으니 -1을 해준다.