# 1. 관계 행렬 입력 기능
m = []
for _ in range(5):
    line = list(map(int, input().split()))
    m.append(line)

# 2. 동치 관계 판별 가능

# 반사관계
def is_reflexive(matrix):
    for i in range(5):
        if matrix[i][i] == 0:
            return False
    return True

# 대칭관계
def is_symmetric(matrix):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == 1:
                if matrix[j][i] == 0:
                    return False
    return True

# 추이관계
def is_transitive(matrix):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == 1:
                for k in range(5):
                    if matrix[j][k] == 1 and matrix[i][k] == 0:
                        return False
    return True

# 동치관계
def is_equivalence(matrix):
    if is_reflexive(matrix) and is_symmetric(matrix) and is_transitive(matrix):
        return True
    else:
        return False

# 3. 동치 관계일 경우 동치류 출력 가능
def equivalence_relation(matrix):   
    if is_equivalence(matrix):
        visited = [False] * 5
        classes = []

        for i in range(5):
            if not visited[i]:
                stack = [i]
                visited[i] = True
                cls = [i]

                while stack:
                    x = stack.pop()
                    for y in range(5):
                        if matrix[x][y] == 1 and not visited[y]:
                            visited[y] = True
                            stack.append(y)
                            cls.append(y)

                classes.append([x+1 for x in sorted(cls)])  

        print(classes)
        return True
    else:
        print("동치관계가 아니므로 동치류를 구할 수 없습니다.")
        return False
    
# 4. 폐포 구현 기능

# 반사 폐포
def reflex_closure(matrix):
    if is_reflexive(matrix):
        print("이미 반사관계 입니다.")
    else:
        old_matrix = list(map(list, matrix))
        for i in range(5):
            matrix[i][i] = 1
        print("반사폐포 전 :",old_matrix)
        print("반사폐포 후 :",matrix)

# 대칭 페포
def symmetric_closure(matrix):
    if is_symmetric(matrix):
        print("이미 대칭관계 입니다.")
    else:
        old_matrix = list(map(list, matrix))
        for i in range(5):
            for j in range(5):
                if matrix[i][j] == 1:
                    matrix[j][i] = 1
        print("대칭폐포 전 :",old_matrix)
        print("대칭폐포 후 :",matrix)

# 추이 폐포
def transitive_closure(matrix):
    if is_transitive(matrix):
        print("이미 추이관계입니다.")
    else:
        old_matrix = list(map(list, matrix))
        for k in range(5):
            for i in range(5):
                for j in range(5):
                    if matrix[i][k] == 1 and matrix[k][j] == 1:
                        matrix[i][j] = 1
        print("추이폐포 전:",old_matrix)
        print("추이폐포 후:",matrix)

print("반사관계 :",is_reflexive(m))
print("대칭관계 :",is_symmetric(m))
print("추이관계 :",is_transitive(m))
is_equivalence(m)
equivalence_relation(m)

reflex_closure(m)
symmetric_closure(m)
transitive_closure(m)

is_equivalence(m)
equivalence_relation(m)