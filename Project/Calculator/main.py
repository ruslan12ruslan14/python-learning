import function

while True:
    function.show_menu()
    try:
        command = int(input("> "))
        if 0 <= command <= 8:
            function.menu(command)
        elif command == 9:
            print("Вихід...")
            break
        else:
            print("Такої команди не існує")
    except ValueError:
        print("Такої команди не існує")