studentslist=[]
#function for adding student
def addStudent(studentslist):
    while True:
        stlistdict={}
        while True:
            name=input('Enter student name: ').strip()
            if name:
                break
            else:
                print('Please Enter your name.')
    
        Department=input('Enter Department name: ')
        while True:
      
            try:
               studentid=int(input('Enter student ID: '))
            except ValueError:
               print('Please Enter Number.')
               continue
            flag = False
            for student in studentslist:
                if studentid == student['Id']:
                    flag = True
            if flag:
                print('This id already exists!')
            else:
                break
        stlistdict['name']=name
        stlistdict['Id']=studentid
        stlistdict['Department']=Department
        studentslist.append(stlistdict)
        stoppoint=input('Do you want to stop?(press enter): ')
        if stoppoint=='':
            break
#function for showing student list
def showall(studentslist):
    if not studentslist:
        print('No students yet.')
        return
    for i in studentslist:
        print(f'Student Name: {i['name']}')
        print(f'Department: {i['Department']}')
        print(f'ID: {i['Id']}')
while True:
    print("1.Add Student")
    print("2.Show Student List")
    print("3.Exit")
    try:
        choice=int(input('Enter your choice(1/2/3): '))
    except ValueError:
        print('Please enter number.')
        continue
    if choice==1:
        addStudent(studentslist)
    elif choice==2:
        showall(studentslist)
    elif choice==3:
        break
    else:
        print('Please enter according to the menu number.')
