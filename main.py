from shop.list_products import products_list
from shop.cart import dell_products,buy_products,cart_list
import time
while True:
    time.sleep(1)
    print(f'Выберите товар: {products_list}')
    time.sleep(1)
    print("Выберите из предложенных функций, нужную вам.")
    time.sleep(1)
    print("Чтобы положить товар в корзину напишите цифру 1")
    time.sleep(1)
    print("Чтобы убрать товар из корзины напишите цифру 2")
    time.sleep(1)
    print("Чтобы посмотреть корзину напишите цифру 3")
    time.sleep(1)
    choise=int(input())
    time.sleep(1)
    if choise==1:
        buy_products()
    elif choise==2:
        dell_products
    elif choise==3:
        print(cart_list)
    else:
        print("Напишите цифру функцию которой вы хотите совершить.")
