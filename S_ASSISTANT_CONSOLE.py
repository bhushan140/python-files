print('chose what to cheak')
print('1.battery level')
print('2.time of day')
print('3.notification type')
print('4.exit')

choise = eval(input('enter your choise:'))

if choise == 1:
    battery = eval(input('enter your battery persentage: '))
    if battery < 10:
        print('low battery')
    elif battery < 30:
        print('plug on charge')
    elif battery < 80:
        print('stable charge')
    elif battery <99:
        print('almot full')    
    else:
        print('full')
elif choise == 2:
    time = eval(input ('enter the current hour(0-23):'))
    if time < 7 or time >= 20:
        print('night mood')
    elif time == 19:
        print('evening')
    else:
        print('day')
elif choise == 3:
    nftype = eval(input('enter the notification type: '))
    if nftype == 'alert':
        print('high priority')
    elif nftype == 'message':
        print('medium priority')
    elif nftype in ('update','promotion'):
        print('least priority') 
    else:
        print('unknown notification type')    
elif choise == 4:
    print('goodbye')
else:
    print('invalid option try again')