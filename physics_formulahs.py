print('Formula a. Pressure = Force / Area                                  ,,,|(P= F/A)')
print('Formula b. Force = Mass x Acceleration                              ,,,|(F= ma)')
print('Formula c. Velocity= Displacement/Time                              ,,,|(V= d/t)')
print('Formula d. Final velocity= Acceleration x time + initial velocity   ,,,|(v= at + u)')
print('Formula e. Weight = Mass x Acceleration due to gravity              ,,,|(W= mg)')
selected_formula = input('\nWhat formula would you like to use?\n Enter a formula between a-e: ')
if selected_formula == 'a':
    Force = float(input('Enter the force: '))
    Area = float(input('Enter the area: '))
    print('Pressure = ' + str(Force  / Area) + 'N/m^2')
elif selected_formula == 'b':
    mass = float(input('Enter mass: '))
    acceleration = float(input('Enter the acceleration: '))
    print('Force = ' + str(mass * acceleration) + 'N')
elif selected_formula == 'c':
    displacement = float(input('Enter the displacement: '))
    time = float(input('Enter the time: '))
    print('Velocity = ' + str(displacement / time ) + 'm/s')
elif selected_formula == 'd':
    acceleration = float(input('Enter the acceleration: '))
    time = float(input('Enter the time '))
    initial_vel = float(input('Enter the initial velocity '))
    print('Final velocity = ' + str((acceleration * time) + initial_vel) + 'm/s')
elif selected_formula == 'e':
    mass = float(input('Enter the mass: '))
    acceleration = float(input('Enter the accelration: '))
    print('Weight = ' + str(mass * acceleration )+ 'N')
else:
    print('Invalid formula,,,  \np|name enter a formula between a and e')