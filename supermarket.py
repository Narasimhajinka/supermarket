from datetime import datetime

name=input("enter your name:")
#lists  of item
lists='''
rice    rS 20/kg
sugar   rs 30/kg
salt    rs 20/kg
oil     rs 80/kg
panner  rs 110/kg
maggi   rs 50/kg
boost   rs 90/kg
colgate rs 85/each
'''
#decleration
price=0
pricelist=[]
totalprice=0
finalfinalprice=0
ilist=[]
qlist=[]
plist=[]

#rates for items
items={'rice':20,'sugar':30,'salt':20,'oil':80,'panner':110,'maggi':50,'boost':90,'colgate':85}
option=int(input("for list of items press 1:"))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("if you want to buy press 1 or 2 for exit:"))
    if inp1==2:
        break
    if inp1==1:
        item=input("enter your items:")
        quantity=int(input("enter quantity:"))
        if item in items.keys():
            price=quantity*(items[item])
            pricelist.append((item,quantity,items,price))
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("sorry you entered item is not avaliable")
    else:
        print("you entered wrong number")
    inp=input("can i bill the items yes or no:")
    if inp=='yes':
        pass
        if finalamount!=0:
            print(25*"=","narasimha supermarket",25*"=")
            print(28*" ","proddatur")
            print("Name:",name,30*" ","Date:",datetime.now())
            print(75*"-")
            print("sno",8*" ",'items',8*" ",'Quantity',3*" ",'price')
            for i in range(len(pricelist)):
                print(i+1,8*' ',5*' ',ilist[i],3*' ',qlist[i],8*" " ,plist[i])
            print(75*"-") 
            print(50*" ",'TotalAmount:','Rs',totalprice)
            print("gst amount",40*" ",'Rs',gst)
            print(75*"-")
            print(50*" ",'finalamount:','Rs',finalamount)   
            print(75*"-")
            print(20*" ","thanks for visiting")
            print(75*"-")
                
