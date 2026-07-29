def modify (list1):
    salary2 = []
    for i in list1:
        salary2.append(i * 1.3)
        return salary2

salary = [200, 250, 300, 280, 500]   
print("인상전", salary)
print("인상후", modify(salary))