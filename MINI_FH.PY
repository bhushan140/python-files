#log file navigation
#create a log fiel

with open('logfile.txt','w') as log:
    log.write("log 1: system started\n")
    log.write('log 2: user logged in\n')
    log.write("log 3: file accessed\n")
    log.write("log 4: error occurred\n")
    log.write("log 5: system shutdown\n")

with open('logfile.txt','r') as log:
    print('intial position:',log.tell())

    print('first read:',log.read(15))
    print('position after read:', log.tell())

    log.seek(30)
    print('poxition after seeks:',log.tell())
    print('read from position 30:',log.read(20))
    
    log.seek(0,2)
    print('final position (end):',log.tell())

