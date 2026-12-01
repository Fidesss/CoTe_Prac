def solution(phone_book):
    answer = True
    sort_phone_book = sorted(phone_book)
    
    for i in range(len(sort_phone_book) - 1): # 가장 작은 길이의 인덱스를 꺼냄
        if sort_phone_book[i] in sort_phone_book[i+1][:len(sort_phone_book[i])]:
            answer = False
    
    return answer