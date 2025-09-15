listToSort = []

n = 5
print("Введите ", n, " чисел для сортировки")

for i in range(n):
    listToSort.append(int(input()))
while True:
    answer = input("Для сортировки по возрастанию введите \"возр\"\nдля сортировки по убыванию введите \"убыв\"\n")
    if answer == "возр":
        listToSort.sort()
        break
    elif answer == "убыв":
        listToSort.sort(reverse=True)
        break
    else:
        print("Попробуйте еще раз")

print("Отсортированный список")
print(listToSort)