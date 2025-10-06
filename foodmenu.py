def foodmenu():
    print('please select desired operation')
    print('1. enter number')
    print('2. enter string')
    print('3. quit')
foodmenu()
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
