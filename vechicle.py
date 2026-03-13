vehicle = input("Enter vehicle type: ")

match vehicle:

    case "2wheeler":
        fuel = input("Enter fuel type: ")

        match fuel:
            case "petrol":
                print("Park your vehicle in P1 block")
            case "electric":
                print("Park your vehicle in E1 block")
            case _:
                print("Invalid fuel type")

    case "4wheeler":
        fuel = input("Enter fuel type: ")

        match fuel:
            case "petrol":
                print("Park your vehicle in P1 block")
            case "electric":
                print("Park your vehicle in E1 block")
            case "diesel":
                print("Park your vehicle in D1 block")
            case _:
                print("Invalid fuel type")

    case "bicycle":
        print("No fuel needed Park in cycle stand")

    case _:
        print("Invalid vehicle type")