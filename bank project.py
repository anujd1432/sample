from pathlib import Path
import json
import random
import string
class Bank:
    database='database.json'
    data=[]

    try:
        if Path(database).exists():
            with open(database) as fs:
                data=json.loads(fs.read())
        else:
            print("sorry we are facing some issue")

    except Exception as err:
        print(f"an error occured as {err}")
        
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))       ##dumps- change karne ke liye
    
    @staticmethod
    def __accountno():
        alpha=random.choices(string.ascii_letters,k=5)
        digits=random.choices(string.digits,k=4)
        id=alpha+digits
        random.shuffle(id)
        return "".join(id)      ##convert list into sting .join use
    

    def createaccount(self):
        d={
            "name":input("please tell your name:"),
            "email":input("please tell your mail:"),

            "phone no.":int(input("please tell your phone num:")),
            "pin":int(input("please tell your pin(4 digit)")),
            "account no":Bank.__accountno(),
            'balance':0
            }
        print(f"please note down your account num :{d['account no']}")
        if len(str(d['pin']))!=4:
            print("please reviw your pin")
        elif len(str(d["phone no."]))!=10:
            print("plese reviw your num. ")
        else:
            Bank.data.append(d)
            Bank.__update()
            print("account create successfully")
    
    def deposite_money(self):
        accNo=input("teell your account num:")
        pin=int(input("tell your pin:"))
        user_data = [i for i in Bank.data if i['account no'] == accNo and i["pin"] == pin]
        
        if not user_data:
            print("user not found")
        else:
            amount=int(input("enter amount to be deposite:"))
            if amount <=0:
                print("invalid amount")
            elif amount>10000:
                print("greater than 10000")
            else:
                user_data[0]['balance']+=amount
                Bank.__update()
                print("amounted credited")
    
    def withdraw_money(self):
        accNo=input("teell your account num:")
        pin=int(input("tell your pin:"))
        user_data = [i for i in Bank.data if i['account no'] == accNo and i["pin"] == pin]
        
        if not user_data:
            print("user not found")
            
        else:
            amount=int(input("enter amount to be deposite:"))
            if amount <=0:
                print("invalid amount")
            elif amount>10000:
                print("greater than 10000")
            else:
                if user_data[0]['balance']<amount:
                    print("insufficient amount")
                else:
                    user_data[0]['balance']-=amount
                Bank.__update()
                print("amounted debited")

    def details(self):
        accNo=input("teell your account num:")
        pin=int(input("tell your pin:"))
        user_data = [i for i in Bank.data if i['account no'] == accNo and i["pin"] == pin]
        if not user_data:
            print("user not found")
        else:
            for i in user_data[0]:
                print(i,user_data[0][i])

    def update_details(self):
        accNo=input("teell your account num:")
        pin=int(input("tell your pin:"))
        user_data = [i for i in Bank.data if i['account no'] == accNo and i["pin"] == pin]
        if not user_data:
            print("user not found")
        else:
            print("you can not change account num")
            print("now update your details and skip it if you don't want to update")
            new_data={
                'name':input("enter your new name:"),
                'email':input("enter your new email:"),
                'phone no.':(input("enter your new phone no.:")),
                'pin':(input("enter new pin:"))
            }
            
            #handle the skipped values
            for i in new_data:
                if new_data[i]=="":
                    new_data[i]=user_data[0][i]
            print(new_data)
            new_data['account no']=user_data[0]["account no"]
            new_data['balance']=user_data[0]["balance"]
            #we have t update new data to databas
            for i in user_data[0]:
                if user_data[0][i]==new_data[i]:
                    continue
                else:
                    if new_data[i].isnumeric():
                        user_data[0][i]=int(new_data[i])
                    else:
                        user_data[0][i]=new_data[i]
            Bank.__update()
            print("data updated")
    
    def delete_user(self):
        accNo=input("teell your account num:")
        pin=int(input("tell your pin:"))
        user_data = [i for i in Bank.data if i['account no'] == accNo and i["pin"] == pin]
        if not user_data:
            print("user not fount")
        else:
            for i in Bank.data:
                if i ['account no']==accNo and i['pin']==pin:
                    Bank.data.remove(i)
            Bank.__update()
            print("account delete")


user=Bank()
print("press 1 for creating an account")
print("press 2 to depositing money")
print("press 3 to withdraw money")
print("press 4 for details")
print("press 5 for updatig the details")
print("press 6 for deleting the account")

check=int(input("tell your choice:-"))
if check==1:
    user.createaccount()

if check==2:
    user.deposite_money()

if check==3:
    user.withdraw_money()

if check==4:
    user.details()

if check==5:
    user.update_details()

if check==6:
    user.delete_user()