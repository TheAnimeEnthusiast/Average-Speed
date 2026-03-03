#Three cyclists are riding at the speed of 10,20,30 km/h. find the average and compare which cyclist is riding slower than the average speed?

speed1 = float(input("What is the speed of the first cyclist?"))

speed2 = float(input("What is the speed of the second cyclist?"))

speed3 = float(input("What is the speed of the third cyclist?"))

meanSpeed = (speed1 + speed2 + speed3)/3

if speed1 < meanSpeed:

    print("The first cyclist is slower than the mean!")

elif speed2 < meanSpeed:

    print("The second cycler is slower than the mean!")

elif speed3 < meanSpeed:

    print("The third cycler is slower than the mean!")

elif speed1 > meanSpeed:

    print("The first cycler is faster than the mean!")

elif speed2 > meanSpeed:

    print("The second cycler is faster than the mean!")
    
else:

    print("The third cycler is faster than the mean!")