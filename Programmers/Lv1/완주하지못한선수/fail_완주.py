# 틀린 이유 100,000명 이하이기 때문에 이중 for문을 돌릴 경우 시간이 많이 걸림 시간복잡도 상승
# 이런식으로 코드를 짜면 참여자와 합격자 모두 들어온 경우에 합이 아닌 곱으로 되어버리기 때문에 정답이 될 수가 없다.

def solution(participant, completion):
    ans_dict = {}
    answer = ""
    for i in participant:
        for j in completion:
            if i == j:
                ans_dict[i] = ans_dict.get(i, 0) + 1
            else:
                ans_dict[i] = ans_dict.get(i, 0)
    for key, val in ans_dict.items():
        if val == 0 or val >= 2:
            answer += key
    return answer