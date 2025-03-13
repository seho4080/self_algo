import sys

sys.stdin = open("input1.txt")

T = int(input())

for tc in range(1,T+1):
    N = int(input())

    # 학생 번호를 문자열로 입력받기
    student_num = [input().strip() for _ in range(N)]

    # 최소 자리수는 1에서 시작
    start = 1

    while True:
        temp_student_num = set()  # 중복 확인을 위해 set 사용
        flag = False  # 중복이 발견되면 True로 변경

        for num in student_num:
            # 마지막 start 자리만 추출
            last_digits = "".join(num[-start:])

            # 중복이 발생하면 break
            if last_digits in temp_student_num:
                flag = True
                break
            temp_student_num.add(last_digits)

        # 중복이 발생하지 않으면 종료
        if not flag:
            break
        else:
            start += 1

    print(start)
