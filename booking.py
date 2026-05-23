import time

bookings={}
while True:
    print('----MENU----')
    print('(1)Add Booking')
    print('(2)Show Bookings')
    print('(3)Delete Booking')
    print('(4)Updating Booking')
    print('(5)Show Specific Booking')
    print('(6)Exit')

    choice=input('Choice a Number: ')

    if choice=='1':
        name=input('Enter Name: ')
        date=input('Enter Time: ')
        if date in bookings:
            print('Sorry It Is Taken ')
            time.sleep(2)
        else:
         bookings[date]=name

    elif choice=='2':
        if len(bookings) ==0:
            print('Sorry Empty')
            time.sleep(2)
        else:
          print(bookings)
          time.sleep(2)

    elif choice=='3':
        date=input('Enter The time')
        if date in bookings:
            bookings.pop(date)
        else:
            print('No Bookings in This Time')
            time.sleep(2)

    elif choice=='4':
      date=input('Enter The Time')
      new_name=input('Enter New Name')
      if date in bookings:
          bookings[date]=new_name
      else:
          print('No booking')
          time.sleep(2)

    elif choice=='5':
        name1=input("Enter The Name: ")
        for tim,name in bookings.items():
            if name==name1:
                print(f'{name} has a booking at {tim}')
                time.sleep(2)
            else:
                print('No booking for this name')
                time.sleep(2)

    elif choice=='6':
        print('Good Bye')
        time.sleep(2)
        break
    else:
        print('Wrong Choice')
        time.sleep(2)
