import asyncio
import httpx
from random import randint
from time import perf_counter

def question():
    while True:
        user_answ = int(input('Какую функцию запустить 1/2 ?: '))
        match user_answ:
            case 1:
                asyncio.run(main_one())
            case 2:
                asyncio.run(main_two())
            case _:
                print('Я не понимаю =)')

# =====================================
# task 1
# Имитация парсинга сайта
# =====================================

urls = ['https://career.habr.com/vacancies?type=all',
       'https://rostov.hh.ru/',
       'https://github.com/kIwwwww1?tab=repositories',]

async def parser(id: int, url: str, time_now):
    print(f'Взяли сайт {id} | {url}')
    async with httpx.AsyncClient() as client:
        result = await client.get(url=url)
        print(f'Статус сайда {result.status_code} | Время ответа {perf_counter() - time_now:.3f}')

async def main_one():
    await asyncio.gather(*[parser(id=id_e + 1, url=i, time_now=perf_counter()) for id_e, i in enumerate(urls)])

# =====================================
# task 2
# Параллельные таймеры
# =====================================

async def timer(timer_id: int, timer_sleep: list[int]):
    print(f'Запустили таймер {timer_id}')
    for time in timer_sleep:
        await asyncio.sleep(time)
        print(f'Таймер {timer_id} спал {time} секунды')
    print(f'Таймер {timer_id} завершил работу в нем было {len(timer_sleep)} эл. | общ время {sum(timer_sleep)}')

async def main_two():
    await asyncio.gather(*[timer(timer_id=i, 
                                 timer_sleep=[randint(1, 5) for i in range(1, randint(1, 7))]) for i in range(1, 4)])


question()

