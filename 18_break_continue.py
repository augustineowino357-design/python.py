
# Break and continue statements are used to control loop execution. break stops the loop while continue skips one iteration.
# This code demonstrates the use of the 'continue' statement in a for loop. When the loop variable i is equal to 3, the 'continue' statement is executed, which skips the rest of the code inside the loop for that iteration and moves on to the next iteration. As a result, the number 3 will not be printed in the output.
for i in range(1, 6):
    
    if i == 3:
        continue

    print(i)