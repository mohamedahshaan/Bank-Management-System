
### Initialize list store customer data-----------------------------------------------
choice=0
count=0
bacnos=[]
nics=[]
fnames=[]
lnames=[]
bdates=[]
paddresss=[]
pnos=[]
balances=[00.00,00.00,00.00,00.00,00.00,00.00]

### Function to Creat Menu--------------------------------------------------------------
max_customers=5
while True:
    print("                                ABC Bank       ")
    print("                         ----- Main Menu -----     ")
    print("1) Add a new customer")
    print("2) View details of a customer including their bank balance")
    print("3) View details of all customers with their bank balances")
    print("4) Deposit money to a given account")
    print("5) Withdraw money from a given account")
    print("6) Update customer details")
    print("7) Exit")
    choice=input("         Your Choice :-")           
    if choice not in ["1","2","3","4","5","6","7","8", "9"]:
        print(":- Invalid Choice, Please Enter 1 to 7. " )
        continue

### Function to add a new customer -----------------------------------------------------------
    if choice == "1":
        if count >= max_customers:
            print(":- Sorry,You Can't Create Account. Maximum Limit Of 5 Customers Is Reached.")
            print("-"*55)
            print("")
        else:
            print("                               ABC Bank       ")
            print("                      --- Add a New Customer ---     ")
            print("")
            while True:
                bano = input("Bank Account Number (10 Digit Number) - ")
                if not bano.isdigit() or len(bano) != 10:
                    print(":- Please Enter 10 Digits Bank Account Number")
                    continue
                if bano in bacnos:
                    print(":- This Bank Account Number is Already in Use.")
                    continue
                else:
                    break
            
            while True:
                nic = input("NIC (10 Digits) - ")
                if len(nic) != 10:
                    print(":- Please Enter 10 Digits Nic Number")
                    continue
                if nic in nics:
                    print(":- This Nic Number Customer is, Already in Our Bank Please Cheack Your Nic Number.")
                    continue
                else:
                    break
   
            while True:
                fname = input("First Name (10 Characters) - ")
                if len(fname) >= 11:
                    print(":- Please Use 10 Characters for firstName")
                    continue
                else:
                    break

            while True:
                lname = input("Last Name (10 Characters) - ")
                if len(lname) >= 11:
                    print(":- Please Use 10 Characters for LastName")
                    continue
                else:
                    break 
            bdate=input("Birth Date (YYYY/MM/DD) - ") 
            while True:
                paddress = input("Permanent Address - ")
                if len(paddress) >= 15:
                    print(":- Please Use Less than 15 Characters for Address")
                    continue
                else:
                    break 
            
            while True:
                pno = input("Phone Number (10 Digit Number) - ")
                if not pno.isdigit() or len(pno) != 10:
                    print(":- Please Enter a 10 Digits Phone Number")
                    continue
                else:
                    break 
            print("")
            submit = input("Do you want to save the account (Yes/No)?")
            if submit == "Yes":
                count =count + 1
                bacnos.append(bano)
                nics.append(nic)
                fnames.append(fname)
                lnames.append(lname)
                bdates.append(bdate)
                paddresss.append(paddress)
                pnos.append(pno)
                print(":- Your Account Creation Was Successful.")
                print("-"*55)
                print("")
            else:
                print(":- Your Account Creation Failed, try Again.")
                print("-"*55)
                print("")
### Function to view customer's details------------------------------------------------------------

    elif choice=="2":
        print("                                    ABC Bank       ")
        print("                        --- View Details Of a Customer ---     ")
        print("")
        if len(bacnos)==0:
            print(":- No Customers Joined in Bank")
            print("-"*55)
            print("")
        else:
            while True:
                bacno=input("Bank Account Number -")
                if not bacno.isdigit() or len(bacno) != 10:
                    print(":- Please Enter 10 Digits Bank Account Number")
                    continue
                else:
                    break
            

            if bacnos and bacno == bacnos[0]:            
                print("NIC -",nics[0])
                print("First Name -",fnames[0])
                print("Last Name -",lnames[0])
                print("Birth Date -",bdates[0])
                print("Permanent Address -",paddresss[0])
                print("Phone Number -",pnos[0])
                print("")
                submit=input("Do you want to view another account details (Yes/No)?")
                if submit == "Yes":
                    print(":- Choice No-2 and View another Account Details")
                    print("-"*55)
                    print("")
                else:
                    print(":- Choice Menu No (1-7) & Do Your Next Steps")
                    print("-"*55)
                    print("")

            elif bacnos and bacno == bacnos[1]:                  
                print("NIC -",nics[1])
                print("First Name -",fnames[1])
                print("Last Name -",lnames[1])
                print("Birth Date -",bdates[1])
                print("Permanent Address -",paddresss[1])
                print("Phone Number -",pnos[1])
                print("")
                submit=input("Do you want to view another account details (Yes/No)?")
                if submit == "Yes":
                    print(":- Choice No-2 and View another Account Details")
                    print("-"*55)
                    print("")
                else:
                    print(":- Choice Menu No (1-7) & Do Your Next Steps")
                    print("-"*55)
                    print("")
            elif bacnos and bacno == bacnos[2]:            
                print("NIC -",nics[2])
                print("First Name -",fnames[2])
                print("Last Name -",lnames[2])
                print("Birth Date -",bdates[2])
                print("Permanent Address -",paddresss[2])
                print("Phone Number -",pnos[2])
                print("")
                submit=(input("Do you want to view another account details (Yes/No)?"))
                if submit == "Yes":
                    print(":- Choice No-2 and View another Account Details")
                    print("-"*55)
                    print("")
                else:
                    print(":- Choice Menu No (1-7) & Do Your Next Steps")
                    print("-"*55)
                    print("")

            elif bacnos and bacno == bacnos[3]:         
                print("NIC -",nics[3])
                print("First Name -",fnames[3])
                print("Last Name -",lnames[3])
                print("Birth Date -",bdates[3])
                print("Permanent Address -",paddresss[3])
                print("Phone Number -",pnos[3])
                print("")
                submit=(input("Do you want to view another account details (Yes/No)?"))
                if submit == "Yes":
                    print(":- Choice No-2 and View another Account Details")
                    print("-"*55)
                    print("")
                else:
                    print(":- Choice Menu Number (1-7) & Do Your Next Steps")
                    print("-"*55)
                    print("")
            elif bacnos and bacno == bacnos[4]:      
                print("NIC -",nics[4])
                print("First Name -",fnames[4])
                print("Last Name -",lnames[4])
                print("Birth Date -",bdates[4])
                print("Permanent Address -",paddresss[4])
                print("Phone Number -",pnos[4])
                print("")
                submit=(input("Do you want to view another account details (Yes/No)?"))
                if submit == "Yes":
                    print(":- Choice No-2 and View another Account Details")
                    print("-"*55)
                    print("")
                else:
                    print(":- Choice Menu No (1-7) & Do Your Next Steps")
                    print("-"*55)
                    print("")
            else:
                print(":- This Customer Is Not In Our Bank" )
                print("-"*55)
                print("")
        
    


### Function to view all customers details-------------------------------------------------------------

    elif choice == "3":
        print("                                         ABC Bank       ")
        print("                         --- View Details Of All Customers ---     ")
        print("")
        if len(bacnos) == 0:
            print(":- No Customers Joined in Bank")
            print("-" * 55)
            print("")
        else:    # I learned This Part in GCE A/l Ict Syllabus***
            print("Bank Account Number | NIC        | First Name | Last Name | Birth Date | Permanent Address | Phone Number | Bank Balance")
            print("-" * 111)
            for i in range(len(bacnos)):
             print(f"{bacnos[i]:<20} | {nics[i]:<10} | {fnames[i]:<10} | {lnames[i]:<9} | {bdates[i]:<10} | {paddresss[i]:<18} | {pnos[i]:<11} | {balances[i]:<12}")  
            print("")
            submit = input("Do you want to update the account details (Yes/No)?")
            if submit == "Yes":
                print(":- Choice No-6 and update account details")
                print("-" * 55)
                print("")
            else:
                print(":- Choice Menu No (1-7) & Do Your Next Steps")
                print("-" * 55)
                print("")
          
### Function to deposit money into  customers account--------------------------------------------------
        
    elif choice=="4":
        print("                                        ABC Bank       ")
        print("                        --- Deposit Money to a Given Account ---     ")
        print("")
        if len(bacnos)==0:
            print(":- No Customers Joined in Bank")
            print("-"*55)
            print("")
        else:
            bacno=input("Bank Account Number -")
            if bacno == "":
                print(":- You Are Not Entered Account Number")
                print("-"*55)
                print("")
            else:
                if bacno in bacnos:
                    if bacnos and bacno == bacnos[0]: 
                        damount=int(input("Deposit Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            balances[0]=balances[0]+damount
                            #balances.append(damount)
                            print(":- Money has been Deposit Successfully.")
                            print("-"*55)
                            print("")
                        else:
                            print(":- Money has Not Deposit.")
                            print("-"*55)
                            print("")

                    elif bacnos and bacno == bacnos[1]: 
                        damount=int(input("Deposit Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            balances[1]=balances[1]+damount
                            #balances.append(damount)
                            print(":- Money has been Deposit Successfully.")
                            print("-"*55)
                            print("")
                        else:
                            print(":- Money has Not Deposit.")
                            print("-"*55)
                            print("")
        
                    elif bacnos and bacno == bacnos[2]: 
                        damount=int(input("Deposit Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            balances[2]=balances[2]+damount
                            #balances.append(damount)
                            print(":- Money has been Deposit Successfully.")
                            print("-"*55)
                            print("")
                        else:
                            print(":- Money has Not Deposit.")
                            print("-"*55)
                            print("")
            
                    elif bacnos and bacno == bacnos[3]: 
                        damount=int(input("Deposit Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            balances[3]=balances[3]+damount
                             #balances.append(damount)
                            print(":- Money has been Deposit Successfully.")
                            print("-"*55)
                            print("")
                        else:
                            print(":- Money has Not Deposit.")
                            print("-"*55)
                            print("")

                    elif bacnos and bacno == bacnos[4]: 
                        damount=int(input("Deposit Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            balances[4]=balances[4]+damount
                            #balances.append(damount)
                            print(":- Money has been Deposit Successfully.")
                            print("-"*55)
                            print("")
                        else:
                            print(":- Money has Not Deposit.")
                            print("-"*55)
                            print("")
                    else:
                        print(":- Your Bank Account No Is Wrong, Cheack and Try Again")
                        print("-"*55)
                        print("")
                else:
                    print(":- This Customer Not In Our Bank" )
                    print("-"*55)
                    print("")
                    

### Function to withdraw money from a customers account---------------------------------------------------   

    elif choice=="5":
        print("                                          ABC Bank       ")
        print("                         --- Withdraw Monay From a Given Account ---     ")
        print("")
        if len(bacnos)==0:
            print(":- No Customers Joined in Bank")
            print("-"*55)
            print("")
        else:
            bacno=input("Bank Account Number -")
            if bacno == "":
                print(":- You Are Not Entered Account Number")
                print("-"*55)
                print("")
            else:
                if bacno in bacnos:
                    if bacnos and bacno == bacnos[0]:
                        wamount=int(input("Withdraw Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            if wamount <= balances[0]:
                                balances[0]=balances[0]-wamount
                            #balances.append(wamount)
                                print(":- Money Withdrawn Successful.")
                                print("-"*55)
                                print("")
                            else:
                                print(":- Insufficient balance.")
                                print("-"*55)
                                print("")
                        else:
                            print(":- Money Withdraw Failed, Try Again")
                            print("-"*55)
                            print("")

                    elif bacnos and bacno == bacnos[1]:
                        wamount=int(input("Withdraw Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            if wamount <= balances[1]:
                                balances[1]=balances[1]-wamount
                            #balances.append(wamount)
                                print(":- Money Withdrawn Successful.")
                                print("-"*55)
                                print("")
                            else:
                                print(":- Insufficient balance.")
                                print("-"*55)
                                print("")
                        else:
                            print(":- Money Withdraw Failed, Try Again")
                            print("-"*55)
                            print("")
        
                    elif bacnos and bacno == bacnos[2]:
                        wamount=int(input("Withdraw Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            if wamount <= balances[2]:
                                balances[2]=balances[2]-wamount
                            #balances.append(wamount)
                                print(":- Money Withdrawn Successful.")
                                print("-"*55)
                                print("")
                            else:
                                print(":- Insufficient balance.")
                                print("-"*55)
                                print("")
                        else:
                            print(":- Money Withdraw Failed, Try Again")
                            print("-"*55)
                            print("")
            
                    elif bacnos and bacno == bacnos[3]:
                        wamount=int(input("Withdraw Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            if wamount <= balances[3]:
                                balances[3]=balances[0]-wamount
                            #balances.append(wamount)
                                print(":- Money Withdrawn Successful.")
                                print("-"*55)
                                print("")
                            else:
                                print(":- Insufficient balance.")
                                print("-"*55)
                                print("")
                        else:
                            print(":- Money Withdraw Failed, Try Again")
                            print("-"*55)
                            print("")

                    elif bacnos and bacno == bacnos[4]:
                        wamount=int(input("Withdraw Amount - "))
                        print("")
                        submit=input("Do You Want to Save (Yes/No)?")
                        if submit == "Yes":
                            if wamount <= balances[4]:
                                balances[4]=balances[4]-wamount
                            #balances.append(wamount)
                                print(":- Money Withdrawn Successful.")
                                print("-"*55)
                                print("")
                            else:
                                print(":- Insufficient balance.")
                                print("-"*55)
                                print("")
                        else:
                            print(":- Money Withdraw Failed, Try Again")
                            print("-"*55)
                            print("")
                    else:
                        print(":- Your Bank Account No Is Wrong, Cheack and Try Again")
                        print("-"*55)
                        print("")
                else:
                    print(":- This Customer Not In Our Bank" )
                    print("-"*55)
                    print("")
        
### Function to update a customer's details------------------------------------------------------------

    elif choice=="6":
        print("                                     ABC Bank       ")
        print("                         --- Update Customer Details ---     ")
        print("")
        if len(bacnos)==0:
            print(":- No Customers Joined in Bank")
            print("-"*55)
            print("")
        else:
            upbankno=input("Bank Account Number -")
            if upbankno in bacnos:
                print(":- This Bank Account No Customer, Is In Our Bank")
                if bacnos[0] and upbankno == bacnos[0]:
                    print("     *Enter Details For Update Your Account*  ")
                    while True:
                        upnic=input("Nic -")
                        if not upnic.isdigit() or len(upnic) != 10:
                            print(":- Please Enter 10 Digits Nic Number")
                            continue
                        else:
                            break
                    
                    while True:
                        upfname = input("First Name (10 Characters) - ")
                        if len(upfname) >= 11:
                            print(":- Please Use 10 Characters for firstName")
                            continue
                        else:
                            break
                    while True:
                        uplname = input("Last Name (10 Characters) - ")
                        if len(uplname) >= 11:
                            print(":- Please Use 10 Characters for lastName")
                            continue
                        else:
                            break
                    upbdate=input("Birth Date (YYYY/MM/DD) - ")
                    while True:
                        upaddres = input("Permanent Address (15 Characters) - ")
                        if len(upaddres) >= 15:
                            print(":- Please Use 15 Characters for firstName")
                            continue
                        else:
                            break

                    while True:
                        uppn = input("Phone Number (10 Digit Number) - ")
                        if not uppn.isdigit() or len(uppn) != 10:
                            print(":- Please Enter a 10 Digits Phone Number")
                            continue
                        else:
                            break 
                    print("")
                    submit=input("Do You Want to Save the New Details (Yes/No)?")
                    if submit == "Yes":
                        nics[0] = upnic
                        fnames[0] = upfname
                        lnames[0] = uplname
                        bdates[0] = upbdate
                        paddresss[0] = upaddres
                        pnos[0] = uppn
                        print(":- New Details updated successfully.")
                        print("-"*55)
                        print("")
                    else:
                        print(":- No Details Updated")
                        print("-"*55)
                        print("")

                elif bacnos[1] and upbankno == bacnos[1]:
                    print("     *Enter Details For Update Your Account*  ")
                    while True:
                        upnic=input("Nic -")
                        if len(nic) != 10:
                            print(":- Please Enter 10 Digits Nic Number")
                            continue
                        else:
                            break
                    
                    while True:
                        upfname = input("First Name (10 Characters) - ")
                        if len(upfname) >= 11:
                            print(":- Please Use 10 Characters for firstName")
                            continue
                        else:
                            break
                    while True:
                        uplname = input("Last Name (10 Characters) - ")
                        if len(uplname) >= 11:
                            print(":- Please Use 10 Characters for lastName")
                            continue
                        else:
                            break
                    upbdate=input("Birth Date (YYYY/MM/DD) - ")
                    while True:
                        upaddres = input("Permanent Address (15 Characters) - ")
                        if len(upaddres) >= 15:
                            print(":- Please Use 15 Characters for firstName")
                            continue
                        else:
                            break

                    while True:
                        uppn = input("Phone Number (10 Digit Number) - ")
                        if not uppn.isdigit() or len(uppn) != 10:
                            print(":- Please Enter a 10 Digits Phone Number")
                            continue
                        else:
                            break 
                    print("")
                    submit=input("Do You Want to Save the New Details (Yes/No)?")
                    if submit == "Yes":
                        nics[1] = upnic
                        fnames[1] = upfname
                        lnames[1] = uplname
                        bdates[1] = upbdate
                        paddresss[1] = upaddres
                        pnos[1] = uppn
                        print(":- New Details updated successfully.")
                        print("-"*55)
                        print("")
                    else:
                        print(":- No Details Updated")
                        print("-"*55)
                        print("")

                elif bacnos[2] and upbankno == bacnos[2]:
                    print("     *Enter Details For Update Your Account*  ")
                    while True:
                        upnic=input("Nic -")
                        if len(nic) != 10:
                            print(":- Please Enter 10 Digits Nic Number")
                            continue
                        else:
                            break
                    
                    while True:
                        upfname = input("First Name (10 Characters) - ")
                        if len(upfname) >= 11:
                            print(":- Please Use 10 Characters for firstName")
                            continue
                        else:
                            break
                    while True:
                        uplname = input("Last Name (10 Characters) - ")
                        if len(uplname) >= 11:
                            print(":- Please Use 10 Characters for lastName")
                            continue
                        else:
                            break
                    upbdate=input("Birth Date (YYYY/MM/DD) - ")
                    while True:
                        upaddres = input("Permanent Address (15 Characters) - ")
                        if len(upaddres) >= 15:
                            print(":- Please Use 15 Characters for firstName")
                            continue
                        else:
                            break

                    while True:
                        uppn = input("Phone Number (10 Digit Number) - ")
                        if not uppn.isdigit() or len(uppn) != 10:
                            print(":- Please Enter a 10 Digits Phone Number")
                            continue
                        else:
                            break 
                    print("")
                    submit=input("Do You Want to Save the New Details (Yes/No)?")
                    if submit == "Yes":
                        nics[2] = upnic
                        fnames[2] = upfname
                        lnames[2] = uplname
                        bdates[2] = upbdate
                        paddresss[2] = upaddres
                        pnos[2] = uppn
                        print(":- New Details updated successfully.")
                        print("-"*55)
                        print("")
                    else:
                        print(":- No Details Updated")
                        print("-"*55)
                        print("")
        
                elif bacnos[3] and upbankno == bacnos[3]:
                    print("     *Enter Details For Update Your Account*  ")
                    while True:
                        upnic=input("Nic -")
                        if len(nic) != 10:
                            print(":- Please Enter 10 Digits Nic Number")
                            continue
                        else:
                            break
                    
                    while True:
                        upfname = input("First Name (10 Characters) - ")
                        if len(upfname) >= 11:
                            print(":- Please Use 10 Characters for firstName")
                            continue
                        else:
                            break
                    while True:
                        uplname = input("Last Name (10 Characters) - ")
                        if len(uplname) >= 11:
                            print(":- Please Use 10 Characters for lastName")
                            continue
                        else:
                            break
                    input("Birth Date (YYYY/MM/DD) - ")
                    while True:
                        upaddres = input("Permanent Address (15 Characters) - ")
                        if len(upaddres) >= 15:
                            print(":- Please Use 15 Characters for firstName")
                            continue
                        else:
                            break

                    while True:
                        uppn = input("Phone Number (10 Digit Number) - ")
                        if not uppn.isdigit() or len(uppn) != 10:
                            print(":- Please Enter a 10 Digits Phone Number")
                            continue
                        else:
                            break 
                    print("")
                    submit=input("Do You Want to Save the New Details (Yes/No)?")
                    if submit == "Yes":
                        nics[3] = upnic
                        fnames[3] = upfname
                        lnames[3] = uplname
                        bdates[3] = upbdate
                        paddresss[3] = upaddres
                        pnos[3] = uppn
                        print(":- New Details updated successfully.")
                        print("-"*55)
                        print("")
                    else:
                        print(":- No Details Updated")
                        print("-"*55)
                        print("")

                elif bacnos[4] and upbankno == bacnos[4]:
                    print("     *Enter Details For Update Your Account*  ")
                    while True:
                        upnic=input("Nic -")
                        if len(nic) != 10:
                            print(":- Please Enter 10 Digits Nic Number")
                            continue
                        else:
                            break
                    
                    while True:
                        upfname = input("First Name (10 Characters) - ")
                        if len(upfname) >= 11:
                            print(":- Please Use 10 Characters for firstName")
                            continue
                        else:
                            break
                    while True:
                        uplname = input("Last Name (10 Characters) - ")
                        if len(uplname) >= 11:
                            print(":- Please Use 10 Characters for lastName")
                            continue
                        else:
                            break
                    upbdate=input("Birth Date (YYYY/MM/DD) - ")
                    while True:
                        upaddres = input("Permanent Address (15 Characters) - ")
                        if len(upaddres) >= 15:
                            print(":- Please Use 15 Characters for firstName")
                            continue
                        else:
                            break

                    while True:
                        uppn = input("Phone Number (10 Digit Number) - ")
                        if not uppn.isdigit() or len(uppn) != 10:
                            print(":- Please Enter a 10 Digits Phone Number")
                            continue
                        else:
                            break 
                    print("")
                    submit=input("Do You Want to Save the New Details (Yes/No)?")
                    if submit == "Yes":
                        nics[4] = upnic
                        fnames[4] = upfname
                        lnames[4] = uplname
                        bdates[4] = upbdate
                        paddresss[4] = upaddres
                        pnos[4] = uppn
                        print(":- New Details updated successfully.")
                        print("-"*55)
                        print("")
                    else:
                        print(":- No Details Updated")
                        print("-"*55)
                        print("")
                else:
                    print("")
            else:
                    print(":- This Customer Account No Is Wrong")
                    print("-"*55)
        

### Function to Exit With Bank System---------------------------------------------------------
    elif choice=="7":
        print("Thank You for Using ABC Bank...")
        break
    
    else:
        print(":- Invalid choice Please Select [1-7]   ")
        print("-"*55)
        print("")
