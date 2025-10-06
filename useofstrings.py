# write a program that prints a menu to user select desired option, enter sting,number,quit and according to user option, append their option to the list.
def usermenu():
    print('please select desired operation')
    print('1. enter number')
    print('2. enter string')
    print('3. quit')
#
# capture user option
# if user option is a number, add to list of numbers created  
# if user input is a string, add to string list
# if user input is quit, print out the string and number lists to show wat the user entered
# note: user should be able to continuosly interact with system unless they quit
usermenu()
def naomi():
    user = 1
    number_list=[]
    string_list=[]
    while user == 1:
        choose = input('enter option(1, 2, 3):')

        if choose == '1':
            num =int(input('enter a number  '))
            number_list.append(num)
        elif choose == '2':
            text = input('enter string')
            string_list.append(text)  
        elif choose =='3':
            print('enjoy ur weekend, bye bye')
            break
        else:
            print('invalid choice please select 1, 2, 3')
    print('this is ur list of numbers  ',number_list)
    print('this is ur list of strings  ',string_list)
naomi() 

# num handler
def numberhandler(number_list):
    num =int(input('enter a number  '))
    number_list.append(num)

def usermenu():
    print('please select desired operation')
    print('1. enter number')
    print('2. enter string')
    print('3. quit')
usermenu()
def naomi():
    user = 1
    number_list=[]
    string_list=[]
    while user == 1:
        choose = input('enter option(1, 2, 3):')

        if choose == '1':
            numberhandler(number_list)
        elif choose == '2':
            text = input('enter string')
            string_list.append(text)  
        elif choose =='3':
            print('enjoy ur weekend, bye bye')
            break
        else:
            print('invalid choice please select 1, 2, 3')
    print('this is ur list of numbers  ',number_list)
    print('this is ur list of strings  ',string_list)
naomi() 
