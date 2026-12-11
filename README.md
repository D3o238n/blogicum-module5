# Блогикум. Часть 1

Учебный проект Яндекс Практикума. Автор: Даниелян Дмитрий Арамович.

## Запуск

Рекомендуется Python 3.12. Локальные проверки выполнены на Python 3.10.11,
Django 5.1.1. Создайте и активируйте виртуальное окружение, затем:

```sh
python -m pip install -r requirements.txt
cd blogicum
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/. Для входа в административную панель:
`python manage.py createsuperuser`.

## Проверка

Из корня репозитория: `python -m pytest`.

