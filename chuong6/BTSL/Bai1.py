BD={'hoai':'Jan 25', 'Nhi':'Sep 8','Ly':'Dec 28'}
while True:
    print('Enter a name: (blank to quit)')
    name=input()
    if name=='':
        break
    if name in BD:
        print(BD[name] + ' is the birthday of '+name)
    else:
        print('I do not have birthday information for '+ name)
        print('what is their birthday?')
        bday=input()
        BD[name]=bday
        print('Birthday database undated')