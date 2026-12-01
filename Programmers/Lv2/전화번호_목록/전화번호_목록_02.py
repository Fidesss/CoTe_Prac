def solution(phone_book):
    book = set(phone_book) # 번호 목록을 빠르게 찾을 수 있는 형태로 바꿔 둠

    for num in phone_book:
        for length in range(1, len(num)):
            if num[:length] in book:
                return False

    return True