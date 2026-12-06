def solution(files):
    tmp = []
    
    for file in files:
        head, number, tail = '', '', ''  # 파일마다 초기화
        
        for i in range(len(file)):
             # 처음 숫자가 나오면 HEAD와 나머지 분리
            if file[i].isdigit():
                head = file[:i]
                rest = file[i:]
                
                for j in range(len(rest)):
                    # 숫자가 아니거나, NUMBER 길이가 이미 5글자가 된 경우 TAIL로 분리
                    if not rest[j].isdigit() or j == 5:
                        tail = rest[j:]
                        number = rest[:j]
                        break
                else:
                    # 문자열 끝까지 모두 숫자이고 5글자 이하인 경우
                    number = rest
                    
                tmp.append([head, number, tail])
                break

    # HEAD(대소문자 무시), NUMBER(정수 변환) 기준으로 정렬
    tmp = sorted(tmp, key=lambda x: (x[0].lower(), int(x[1])))

    # 분리했던 [head, number, tail]을 다시 합쳐서 반환
    return [''.join(i) for i in tmp]