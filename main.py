listToSort = []

n = 5
print("Введите ", n, " чисел для сортировки")

for i in range(n):
    listToSort.append(int(input()))

listToSort.sort()

print("Отсортированный список")
print(listToSort)