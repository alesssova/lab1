# получаем строку 
raw = input("Введите числа через пробел: ")
tokens = raw.split()

#проверка на пустой ввод
if not tokens:
    print("Ошибка: список пуст.")
else:
    freq = {}
    error_flag = False

    for token in tokens:
        try:
            num = float(token)
            #Преобразуем в int, если число целое
            if num.is_integer():
                num = int(num)
        except ValueError:
            print(f"Ошибка: '{token}' не является числом.")
            error_flag = True
            break  #прерываем цикл, т.к. ввод некорректен
        
        #подсчет повторов
        freq[num] = freq.get(num, 0) + 1

    #вывод результата если не было ошибок
    if not error_flag and freq:
        print("\nРезультат:")
        for num in sorted(freq.keys()):
            print(f"Число {num} встречается {freq[num]} раз(а)")