import csv
import os

FILENAME = "ro'yhatlar.csv"
# Qonaqlardi dizimnen o'tkiziw
def add_guest():
    name = input("Qonaqtin' ani familiyasin kiritin': ")
    room = input("Qaysi xanani band qilasiz: ")
    guest = {
        "name" : name,m
        "room" : room
    }
    with open(FILENAME, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([name, room])
    print(f"{name}, {room}, tabisli turde dizimnen o'tkerildi!\n")

def show_guests():
    if not os.path.exists(FILENAME):
        print("Baza fayli jaratilmag'an!")
        return
    with open(FILENAME, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        if not reader:
            print("Fayda maluwmatlar saqlanbag'an maluwmatlardi kiritin!")
            return
        for i, guest in enumerate(reader, start=1):
            print(f"{i}, Qonaqtin' ati familiyasi: {guest[0]}, xanasi: {guest[1]}")

def delete_guests():
    if not os.path.exists(FILENAME):
        print("Baza fayli jaratilmag'an!")
        return
    with open(FILENAME,mode='r', newline='', encoding='utf-8') as file:
        guests = list(csv.reader(file))
        if not guests:
            print("Fayda maluwmatlar saqlanbag'an maluwmatlardi kiritin!")
            return
        for i, guest in enumerate(guests, start=1):
            print(f"{i}, ati familiyasi: {guest[0]}, xanasi: {guest[1]}")
        try:
            index = int(input("Jaylasiw tartib nomerin kiritin': "))
            delete = guests.pop(index - 1)
            print(f"{delete}, o'shirildi!")
            with open(FILENAME, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(guests)
        except(ValueError, IndexError):
            print("Qandaydir qa'telik juz berdi ja'ne bir marte urinib ko'rin'!")
def main():
    while True:
        print("-----------------Hotel dizimi-----------------")
        print("1. Qonaqlardi qosiw")
        print("2. Qosilg'an qonaqlarni ko'riw")
        print("3. Qosilg'an qonaqlarno o'shiriw")
        print("4. shig'ip ketiw")

        saylaw = input("Tan'lawlardi kiritin' (1-4): ")

        if saylaw == "1":
            add_guest()
        elif saylaw == "2":
            show_guests()
        elif saylaw == "3":
            delete_guests()
        elif saylaw == "4":
            print("Dasturde shig'ajaqsiz!")
            break
        else:
            print("Qane kiritin'iz qaytan urinib ko'rin'")
if __name__ == '__main__':
    main()