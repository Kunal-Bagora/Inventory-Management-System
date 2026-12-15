from pathlib import Path
import json

class Inventory:
    def __init__(self):
        self.database='inventory_data.json'
        self.data={}

        if Path(self.database).exists():
            with open(self.database,'r') as fs:
                content= fs.read().strip()
                if content:
                    self.data=json.loads(content)
                else:
                    self.data={}
        else:
            print("\nNo such file exist\n")

    
    def __update(self):
        with open(self.database,'w') as fs:
            json.dump(self.data,fs)   
    
    
    def __alert(self):
        low={}
        
        for item, quantity in self.data.items():
            if quantity <= 5:
                low[item]= quantity
        if low:
            print(f'\nLow stock Alert for {low}\n')
            

    @staticmethod
    def name(message):
        while True:
            try:
                name=input(message).lower().strip()
                if not name:
                    print("\nName can not be empty\n")
                else:    
                    return name
            except ValueError:
                print("\nInvalid Input\n")

    
    @staticmethod
    def quantity(message):
        while True:
            try:
                quantity=int(input(message))
                if quantity>0:
                    return quantity
                else:
                    print("\nQuantity should be greater than 0\n")
            except ValueError:
                print("\nInvalid Input\n")


    
    def add_item(self):
        msg_name="Enter item name: "
        msg_quantity="Enter quantity: "
        name=self.name(msg_name)
        quantity=self.quantity(msg_quantity)
        if name not in self.data:
            self.data[name]=quantity
            self.__update()
            print("\nItem added successfully\n")
        else:
            print("\nItem Already exist\n")
        self.__alert()

    def view(self):
        print("Press 1 to view whole inventory")
        print("Press 2 to view specific item")
        while True:
            try:
                res=int(input("What you want to do: "))
                if res in [1,2]:
                    if res==1:
                        for i , j in self.data.items():
                            print(f'{i.title()} -> {j}')
                    elif res==2:
                        msg_name="Enter Item Name: "
                        name=self.name(msg_name)
                        if name in self.data:
                            print(f'{name}:{self.data[name]}')
                        else:
                            print("\nNo such item exist\n")
                    self.__alert()
                    break
                else:
                    print("Invalid Input")
            except ValueError:
                print("Enter Valid Number")


    def update_quantity(self):
        msg_name="Enter item name to update: "
        msg_quantity="New Quantity: "
        name=self.name(msg_name)
        quantity=self.quantity(msg_quantity)
        if name in self.data:
            self.data[name]=quantity
            print("\nItem updated successfully\n")
        else:
            print("\nNo such item exist\n")
        
        self.__update()
        self.__alert()


    def delete(self):
        msg_name="Enter item name to delete: "
        name=self.name(msg_name)
        if name in self.data:
            del self.data[name]
            print("\nItem deleted successfully\n")
        else:
            print("\nNo such item exist\n")
        
        self.__update()
        self.__alert()

    def start(self):
        while True:
            print("Press 1 to Add Items")
            print("Press 2 to View Inventory")
            print("Press 3 to Update Quantity")
            print("Press 4 to Delete Item")
            print("Press 5 to Exit")
            try:
                res=int(input("What you want to do: "))
            except ValueError:
                print("\nEnter valid no.\n")
                continue

            if res==1:
                self.add_item()
            elif res==2:
                self.view()
            elif res==3:
                self.update_quantity()
            elif res==4:
                self.delete()
            elif res==5:
                print("Existing Inventory")
                break
            else:
                print("Invalid Choice")



user=Inventory()
user.start()