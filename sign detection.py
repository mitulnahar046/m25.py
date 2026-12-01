input("XOR sign detection - n ^ m < 0 means diffrent signs. press Enter")
print(" 4 ^ 2 =", 4 ^ 2, " same sign means positive")
print(" 4 ^ -2 =", 4 ^ -2, " diffrent sign ,eans negetive")

n = int(input("ENter a number (try 5 or -3): "))
guess = input("Will " + str(n) + " ^ -8 will be positive or negetive? ")
input("XOR is negetive when signs differ. Press Enter ")
print(" ", n, "^ -8 =", n ^ -8, "your guess:", guess)
