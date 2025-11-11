while True:    
    chislo1= int(input("Введите первое число"))
    chislo2= int(input("Введите первое число"))
    rez = input("Выберите операцию(+ или -):")
    if rez == "+":
        print("Результат операции = ", chislo1 + chislo2)
    elif rez == "-":
        print("Результат операции = ", chislo1 - chislo2)
    
    
    if "y" == input('''Конец работы? (да - "y", нет - любой символ):'''):
        break
