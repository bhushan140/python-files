#- Grade Evaluator

score = eval(input('enter the score(1-100):'))

if score< 40:
    print('fail')

elif score>=40 and score<60:
    print('pass')

elif score>=60 and score<85:
    print('marit')

elif score>=85:
    print('distinction')

#- Day of the Week

day = eval(input('enter the day number(1-7):'))

if day ==1:
    print('monday')
elif day == 2:
    print('tuesday')
elif day == 3:
    print('wednesday')
elif day == 4:
    print('thursday')
elif day == 5:
    print('friday')
elif day == 6:
    print('sutarday')
elif day ==7:
    print('sunday')
else:
    print('invalid day number')

#- Traffic Light Response

color = eval(input('enter the traffic light color(red, yellow, green):'))

if color == 'red':
    print('stop')
elif color == 'yellow':
    print('wait')
elif color == 'green':
    print('go')
else:
    print('unknown signal')    

#- Temperature Zone

temp = eval(input('enter the temperature:'))

if temp<0:
    print('freezing')
elif temp>= 0 and temp<15:
    print('cold')
elif temp>= 15 and temp < 30:
    print('warm')
elif temp>=30:
    print('hot')

#- Character Type Detector

char = eval(input('enter the char:'))

if char.isdigi:
    print('its digit')
elif char.isupper():
    print('its upper')
elif char.islower:
    print('its lower')
else:
    print('its special charecter')

#- BMI Category

bmi = eval(input('enter the bmi value:'))

if bmi<18.5:
    print('underweight')
elif bmi>=18.5 and bmi<= 24.9:
    print('normal')
elif bmi>=25 and bmi<=29.9:
    print('overweight')
elif bmi>=30:
    print('obese')

#- Season Identifier

mount = eval(input('enter the mounth number:'))

if mount == 12 or mount == 1 or mount == 2:
    print('winter')
elif mount > 2 and mount <=5:
    print('spring')
elif mount >=6 and mount <=8:
    print('summer')
elif mount >= 9 and mount <=11:
    print('autumn')
else:
    print('invalid mounth')

#- Password Strength Checker

password = (input('enter the password :'))

if len(password)<=6:
    print('password is sort')
elif password.isalpha():
    print('password is week')
elif password.isalnum():
    print('strong password')
else:
    print('very strong password')

#- Number Sign and Parity

numb = eval(input('enter the number:'))

if numb>0 and numb%2 == 0:
    print('positive and even')
elif numb<0 and numb%2 !=0:
    print('negitive and odd')
elif numb>0 and numb%2 !=0:
    print('positive and odd')
elif numb<0 and numb%2 == 0:
    print('negitive and even')
else:
    print('number is zero')

#- Mobile Battery Status

battery = eval(input('enter the battery persentage: '))

if battery < 10:
    print('critical')
elif battery >=10 and battery <30:
    print('low battery')
elif battery >= 30 and battery < 80:
    print('mediam')
elif battery >=80 and battery < 100:
    print ('battery almost full')
else:
    print('battery is full')

#- Online Order Status

ostatus = eval(input('enter the status: '))

if ostatus in ('pending','shipped','deliverd','cancelled'):
    if ostatus == 'pending':
        print('Your order is being processed')
    elif ostatus == 'shipped':
        print('your order is shipped')
    elif ostatus == 'deliverd':
        print ('your order is deliverd')
    elif ostatus == 'cancelled':
        print ('your order is cancelled')   

#- Login Attempt Feedback

attempt = eval(input('enter the number of attempt: '))

if attempt == 1:
    print('first warning')
elif attempt == 2:
    print('secount warning')
elif attempt >= 3:
    print('account lock')
else :
    print('no issues')

#- Movie Ticket Pricing

age = eval(input('enter the age:'))
child_price = 50
adult_price = 140
senior_price = 100

if age<5:
    print('free')
elif age >=5 and age<12:
    print(f'ticket price: {child_price}')
elif age >=12 and age < 50:
    print(f'ticket price: {adult_price}')
else:
    print(f'ticket price: {senior_price}')

#- App Notification Priority

ntype = eval(input('enter the notification type:'))
if ntype == 'alert':
    print('hige priority')
elif ntype == 'message':
    print ('medium priority')
elif ntype in ('update','promotion'):
    print ('least priority')

#- Speed Limit Checker

speed = eval(input('enter the speed: '))
if speed < 40:
    print('slow')
elif speed >40 and speed <= 80:
    print('safe speed')
elif speed > 80:
    print('over speed')

#- Smart Light Mode Selector

time = eval(input('enter the time in hr formate:'))
if 0 <= time <= 6 or 20 <= time <= 23:
    print ('night mood')
elif 7 <= time <= 18:
    print('day mood')
elif time == 19:
    print ('evening mood')

#- Fitness Tracker Step Goal

steps = eval(input('enter the steps: '))
if steps < 1000:
    print('goal not started')
elif 1000 <= steps <= 4999:
    print('on the way')
elif 5000 <= steps <= 9999:
    print ('goal reached')
elif steps>= 10000:
    print('exceeded goal')
else:
    print('no goal')














