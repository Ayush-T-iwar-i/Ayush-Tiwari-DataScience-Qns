########## Qns 1 solution 

# n = int(input("Enter a number: "))

# print("Multiples of 5 up to", n)

# for i in range(1, n + 1):
#     if i % 5 == 0:
#         print(i)

n = int(input("Enter a number: "))

print("Multiples of 5 up to", n)

for i in range(5, n + 1, 5):
    print(i)
