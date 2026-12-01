def solution(participant, completion):
    ans_dict = {}
    answer = ""
    for name in participant:
        ans_dict[name] = ans_dict.get(name, 0) + 1
    for name in completion:
        ans_dict[name] -= 1
    for key, val in ans_dict.items():
        if val > 0:
            answer += key
    return answer
