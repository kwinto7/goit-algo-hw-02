import queue
import random
import time

requests = queue.Queue()
request_id = 1
def generate_request():
    global request_id
    new_request = f"Заявка №{request_id}"
    requests.put(new_request)
    print(f"Створено {new_request}")
    request_id += 1
def process_request():
    if not requests.empty():
        current_request = requests.get()
        print(f"Обробляється {current_request}")
        time.sleep(1) 
    else:
        print("Черга порожня, немає що обробляти")
def main():
    print("Система обробки заявок запущена. Натисніть Ctrl+C для виходу.")
    try:
        while True:
            if random.choice([True, False]):
                generate_request()
            else:
                process_request()

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nПрограма завершена користувачем.")

if __name__ == "__main__":
    main()