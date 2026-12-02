pd=[
    [1001,'pen',100,10],
    [1002,'book',200,20],
    [1003,'glass',50,25],
    [1004,'eraser',200,10],    
]
def all():
    print('ProID     ProName    Qty   Price/unit')
    for n in pd:
        print( f'{n[0]:<12}{n[1]:<9}{n[2]:<6}{n[3]}')
print(all())

def select():
    id = int(input('Enter product id:'))
    for k in pd
        print('ProID     ProName    Qty   Price/unit')


def menu():
    print('1) display all product')
    print('2) Search Product by ID')
    print('3) Add product')
    print('4) Exit')
    x = input('Select operation by press 1-4:  ')
    return x


import os
n = 1
while n!='4':
    os.system("cls")
    n = menu()
    if n=='1':
        os.system("cls")
        all()
        input('Press any key...')
        

for pd in st:         #อาจจะยัง
    if pd[0] == pd_id:
        print('ProID : ',n[0])
        print('ProName : ',n[1])
        print('Qty : ',n[2])
        print('Price/unit : ',n[3])
        return pd
    
print('Product not found')