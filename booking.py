bookings={}
while True:
    print('----MENU----')
    print('(1)Add Booking')
    print('(2)Show Bookings')
    print('(3)Delete Booking')
    print('(4)Updating Booking')
    print('(5)Exit')

    choice=input('Choice a Number')

    if choice=='1':
        name=input('Enter Name')
        date=input('Enter Time')
        if date in bookings:
            print('Sorry It Is Taken ')
        else:
         bookings[date]=name

    elif choice=='2':
        if len(bookings) ==0:
            print('Sorry Empty')
        else:
          print(bookings)

    elif choice=='3':
        date=input('Enter The time')
        if date in bookings:
            bookings.pop(date)
        else:
            print('No Bookings in This Time')

    elif choice=='4':
      date=input('Enter The Time')
      new_name=input('Enter New Name')
      if date in bookings:
          bookings[date]=new_name
      else:
          print('No booking')


    elif choice=='5':
        print('Good Bye')
        break
    else:
        print('Wrong Choice')

