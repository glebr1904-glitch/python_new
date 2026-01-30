import time
cart_list=[]
def buy_products():
    products=input("Напишите товар, который хотите добавить в корзину: ").lower()
    time.sleep(1)
    cart_list.append(products)
    print("Товар успещно добавлен.")
def dell_products():
    del_products=input("Напишите товар, который хотите удалить из корзины: ").lower()
    time.sleep(1)
    cart_list.remove(del_products)
    print("Товар успещно удален.")

    