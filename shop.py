from rich.console import Console
from rich.table import Table
from rich.table import box
from rich.pretty import pprint
import time
from rich.progress import track
from rich.panel import Panel
import rich
from random import *
import json
import os

for i in track(range(13), description = 'Загрузка...'):
    time.sleep(0.27)

def clear():
    print("\033[2J\033[3J\033[H", end="", flush=True)

def save_game(player):
    with open('game_save.json', 'w', encoding = 'utf-8') as file:
        json.dump(player, file, ensure_ascii = False, indent = 4)
def load_game():
    with open('game_save.json', 'r', encoding = 'utf-8') as file:
        player = json.load(file)
    return player

# лояльность от 30-60 - обычная, от 0-29 - низкая, от 61-100
ages = {'пожилой': [75, 100], 'взрослый': [30, 74], 'ребенок': [0, 29]}
status = {'Богатый': [90, 100],
          'Состоятельный': [0, 29],
          'Обычный': [30, 89],
          
}
predp = {'пожилой': ['Хлеб', 'Макароны', 'Яйца', 'Кофе'],
         'взрослый': ['Хлеб', 'Булочка', 'Яйца', 'Макароны', 'Рис', 'Консервы', 'Кофе'],
         'ребенок': ['Хлеб', 'Булочка', 'Яйца', 'Шоколад', 'Рис']
}
coff = {'Богатый': 1.35, 'Состоятельный': 1.15, 'Обычный': 1.05}
payment = 50
clients = []
shop_items = {
    1: 'Булочка',
    2: 'Хлеб',
    3: 'Макароны',
    4: 'Рис',
    5: 'Яйца',
    6: 'Шоколад',
    7: 'Консервы',
    8: 'Кофе'
}
base_price = {
            'Булочка': {'Закупка': 5, 'Цена': 10},
            'Хлеб': {'Закупка': 15, 'Цена': 25},
            'Макароны': {'Закупка': 25, 'Цена': 35},
            'Рис': {'Закупка': 30, 'Цена': 45},
            'Яйца': {'Закупка': 35, 'Цена': 50},
            'Шоколад': {'Закупка': 50, 'Цена': 75},
            'Консервы': {'Закупка': 60, 'Цена': 85},
            'Кофе': {'Закупка': 80, 'Цена': 120}
            }
is_open = True
levels_exp = {1: 30, 2: 60, 3: 100, 4: 150, 5: 220, 6: 100000}
player = {'cash': 150,
          'level': 1,
          'inventory': {},
          'max_shelves': 5,
          'exp': 0,
          'loyal': 50,
          'prices': {'Хлеб': 40, 'Молоко': 80, 'Яйца': 100, 'Мясо': 150},
          'day_end': False
}

def exp_add(player):
    player['exp'] += 10
    need_exp = levels_exp[player['level']]
    print(f'Ваш опыт: {player['exp']}/{need_exp}')
    if player['exp'] >= need_exp:
        player['exp'] -= need_exp
        player['level'] += 1
        print(f'Поздравляю! Ты повысил уровень. Твой уровень: {player['level']}')

def loyal_change(player, amount):
    player['loyal'] += amount
    if player['loyal'] > 100:
        player['loyal'] = 100
    elif player['loyal'] < 0:
        player['loyal'] = 0

def employyer(clients, player):
    clients.clear()
    if len(player['inventory']) == 0:
        print('Ваши полки пусты. Сходите на склад и купите что-нибудь!')
    elif is_open == False:
        print('Ваш магазин закрыт. Откройте его, прежде чем обслуживать клиентов.')
    else:
        if 0 <= player['loyal'] <= 29:
            count = randint(1, 2)
        elif 30 <= player['loyal'] <= 60:
            count = randint(1, 4)
        elif 61 <= player['loyal'] <= 100:
            count = randint(2, 5)
        print(f'Сейчас клиентов: {count}')
        print('')

        for i in range(count):
            if len(player['inventory']) == 0:
                print(f'Ваш инвентарь пуст. Всё выкупили-и-и-и...! Потеряно клиентов: {count - i}')
                break

            avaluable = []
            while len(avaluable) == 0:
                randomizer_stat = randint(0, 100)
                for key, (min_item, max_item) in status.items():
                    if min_item <= randomizer_stat <= max_item:
                        stat_res = key

                randomizer_age = randint(0, 100)
                for key, (min_item, max_item) in ages.items():
                    if min_item <= randomizer_age <= max_item:
                        age_res = key

                for i in player['inventory']:
                    if i in predp[age_res]:
                        avaluable.append(i)

                if len(avaluable) == 0:
                    loyal_change(player, -1)
                    print(stat_res, age_res, 'прошел мимо, ведь не нашел того, что ему нужно... 🚶🏻‍♂️')
                    time.sleep(1)

            product = choice(avaluable)
            clients.append({stat_res: age_res})
            print(f'Клиент {stat_res.lower()} {age_res} хочет купить {product.lower()}.')
            if base_price[product]['Цена'] * coff[stat_res] >= player['prices'][product]:
                time.sleep(1)
                print(stat_res, age_res,': Я могу купить это. Покупаю. ✅')
                loyal_change(player, 2)

                player['inventory'][product] -= 1
                player['cash'] += player['prices'][product]
                print(f'Вы успешно продали {product.lower()}, ваши деньги: {player['cash']}.')
                time.sleep(1)
                exp_add(player)
                if stat_res == 'Богатый': 
                    chance = randint(0, 100)
                    if chance <= 20:
                        tea = base_price[product]['Цена'] * 0.15
                        player['cash'] += tea
                        print(f'Вам оставили {tea} чаевых! 💵')
                print('')
                time.sleep(1)
                if player['inventory'][product] == 0:
                    del player['inventory'][product]
                    print(f'У вас закончился {product.lower()}, сходите и купите ещё!')
                    time.sleep(1)
            else:
                time.sleep(1)
                print(stat_res, age_res,': Я не куплю это, слишком дорого! Я бы купил за цену чуть поменьше... ❌')
                loyal_change(player, -6)
        print('Рабочий день на сегодня окончен. Идите спать, чтобы начать новый день.')
        time.sleep(2)
        player['day_end'] = True
        

def buying_items(shop_items, base_price, buy, player):
    if buy in shop_items:
        item = shop_items[buy]
        if player['max_shelves'] == sum(player['inventory'].values()):
            print('Вы не можете ничего купить - ваши полки переполнены! Идите и продайте товары с них!')
            time.sleep(1)
        elif player['cash'] >= base_price[item]['Закупка']:
            player['cash'] -= base_price[item]['Закупка']
      
            print(f'Вы успешно купили {item.lower()}.')
            if item not in player['inventory']:
                player['inventory'][item] = 1
                player['prices'][item] = base_price[item]['Цена']
            else:
                player['inventory'][item] += 1
            print('Ваш инвентарь:', player['inventory'], 'Ваши деньги: ', player['cash'])
            time.sleep(1)
    
        else:
            print('У вас недостаточно денег, Вам нужно заработать их! Вам нехватает: ',
                base_price[item]['Закупка'] - player['cash']) 
            time.sleep(1)

def change_prices(player):
    print('Ваш инвентарь: ', player['inventory'])
    for tovar, count in player['inventory'].items():
        print(tovar, ': Количество -', count,', Цена -', player['prices'][tovar])
        item = int(input('Изменить этот товар или идем дальше? 1. - Изменим. 2. - Идем дальше. '))
        if item == 1:
            print('Вы изменяете цену', tovar,', Текущая цена: ', player['prices'][tovar])
            change = int(input('Напишите любую цену, которую хотите установить. (числом, без лишних знаков.) '))
            player['prices'][tovar] = change
    clear()

if os.path.exists('game_save.json'):
    player = load_game()

main = int(input('Добро пожаловать в ваш магазин! \n 1. Зайдем в магазин. \n 2. Зайдем на склад за продуктами. \n 3. Сохранимся и выйдем. \n (Выберите цифру от одного до трех.) '))

while main != 3:
    if main == 1:
        if is_open == True:
            shop = int(input(f'Вы в своем магазине. \n 1. Поменять цены. \n 2. Закрыть магазин (сейчас доступен для клиентов). \n 3. Обслужить клиентов. \n 4. Выйти из магазина. \n 5. Пойти спать. \n На ваших полках сейчас: {player['inventory']} \n Ваш уровень: {player['level']} \n Ваша лояльность: {player['loyal']}; Введите: '))
        else:
            shop = int(input(f'Вы в своем магазине. \n 1. Поменять цены. \n 2. Открыть магазин (сейчас не доступен для клиентов). \n 3. Обслужить клиентов. \n 4. Выйти из магазина. \n 5. Пойти спать. \n На ваших полках сейчас: {player['inventory']} \n Ваш уровень: {player['level']} \n Ваша лояльность: {player['loyal']}; Введите: '))
        while shop != 4:
            if shop == 1:
                change_prices(player)
            elif shop == 2:
                if is_open == True:
                    is_open = False
                    print('Магазин теперь закрыт.')
                else:
                    is_open = True
                    print('Магазин теперь открыт.')
            elif shop == 3:
                if player['day_end'] == True:
                    print('Рабочий день на сегодня окончен. Идите спать, чтобы начать новый день.')
                    time.sleep(2)
                else:
                    employyer(clients, player)
            elif shop == 5:
                if player['day_end'] == False:
                    print('Еще не время спать! Куча клиентов впереди!')
                    time.sleep(2)
                else:
                    print('Время спатки...')
                    for i in track(range(13), description = 'Загрузка нового дня...'):
                        time.sleep(0.27)
                    print(f'С вас сняли плату за аренду: {payment} \n Начинается новый день! Теперь вы снова можете продать продуктов.')
                    player['cash'] -= payment
                    player['day_end'] = False
                time.sleep(1)
            if is_open == True:
                shop = int(input(f'Вы в своем магазине. \n 1. Поменять цены. \n 2. Закрыть магазин (сейчас доступен для клиентов). \n 3. Обслужить клиентов. \n 4. Выйти из магазина. \n 5. Пойти спать. \n На ваших полках сейчас: {player['inventory']} \n Ваш уровень: {player['level']}\n Ваша лояльность: {player['loyal']}; Введите: '))
            else:
                shop = int(input(f'Вы в своем магазине. \n 1. Поменять цены. \n 2. Открыть магазин (сейчас не доступен для клиентов). \n 3. Обслужить клиентов. \n 4. Выйти из магазина. \n 5. Пойти спать. \n На ваших полках сейчас: {player['inventory']} \n Ваш уровень: {player['level']}\n Ваша лояльность: {player['loyal']}; Введите: '))
    elif main == 2:
        buy = int(input(f"""Вы на складе. Что хотите купить:
1. Булочка. (Покупка за 5, продажа в магазине за 10.)
2. Хлеб. (Покупка за 15, продажа в магазине за 25.) 
3. Макароны. (Покупка за 25, продажа в магазине за 35.)
4. Рис. (Покупка за 30, продажа в магазине за 45.)
5. Яйца. (Покупка за 35, продажа в магазине за 50.) 
6. Шоколад. (Покупка за 50, продажа в магазине за 75.) 
7. Консервы. (Покупка за 60, продажа в магазине за 85.) 
8. Кофе. (Покупка за 80, продажа в магазине за 120.) 
9. Уйдем со склада. 
На ваших полках сейчас: {player['inventory']}, Ваши деньги: {player['cash']}; Введите: """))
        while buy != 9:
            buying_items(shop_items, base_price, buy, player)
            buy = int(input(f"""Вы на складе. Что хотите купить:
1. Булочка. (Покупка за 5, продажа в магазине за 10.)
2. Хлеб. (Покупка за 15, продажа в магазине за 25.) 
3. Макароны. (Покупка за 25, продажа в магазине за 35.)
4. Рис. (Покупка за 30, продажа в магазине за 45.)
5. Яйца. (Покупка за 35, продажа в магазине за 50.) 
6. Шоколад. (Покупка за 50, продажа в магазине за 75.) 
7. Консервы. (Покупка за 60, продажа в магазине за 85.) 
8. Кофе. (Покупка за 80, продажа в магазине за 120.) 
9. Уйдем со склада. 
На ваших полках сейчас: {player['inventory']}, Ваши деньги: {player['cash']}; Введите: """))
    clear()
    main = int(input('Добро пожаловать в ваш магазин! \n 1. Зайдем в магазин. \n 2. Зайдем на склад за продуктами. \n 3. Сохранимся и выйдем. \n (Выберите цифру от одного до трех.) '))

save_game(player)
print('До свидания! (Игра сохранена.)')