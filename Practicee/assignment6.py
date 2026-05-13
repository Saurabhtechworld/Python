m = int (input("enter your number: "))
n = int (input("enter your number: "))

even_sum = 0
odd_sum = 0

for i in range(m, n + 1):
    if i % 2 == 0:
        even_sum += i
    else: 
        odd_sum += i

        print ("sum Of even number: ", even_sum)
        print("sum of odd number: ", odd_sum)