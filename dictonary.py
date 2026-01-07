employee={
    'empno' :789,
    'ename' : 'king',
    'job' : 'president',
    'sal' : 5090,
    'comm' : 3000

}
print(type(employee))
print(employee)
print(employee['empno'])
print(employee['comm'])
print(employee['ename'])
print(employee['job'])
print(employee['sal'])

employee_info={
    'employe1':{
    'empno' :789,
    'ename' : 'king',
    'job' : 'president',
    'sal' : 5090,
    'comm' : 3000
    },
    'employe2':{
    'empno' :784,
    'ename' : 'smith',
    'job' : 'engineer',
    'sal' : 50000,
    'comm' : 4000
    }
}
print(employee_info['employe1']['empno'])
print(employee_info['employe1']['ename'])

print(employee_info['employe2']['ename'])
print(employee_info['employe2']['job'])
print(employee_info['employe2']['sal'])
print(employee_info['employe2']['comm'])

print(employee_info['employe1']['job'])
print(employee_info['employe1']['sal'])
print(employee_info['employe1']['comm'])
print(employee_info)


cricket_players={
    'virat' : {
        'matchs' : 100,
        'runs' : 5000,
        'strick_rate' : 150,
        'play' : 'right hand batsman'
    },
    'bomra' : {
        'matchs' : 30,
         'wick' : 80,
         'econami' : 4.2,
         'play' : 'right hand paceser'

    }
}

print(cricket_players)
print(type(cricket_players))

print(cricket_players.items())
print(cricket_players['virat'].keys())
print(cricket_players['bomra'].keys())
print(cricket_players ['virat'].values() )
print(cricket_players ['bomra'].values())


 

print(cricket_players)

cricket_players['virat'] ['runs'] = 6000

print(cricket_players)

del cricket_players['abd'] ['play'] 


print(cricket_players)

#-------------------------------------------------------------#

#create and Acces

