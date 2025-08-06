import vehicle

vehicle_list = []

while True:
    user_input = input('Enter type, make, model : ')
    type, make, model  = user_input.split()
    model = int(model)

    # print(f'{make}, {model} and {type}')
    vtype_ = getattr(vehicle, type.capitalize())
    # type_(make, model)

    vh = vtype_(make, model)
    vehicle_list.append(vh)

    choice = input('Do you want to add more? ')

    if choice.lower() != 'y':
        break

for i in vehicle_list:
    i.start()
    i.stop()