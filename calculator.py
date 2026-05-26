# CALCULATOR TEST

# i need 4 modules
# add
# subtract
# multiply
# divide

checker = True
checker2 = True
checker3 = True


class class1():
#   functions
    def integer(self, x):
        while True:
            intNum1 = 0
            while checker3:
                #exponents
                if x == 5:
                    number1 = input("To what power?: ")
                    try:
                        number1 = int(number1)
                    except:
                        self.invalid1()
                        continue


                #square root
                elif x == 6:
                    number1 = input("What number would you like to square root?: ")
                    try: 
                        number1 = int(number1)
                        return number1

                    except:
                        self.invalid1()
                        continue



                #main functions        
                else:
                    number1 = input("What's your first number?: ")

                try:
                    intNum1 = int(number1)
                    if x == 4 and intNum1 == 0:
                        self.invalid2()
                        print(" ")
                        continue

                    elif x == 7 and intNum1 == 0:
                        self.invalid2()
                        print(" ")
                        continue    

                            
                except:
                    #raise for debugg instead of print
                    self.invalid1()
                    continue

                intNum2 = 0
                while checker2:
                    #exponent
                    if x == 5:
                        number2 = input(f"What number to the power of {intNum1}?: ")
                        try:
                            number2 = int(number2)
                            

                        except:
                            self.invalid1()
                            print(" ")
                            continue


                    #main function    
                    else:
                        number2 = input("What's your second number?: ")
                        
                    try:
                        intNum2 = int(number2)
                        #division
                        if x == 4 and intNum2 == 0:
                            self.invalid2()
                            print(" ")
                            continue

                        if x == 7 and intNum2 == 0:
                            self.invalid2()
                            print(" ")
                            continue

                    except:
                        self.invalid1()
                        continue
                                
                    return intNum1, intNum2

    def printOption(self):
        print("Choose a function:")
        print("[1] ADDITION")
        print("[2] SUBTRACTION")
        print("[3] MULTIPLICATION")
        print("[4] DIVISION")
        print("[5] EXPONENTIATION")
        print("[6] SQUARE ROOT")
        print("[7] MODULO (REMAINDER)")
        print("[8] EXIT")

    def invalid1(self):
        print("Invalid input, please try again!")

    def invalid2(self):
        print("Error! Not applicable! Don't use a 0!")

    def continueOption(self):
        option3 = input("would you like to continue? (Y/N) = ")
        return option3

    def exitMessage(self):
        print("Thank you for using the Calculator!")
        print("EXITING....")  
    
    def result(self, z):
        print(f"This is the : {z}")
        print(" ")

    def func(self, y):
        print(" ")

        #square root    
        if y == 6:
            intNum1 = self.integer(y)
            result = intNum1 ** 0.5
            self.result(result)

        #exit
        if y == 8:
            print("Thank you for using the Calculator!")
            print("EXITING....")

        else:
            intNum1, intNum2 = self.integer(y)
            print("CALCULATING.....")
            #addition
            if y == 1:
                result = intNum1 + intNum2
                self.result(result)

            #subtraction
            elif y == 2:
                result = intNum1 - intNum2
                self.result(result)

            #multiplication
            elif y == 3:
                result = intNum1 * intNum2
                self.result(result)

            #division    
            elif y == 4:
                result = intNum1 / intNum2
                self.result(result)

            #exponent
            elif y == 5:
                intNum3 = 1
                for x in range(intNum1):
                    intNum3 = intNum3 * intNum2 
                    if x == intNum1:
                        break
                result = intNum3
                self.result(result)

            #modulo    
            elif y == 7:
                result = intNum1 % intNum2
                self.result(result)
            

c1 = class1() 

#main

while checker:
    print(" ")
    print("CASUALS CALCULATOR!")
    option1 = input("would you like to use the calculator? (Y/N) = ")
    x1 = option1.upper()
    x1 = x1.strip()

    if x1 in ("Y", "N"):

        if x1 == "N":
            c1.exitMessage()
            checker = False

        elif x1 == "Y":
            while x1 == "Y":

                c1.printOption()
                option2 = input(": ")
                #num checker
                x2 = str.isdigit(option2)

                #if not True, repeat, if not False, continue to system
                if not x2:
                    c1.invalid1()
                    continue

                y = int(option2)

                #addition
                if y == 1:
                    c1.func(y)

                #subtraction
                elif y == 2:
                    c1.func(y)

                #multiplication
                elif y == 3:
                    c1.func(y)

                #division
                elif y == 4:
                    c1.func(y)

                #exponentiation
                elif y == 5:
                    c1.func(y)

                #square root
                elif y == 6:
                    c1.func(y)

                #remainder
                elif y == 7:
                    c1.func(y)

                #exit
                elif y == 8:
                    c1.func(y)
                    checker = False
                    break

                #invalid
                else:
                    c1.invalid1()
    else:
        c1.invalid1()
