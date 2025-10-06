# function to handle numbers
def numberhandler(num_list):
  # capture or get input from the user
    num=int(input ('enter number'))
    # append to list
    num_list.append(num)

def menu(): 
    # responsible 4 getting the menu to the user   
    print('please select desired operation')
    print('1. enter number')
    print('2. enter string')
    print('3. quit')

def main():
    # responsible 4 everything. show menu to user
    menu()
    # initialise num_list variable
    num_list=[]
    while True:
        userchoice= input('enter choice')
        if userchoice =='1':
              numberhandler(num_list)
        else:
            break
    print(num_list)
main()          
              
