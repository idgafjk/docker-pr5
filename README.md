# docker-pr5: калькулятор калорій і БЖВ у Docker

- Студент: Лавров Владислав, група З-41, номер у журналі 22
- Варіант: 22 mod 10 = 2, калькулятор калорій і БЖВ
- Мова: Python 3.12, базовий образ python:3.12-slim

Програма рахує базовий обмін за формулою Mifflin-St Jeor, множить його на коефіцієнт активності,
зсуває під ціль і ділить калорії на білки, жири і вуглеводи.

## Змінні середовища

| Змінна   | Значення                      | За замовчуванням |
|----------|-------------------------------|------------------|
| WEIGHT   | вага, кг (30..250)            | 75               |
| HEIGHT   | зріст, см (120..230)          | 180              |
| AGE      | вік, роки (14..100)           | 20               |
| SEX      | m або f                       | m                |
| ACTIVITY | min, low, mid, high, max      | mid              |
| GOAL     | lose, keep, gain              | keep             |

## Збірка і запуск

```
docker build -t calories-pr5 .
docker run --name calc-default calories-pr5
docker run -e WEIGHT=60 -e HEIGHT=165 -e AGE=19 -e SEX=f -e ACTIVITY=low -e GOAL=lose --name calc-lose calories-pr5
docker logs calc-lose
docker ps -a
docker images calories-pr5
```
