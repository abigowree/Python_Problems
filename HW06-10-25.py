# 1)
def print_numbers(a,b):
    for i in range (a,b+1):
        print(i)
print_numbers(1, 5)
print_numbers(3, 8)
print_numbers(10, 12)
# 2)
def print_reverse(a,b):
    for i in range(b,a-1,-1):
        print(i)
print_reverse(5,10)
print_reverse(1,7)
print_reverse(15,20)
# 3)
def print_even(a,b):
    for i in range(a,b+1):
        if i%2==0:
             print(i)
print_even(1, 10)
print_even(4, 12)
print_even(7, 15)
# 4)
def print_divisible(a,b,n):
    for i in range(a,b+1):
        if i%n==0:
            print(i)
print_divisible(1, 20, 3)
print_divisible(10, 30, 5)
print_divisible(5, 25, 7)
# 5)
def print_odd_reverse(a,b):
    for i in range(b,a-1,-1):
        if i%2!=0:
            print(i)
print_odd_reverse(1, 10)
print_odd_reverse(5, 15)
print_odd_reverse(10, 20)
# 6)
def count_odd(a, b):
    count=0
    for i in range(a,b+1):
        if i%2!=0:
            count+=1
    print(count)
count_odd(1, 10)
count_odd(5, 20)
count_odd(10, 15)
# 7)
def count_divisible(a, b, n):
    count=0
    for i in range(a,b+1):
        if i%n==0:
            count+=1
    print(count)
count_divisible(1, 10, 2)
count_divisible(5, 25, 3)
count_divisible(10, 50, 5)
# 8)
def sum_range(a, b):
    sum=0
    for i in range(a,b+1):
        sum+=i
    print(sum)
sum_range(1, 5)
sum_range(3, 7)
sum_range(10, 12)
# 9)
def sum_to_n(n):
    sum=0
    for i in range(1,n+1):
        sum+=i
    print(sum)
sum_to_n(5)
sum_to_n(10)
sum_to_n(3)
# 10)
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)
factorial(5)
factorial(3)
factorial(7)
# 11)
def taxi_fare(distance):
    if distance>=10:
        fare=distance*15
        print(fare)
    elif distance>=20:
        fare=distance*12
        print(fare)
    elif distance>=30:
        fare=distance*10
        print(fare)
    else:
        print("Invalid Input")
taxi_fare(10)
taxi_fare(15)
taxi_fare(35)
# 12)
def total_reward(steps):
reward=(1000//steps)*5
bonus=(5000//steps)*20
print(reward+bonus)
total_reward(4000)
total_reward(6000)
total_reward(10000)
# 13)
def balloons_left(n):
    count=0
    for i in range(1,n+1):
        if i%4==0:
            count+=1
    print(n-count)
balloons_left(4)
balloons_left(10)
balloons_left(20)

# 14)
def total_savings(months):
    init_sav=100
    increase=50
    total=0
    for i in range(1,months+1):
        total+=init_sav
        init_sav+=increase
    print(total)
total_savings(3)
total_savings(6)
# 15)
def water_level(minutes):
    level=0
    for i in range(minutes):
        level+=7
        level-=3
        if level>100:
            level=100
        break
    print(level)
water_level(1)
water_level(10)
water_level(30)


