theatre = [["*","*"],["*","*"],
           ["*","*"]]
ticktAvi=True

totalSeats = 0

for rows in theatre:
        for seat in rows:
            totalSeats+=1




while(ticktAvi):
    print("available seats\n-----------------------------")
    print(theatre)
    seat_R=int(input("enter your row:  "))-1
    seat_N=int(input("enter your seat: "))-1
    currentSeat =  theatre[seat_R][seat_N]
    if(currentSeat != "-"):
        theatre[seat_R][seat_N] = "-"
    else:
        print("ticket was unavailable")
    bookedSeats = 0
    for rows in theatre:
        for seat in rows:
            if(seat=="-"):
                bookedSeats+=1
    if(bookedSeats==totalSeats): 
        print("tickets sold out")
        break    