def solution(nums):
    answer = 0
    dict_a = {}
    take_able = len(nums)/2
    for i in nums:
        dict_a[i] = dict_a.get(1,0) + 1
    if take_able < len(dict_a):
        answer = take_able
    else:
        answer = len(dict_a)
    return answer
