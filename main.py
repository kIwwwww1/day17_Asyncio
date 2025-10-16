import asyncio
import httpx
import json

urls = ['https://career.habr.com/vacancies?type=all',
       'https://rostov.hh.ru/',
       'https://www.youtube.com/watch?v=q_yk3oV14hE',]

async def pars(url):
    print(f'Взяли {url}')
    async with httpx.AsyncClient() as resp:
        text = await resp.get(url)
    print(f'Статус код {text.status_code} | Завершили работу с {url}')

async def main():
    await asyncio.gather(*[pars(url) for url in urls])

asyncio.run(main())