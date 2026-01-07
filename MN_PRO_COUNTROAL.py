#. Travel Mode Advisor

kilometer = eval(input('enter the distance to travel(km):'))
print(f'A adivse for {kilometer}km is:')
if kilometer < 2:
    print('walk')
elif 2<=kilometer<10:
    print('bike')
elif 10<=kilometer<100:
    print('car')
else:
    print('flight')

# Event Reminder Bot

day = eval(input('enter the day in the week: '))

if day == 'monday':
    print('team meeting')
elif day == 'wednesday':
    print('workout')    
elif day == 'saturday':
    print('groceries')
elif day == 'sunday':
    print('rest')
else :
    print('no events')

# Bill Splitter with Tip

bill = eval(input('enter the total bill ammount: '))
num = eval(input('enter the number of people: '))
tip = eval(input('enter the tip level(mediam/high/low): ')).lower()

if tip =='low':
    tip_persentage = 0.05
elif tip == 'medium':
    tip_persentage = 0.10
elif tip == 'high':
    tip_persentage = 0.15
else:
    print('unknown tip level. no tip applied')
    tip_persentage = 0

total_bill = bill + (bill*tip_persentage)
per_person = total_bill/num

print(f'each person should pay: {per_person}')

# Shopping Discount Calculator

per_bill = eval(input('enter the purchase amount: '))
if per_bill < 500:
    print('no discount')
elif 500<=per_bill <1000:
    discout = per_bill- (per_bill*0.05)
    print(f'the bill after discount: {discout}')
elif 1000<=per_bill<5000:
    discout = per_bill - (per_bill*0.10)
    print(f'the bill after discount: {discout}')
elif per_bill>= 5000:
    discout = per_bill - (per_bill*0.20)
    print(f'the bill after discount: {discout}')
print('thank you for shopping')

# Phone Unlock Simulato

pin = 1234
epin = eval(input('enter the pin: '))

if epin == pin:
    print('access granted')
else:
    print('try again+')
    
# Compass Direction Interpreter

angle = eval(input('enter the angle: '))

if 0<= angle <= 44 or 316 <= angle <= 360:
    print('north')
elif 45<=angle<= 134:
    print('east')
elif 135 <= angle <= 234:
    print('south')
elif 255 <= angle <= 315:
    print('west')
else:
    print('enter the correct angle')

#  Handwash Timer

sec = eval(input('enter the secound washed: '))
if sec < 10:
    print('to slow')
elif 10<=sec<=20:
    print('almost there')
elif sec>20:
    print('good hygiene')

# Travel Packing Advisor

destem = eval(input('enter the destination temperature:'))
if destem<10:
    print('pack warm clothes')
elif  10<=destem<25:
    print('pack light layers')
elif destem>=25:
    print('pack summer wear')

# Game Level Unlocker

score = eval(input('enter the score:'))

if score < 100:
    print('level 1')
elif 100<= score < 500:
    print('level 2')
elif 500<= score < 1000:
    print('level 3')
elif score>= 1000:
    print('level 4')

#  Health Risk Checker

age = eval(input('enter the your age:'))
smoke = eval(input('do you smoke (yes/no):'))

if age < 30 and smoke == 'no':
    print('low risk')
elif 30<= age <=59 or smoke =='yes':
    print('moderate risk')
elif age >= 60 and smoke == 'yes':
    print('high risk')

#  Digital Clock Greeting

chour = eval(input ('enter the current hour(0-23): '))
if 0<=chour<=5 :
    print('good night')
elif 6<=chour<=11:
    print('good morning')
elif 12<= chour<= 17:
    print('good afternoon')
elif 18<= chour<= 23:
    print('good evening')
else:
    print('enter the appropriat hour')

# Invoice Tax Calculator

price = eval(input('enter the price of iteam: '))
catg = eval(input('enter the category(food,electroincs,clothing): '))

if catg == 'food':
    price_tax = price + (price*0.05)
    print(f'price after tax:{price_tax}')
elif catg == 'electronics':
    price_tax = price + (price*0.18)
    print(f'price after tax:{price_tax}')
elif catg == 'clothing':
    price_tax = price + (price*0.12)
    print(f'price after tax:{price_tax}')
else:
    print('invaild category')

# Quiz Score Evaluator

scr = eval(input('enter the score our of 10: '))

if 0<= scr <=4:
    print('try again')
elif 5<= scr <= 7:
    print('good job')
elif 8<= scr <= 9:
    print('great work')
elif scr == 9:
    print('perfect')
else:
    print('invalid score')

# Travel Budget Advisor

budget = eval(input('enter your budget: '))

if budget < 5000:
    print('local trip')
elif 5000 <= budget <= 15000:
    print('domestic travel')
elif budget>=15000:
    print('internnational travel')

#  Grade to GPA Converter

grade = eval(input('enter your grade:'))
A = 4.0
B = 3.0
C = 2.0
D = 1.0
F = 0.0

if grade == 'A':
    print(f'your grade: {A}')
elif grade == 'B':
    print(f'your grade: {B}')
elif grade == 'C':
    print(f'your grade: {C}')
elif grade == 'D':
    print(f'your grade: {D}')
elif grade == 'F':
    print(f'your grade: {F}')
else:
    print('invalid grade')

# Seasonal Outfit Recommender

tem = eval(input('enter the temperature:'))

if tem < 10:
    print('wear a coat')
elif 10<= tem <= 20:
    print('wear a jacket')
elif tem>20:
    print('wear light clothes')

# Work Shift Scheduler

wday = eval(input('enter the day of week:'))

if wday in ('mon','tue','wed','thur','fri'):
    print('work shift: 9an - 5pm')
elif wday == 'sat':
    print('half day: 9am - 1pm')
elif wday == 'sun':
    print('day off')
else:
    print('invalid day')

#🧹 Room Cleaning Reminde

rname = eval(input('enter the room name: '))
if rname == 'kitchen':
    print('daily')
elif rname == 'bathroom':
    print('every 2 days')
elif rname == 'bedroom':
    print('weekly')
elif rname == 'living room':
    print('twice a week')
else:
    print('invalid room name')


