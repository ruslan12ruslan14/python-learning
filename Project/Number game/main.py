import function

while True:

    try:

        function.save_stats()
        function.show_menu()
        command = int(input("> "))

        if 0 <= command <= 3:
            function.menu(command)
        else:
            print("Такої команди не існує")
    except ValueError:
        print("Такої команди не існує")