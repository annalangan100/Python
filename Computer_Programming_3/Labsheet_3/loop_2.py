i = 10
while i > 0:
   k = 2 + 2
   i = i // 2

# 0(log(n)) time complexity as i starts at n, inside the while loop k = 2 + 2 (constant time),
# then it cuts i in half, the loop stops when i becomes 0.
# So the loop reduces by half the number of iterations each time setting i half the previous iteration.
