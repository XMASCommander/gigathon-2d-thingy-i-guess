import random
import time

while True:
    nazwa_wyprawy = input("Jaką Nazwę Wpiszesz Dla Swojej Wyprawy? Wpisz Ją Tutaj -> ")
    nazwa_gracza = input("Jaką Nazwę Wpiszesz Dla Swojej Postaci? Wpisz Ją Tutaj -> ")
    while True:    
        try:
            pozycja_startowa_x = int(input("W Jakiej Części chcesz się zespawnić? Wpisz ją Tutaj (-50x do 50x) -> "))
        
            if pozycja_startowa_x > 50 or pozycja_startowa_x < -50:
                print("JESTEŚ ZA GRANICĄ!!! Wpisz wartość od -50 do 50 (x) -> ")
                continue
            break
        except ValueError:
            print("Chyba wpisałeś ułamek lub litery... Musisz spróbować ponownie!")
    while True:    
        try:
            pozycja_startowa_y = int(input("W Jakiej Części chcesz się zespawnić? Wpisz ją Tutaj (-40y do 40y) -> "))
        
            if pozycja_startowa_y > 40 or pozycja_startowa_y < -40:
                print("JESTEŚ ZA GRANICĄ!!! Wpisz wartość od -40 do 40 (y) -> ")
                continue
            break
        except ValueError:
            print("Chyba wpisałeś ułamek lub litery... Musisz spróbować ponownie!")



    zapasy = 0
    max_zapasy = 0
    while True:
        print("Wybierz tryb:")
        print("E = Easy (200), max:300")
        print("Med = Medium (150), max:225")
        print("H = Hard (95), max: 180")
        print("I = Insane (66), max: 132")
        print("Merg = Merg (6), max: 69")
        tryb_zapasow = input("Wpisz swój tryb tutaj --> ")
        if tryb_zapasow == "E":
            zapasy = 200
            max_zapasy = 300
            break
        elif tryb_zapasow == "Med":
            zapasy = 150
            max_zapasy = 225
            break
        elif tryb_zapasow == "H":
            zapasy = 95
            max_zapasy = 180
            break
        elif tryb_zapasow == "I":
            zapasy = 66
            max_zapasy = 132
            break
        elif tryb_zapasow == "Merg":
            zapasy = 6 #normalnie to jest 1, ale dla balansu dałem jeszcze 5. musisz modlić się, że dostaniesz zdarzenie losowe które da zapasy
            max_zapasy = 69
            break
        else:
            print("Taki tryb nie istnieje, Spróbuj ponownie!")
            continue

    x = pozycja_startowa_x
    y = pozycja_startowa_y
    min_x = -50
    max_x = 50
    min_y = -40
    max_y = 40
    while True:
        cel_x = random.randint(min_x, max_x)
        cel_y = random.randint(min_y, max_y)

        if cel_x == x and cel_y == y:
            continue
        break
    print("Poczekaj 3 sekundy, aż zsumujemy twoje parametry.")
    time.sleep(3)

    kroki = 0
    wygrana = False
    wydarzenia = []
    gra_trwa = True
    przyczyna_zakonczenia = ""
    while gra_trwa:

        print(f"Twój max mapy w x to {min_x} do {max_x}, a w y to {min_y} do {max_y}.")
        print(f"Twój cel to {cel_x}x i {cel_y}y.")
        print(f"Jesteś teraz na {x}x i {y}y.")

        time.sleep(0.2)
        
        while True:
            ruch = input("Gdzie chcesz się przesunąć? w to w górę (+1y), a to w lewo (-1x), s to w dół (-1y) i d to w prawo (+1x). Wpisz tutaj -----> ")
            if ruch == "w":
                y+=1
                zapasy-=1
                kroki+=1
                break
            elif ruch == "a":
                x-=1
                zapasy-=1
                kroki+=1
                break
            elif ruch == "s":
                y-=1
                zapasy-=1
                kroki+=1
                break
            elif ruch == "d":
                x+=1
                zapasy-=1
                kroki+=1
                break
            else:
                print("UPS! Chyba coś nie tak było wpisane. Spróbuj jeszcze raz.")
                continue

        print("Zobaczmy, czy dostaniesz zdarzenie losowe! Poczekaj 400 milisekund, abyśmy skończyli losować.")
        time.sleep(0.4)

        randomized = random.randint(1,15)
        if randomized == 1:
            print("O NIE! Smilery z PM 6:06 zaatakowały ciebie! Tracisz 20 rzeczy z zapasów")
            zapasy -= 20
            wydarzenia.append(f"Smilery z pm 6:06 zaatakowały {nazwa_gracza} (-20 zapasów)")
        elif randomized == 2:
            print("O hej! Jamal z PM 6:06:06:606 ulecza ciebie! Dostajesz 15 zapasów")
            zapasy += 15
            wydarzenia.append(f"Jamal z PM 6:06:06:606 uleczył {nazwa_gracza} (+15 zapasów)")
        elif randomized == 3 and tryb_zapasow == "Merg":
            print("Poznajesz Merga! Dostajesz 25 zapasów! Gratulacje!")
            zapasy += 25
            wydarzenia.append(f"{nazwa_gracza} Poznał Merga (+25 zapasów)")
        elif randomized == 4 and tryb_zapasow == "Merg":
            print("O NIE! ASGORE Z UNDERTALE ATAKUJE TWOJĄ DUSZĘ! Tracisz 20 zapasów")
            zapasy -= 20
            wydarzenia.append(f"Asgore z UNDERTALE osłabił duszę {nazwa_gracza} (-20 zapasów)")

        if zapasy > max_zapasy:
            zapasy = max_zapasy
        
        if x == 0 and y == 0:
            tekst1 = f"{nazwa_gracza} Odwiedził Sam Środek Mapy"
            if tekst1 not in wydarzenia:
                wydarzenia.append(tekst1)
        
        if x == 50 and y == 40:
            tekst2 = f"{nazwa_gracza} Odwiedził Górny Prawy"
            if tekst2 not in wydarzenia:
                wydarzenia.append(tekst2)
        
        if x == -50 and y == 40:
            tekst3 = f"{nazwa_gracza} Odwiedził Górny Lewy Mapy"
            if tekst3 not in wydarzenia:
                wydarzenia.append(tekst3)

        if x == 50 and y == -40:
            tekst4 = f"{nazwa_gracza} Odwiedził Dolny Prawy Mapy"
            if tekst4 not in wydarzenia:
                wydarzenia.append(tekst4)
        
        if x == -50 and y == -40:
            tekst5 = f"{nazwa_gracza} Odwiedził Dolny Lewy Mapy"
            if tekst5 not in wydarzenia:
                wydarzenia.append(tekst5)

        if zapasy <= 0:
            print("Zginąłeś... Poczekaj aż zsumujemy twój raport końcowy.")
            zapasy = 0
            przyczyna_zakonczenia = "Wyczerpanie zapasów"
            wydarzenia.append(f"{nazwa_gracza} zginął od wyczerpania zapasów")
            gra_trwa = False
        
        if x > max_x or x < min_x:
            print("Wyszedłeś za granicę... Poczekaj aż zsumujemy twój raport końcowy.")
            przyczyna_zakonczenia = "Wyjście za granicę"
            wydarzenia.append(f"{nazwa_gracza} wyszedł za granicę")
            gra_trwa = False
        
        if y > max_y or y < min_y:
            print("Wyszedłeś za granicę... Poczekaj aż zsumujemy twój raport końcowy.")
            przyczyna_zakonczenia = "Wyjście za granicę"
            wydarzenia.append(f"{nazwa_gracza} wyszedł za granicę")
            gra_trwa = False
            
        
        if x == cel_x and y == cel_y:
            print("Dotarłeś do celu! Poczekaj aż zsumujemy twój raport końcowy.")
            wygrana = True
            przyczyna_zakonczenia = "Dotarcie do celu"
            wydarzenia.append(f"{nazwa_gracza} dotarł do celu")
            gra_trwa = False
        
        print("Wracamy na początek!")
        time.sleep(0.3)

    if zapasy < 0:
        zapasy = 0
    time.sleep(2)
    print("===============================================================")
    print("Oto twój raport końcowy z tej wyprawy.")
    print("===============================================================")
    time.sleep(2)
    print(f"Twoja Nazwa Postaci To {nazwa_gracza}.")
    time.sleep(1)
    print(f"Twoja nazwa wyprawy to {nazwa_wyprawy}.")
    time.sleep(1)
    print(f"Tryb Gry to {tryb_zapasow}.")
    time.sleep(1)
    print(f"Zostało ci {zapasy} Zapasów.")
    time.sleep(1)
    if wygrana:
        print(f"Widać, że wygrałeś/wygrałaś. Gratulacje!")
    else:
        print(f"Widać, że przegrałeś/przegrałaś. Szkoda...")
    time.sleep(1)
    print(f"Twój cel to {cel_x}x i {cel_y}y, a Byłeś/Byłaś na {x}x i {y}y.")
    time.sleep(1)
    print(f"Zrobiłeś/Zrobiłaś {kroki} Kroków.")
    time.sleep(1)
    print(f"Przyczyna zakończenia wyprawy: {przyczyna_zakonczenia}.")
    time.sleep(1)
    wynik = (zapasy + max(0, 100 - kroki))
    print(f"Twój wynik końcowy to {wynik} (zapasy + max(0, 100 - kroki)).")
    time.sleep(1)
    print("Najważniejsze rzeczy / wydarzenia z tej wyprawy:")
    for wydarzenie in wydarzenia:
        print("-", wydarzenie)
    time.sleep(6.5)
    while True:
        koniec = input("Czy chcesz zagrać jeszcze raz? Wpisz 'tak' jeżeli chcesz, wpisz 'nie' jeżeli nie chcesz. Wpisz tutaj ----> ")

        if koniec == "tak":
            break

        elif koniec == "nie":
            exit()

        else:
            print("Możesz tylko wpisać 'tak' lub 'nie'.")
    continue