n = int(input("How many charges does the house bill have? "))
total = 0
for i in range(n):
    average = total/n
    print("averge of the house bill")
if average >= 12000:
    discount = average * 0.1
    print("averge is greater than 12000 apply discount 10%")
else :
    print("average is not greater then 12000 don't apply discount 10%")
