biodata={"Haris" : "Male",
         "Izzah" : "Female"}
info=("Bank: Lober Bank", "Branch Code:LB12345")
services={5555, "Lober Net"}
d={}

search=input('What do you want to search: ')
if search == 'update transactions'.lower():
    trans=[]
    
    for i in range (1,4):
        a=int(input("Enter Amount: ")).lower()
        b=(input('Withdraw or Deposit: ')).lower()
        trans.append([a,b])
    print(trans)

    
    
elif search== 'New Account'.lower():
    a=input('Enter Name: ').lower()
    b=int(input('Enter Age: '))
    balance=int(input('Enter Starting Balance: '))
    d.update({"Name": a, 'Age': b, 'Balance': balance})
    print(d)
elif search== 'Information'.lower():
    print(info)
elif search == 'Services'.lower():
    print(services)
elif search == "Biodata".lower() or search =="Biodata".capitalize():
    name=input('Enter Name: ').lower()
    if name == 'haris' or name== 'izzah':
        pin=int(input('Enter PIN: '))
        if pin == 1234:
            print(f"Access Granted {biodata}")
        else:
            print('Pasword is wrong...')
    else:
            print("Access Denied")







    
        

    















