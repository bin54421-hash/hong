#어떤 회사에서 리스트에 직원들의 월급을 저장하고 있다. 회사에서 일괄적으로 30%의 월급 인상을 하기로 하였다. 리스트의 모든 요소들을 30% 증가시키는 함수 modify()를 작성하고 테스트 해보자. 

list1 = [200, 250, 300, 280, 500]


def modify(salaries):

    for i in range(len(salaries)):
        salaries[i] = salaries[i] * 1.3
    return salaries

print(modify(list1))


