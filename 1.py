#E1
num1 = int(input("Enter a number: "))
if num1 % 2 == 0:
 print("Even")
else:
    print("Odd")

#E2
hours_worked = int(input("Enter hours worked: "))
pay_rate = int(input("Enter pay rate: "))
if hours_worked < 40:
    gross_pay = hours_worked * pay_rate
else:
    basic_pay = 40 * pay_rate
    over_time = hours_worked - 40
    over_time_pay = 1.5 * pay_rate * over_time
    gross_pay = basic_pay + over_time_pay
print(gross_pay)