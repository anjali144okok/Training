contact={}
def addcontact():
    name= input("Enter your name")
    if name in contact:
        print(f"Contact already exists{name}")
        return
    else:
        mobile= input("Enter your mobile no")
        email=input("Enter your email-id")
        contact[name]={'mobile':mobile,'email':email}
    def viewallcontact():
        for k,v in contact.items():
            print(f"{k}\t {v['mobile']}\t{v['email']}")
    def updatecontact():
        name=input("Enter the name to update")
        if name not in contact:
            print(f"Contact does not exist{name}")
            return
        else:
            mobile= input("Enter your new mobile no")
            email=input("Enter your new email-id")
            contact[name]={'mobile':mobile,'email':email}        

    while True:
        print("Enter your choice")
        print("1.Add Contact\n2 View all contacts\n3.Update Contact\n4.Exit")
        print("3.Update Contact")
        print("4.Exit")
        choice=int(input())
        if choice==1:
            addcontact()
        elif choice==2:
            viewallcontact()
        elif choice==3:
            updatecontact()
        elif choice==4:
            break
        else:
            print("Invalid choice")       