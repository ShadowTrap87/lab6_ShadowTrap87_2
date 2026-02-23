"""
Program Name: Shopping Cart
Author: Kennett Aguilar-Zaldana
Purpose: Simulates a shopping cart system by using a dictionary to store the items
and amount. The user should be able to add items and their amount, view the cart, 
and checkout using a while loop.
Starter Code: None
Date: 02/21/26
"""

cart = {}

choice = ""

#Intro
print ("Welcome to the store!")
print ("Enter an item, or type 'view' to see your cart, or 'checkout' to finish.")


while choice != "checkout":

    #Adding Items
    choice = input("\nWhat would you like? ")

    #View Cart
    if choice == "view":
        if not cart:
            print ("Your cart is empty.")
        else:
            print ("-- YOUR CART --")
            for item in cart:
                print (item + ":", cart[item])
            print ("---------------")

    #Checkout
    elif choice == "checkout":
        print ("-- Final Cart --")
        if not cart:
            print ("Your cart is empty")
        else:
            for item in cart:
                print (item + ":", cart[item])
        print ("-----------------")
        print ("\n Thank you for shopping")

    #Item Quantity
    else:
        quantity = int(input("How many? "))
        if choice in cart:
            cart[choice] += quantity
        else:
            cart[choice] = quantity
        print (">", quantity, "x", choice, "added to cart.")