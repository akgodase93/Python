#Loop control statements
#Python provides three important loop control statements:
#1. break
#2. continue
#3. pass

#1. break --> The break statement immediately terminates the loop.

print("\n1. The 'break' statement")
for i in range(1, 6):

    if i == 3:
        break

    print(i)

#2. continue --> The continue statement skips the current iteration and moves to the next iteration.
print("\n2. The 'continue' statement")
for i in range(1, 6):

    if i == 3:
        continue

    print(i)   

#3. pass --> The pass statement does nothing. It is used as a placeholder when you haven't implemented the logic yet.
print("\n3. The 'pass' statement")

for i in range(1,6):
    if i==3:
        pass
    print(i)
