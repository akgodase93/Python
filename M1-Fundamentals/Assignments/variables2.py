#Write a Python program that:
#1. Creates a variable source_transactions = 5000.
#2. Creates a variable target_transactions = 4980.
#3. Calculates the difference.
#4. Prints PASS if both counts match.
#5. Otherwise prints FAIL and the number of missing transactions.
#6. Updates target_transactions to 5000 and checks again.

source_transactions = 5000
target_transactions = 4980
difference = source_transactions - target_transactions

if difference == 0:
    print("PASS")
else:
    print("FAIL. Missing transactions:", difference)

target_transactions = 5000
difference = source_transactions - target_transactions

if difference == 0:
    print("PASS")
else:
    print("FAIL. Missing transactions:", difference)    