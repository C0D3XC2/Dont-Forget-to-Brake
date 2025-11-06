#Constants
initialDistance = 10000
initialDeceleration = -1
brakeFluidValue = -0.06
decelerationChangePos = 15
initialVelocity = 500
minBrakeFluid = 0
maxBrakeFluid = 500
brakeFluidReserve = 1000

#Car Normal
def car():
    carDrawing = """
                ____________
               /            \\
      ________/              \\_______
     |___________________________|____|
___________|___|___________|___|___________________          
"""
    print (carDrawing, '\n')

#Car Crash
def carCrashed():
    carDrawingCrash = """
               _____________           _______
              /             \         |       |
     ________/               \_______ |       |
    |___________________________|____||       |
___________|___|___________|___|______|_______| 
"""
    print (carDrawingCrash, '\n')

#Game Mechanics
def runGame():
    distance = initialDistance
    velocity = initialVelocity
    deceleration = initialDeceleration
    fluidReserve = brakeFluidReserve
    print("=== DON'T FORGET TO BREAK! ===\n")
    while distance > 2:
        car()
        print (f"DISTANCE: {distance:.2f}m | VELOCITY: {velocity:.2f}m/s | DECELERATION: {deceleration:.2f}m/s² | FLUID RESERVE: {fluidReserve:.2f}L\n")
        brakeFLuidInput = input(f"Brake fluid usage {minBrakeFluid}-{maxBrakeFluid}L = ")
        print ('\n')
        try:
            if int(brakeFLuidInput) < minBrakeFluid:
                brakeFLuidInput = minBrakeFluid
                print (f"Brake fluid input is too low, input will be set to {minBrakeFluid}L.\n")
            elif int(brakeFLuidInput) > maxBrakeFluid:
                brakeFLuidInput = maxBrakeFluid
                print (f"Brake fluid input is too high, input will be set to {maxBrakeFluid}L.\n")
            else:
                brakeFLuidInput = int(brakeFLuidInput)
        except ValueError:
            brakeFLuidInput = 0
            print ("Invalid brake fluid input, input will be set to 0.\n")
        deceleration = deceleration + (brakeFLuidInput * brakeFluidValue)
        if deceleration < 0:
            deceleration = deceleration + decelerationChangePos
        if deceleration > 0:
            deceleration = initialDeceleration
        else:
            deceleration = deceleration
        velocity = velocity + deceleration
        if velocity < 0:
            velocity = 0
        else:
            pass
        distance = distance - velocity
        fluidReserve = fluidReserve - brakeFLuidInput
        if fluidReserve <= 0:
            print ("=== OUT OF FLUID! ===\n")
            if distance <=2 and velocity == 0:
                car()
                print (f"DISTANCE: {distance:.2f}m | VELOCITY: {velocity:.2f}m/s | DECELERATION: {deceleration:.2f}m/s² | FLUID RESERVE: {fluidReserve:.2f}L\n")
                print ("=== CAR BRAKED SUCCESSFULLY! ===\n")
                break
            elif distance <=2 and velocity > 2:
                carCrashed()
                print (f"DISTANCE: 0m | VELOCITY: {velocity:.2f}m/s | DECELERATION: {deceleration:.2f}m/s² | FLUID RESERVE: {fluidReserve:.2f}L\n")
                print ("=== CAR CRASHED! ===\n")
                break
            elif velocity == 0 and distance > 2:
                car()
                print (f"DISTANCE: {distance:.2f}m | VELOCITY: {velocity:.2f}m/s | DECELERATION: {deceleration:.2f}m/s² | FLUID RESERVE: {fluidReserve:.2f}L\n")
                print ("=== CAR IS TOO FAR AWAY! ===\n")
                break
        else:
            pass
        if distance >2 and velocity == 0:
            car()
            print (f"DISTANCE: {distance:.2f}m | VELOCITY: {velocity:.2f}m/s | DECELERATION: {deceleration:.2f}m/s² | FLUID RESERVE: {fluidReserve:.2f}L\n")
            print ("=== CAR IS TOO FAR AWAY! ===\n")
            break
        elif distance <=2 and velocity > 2:
            carCrashed()
            print (f"DISTANCE: 0m | VELOCITY: {velocity:.2f}m/s | DECELERATION: {deceleration:.2f}m/s² | FLUID RESERVE: {fluidReserve:.2f}L\n")
            print ("=== CAR CRASHED! ===\n")
            break
        else:
            continue
        
#Deceleration = initialDeceleration + (brakeFLuidInput(check data type and value 0-500) * brakeFluidValue)
#Deceleration<0 will increase over time until reaches 0
#Vel = velocity + deceleration
#Distance = distance - (Velocity)
#0 < Distance <= 2 & velocity == 0 --> win

if __name__ == "__main__":
    try:
        runGame()
    except KeyboardInterrupt:
        print ("\n Keyboard Interruption, Game Cancelled.\n")