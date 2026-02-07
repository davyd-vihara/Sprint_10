# Sprint_10 — автотесты Яндекс.Маршруты

Учебный проект: UI-тесты для сервиса «Яндекс.Маршруты» (Selenium, Page Object, Allure).

## Требования

- Python 3.10+
- Chrome
- Установка: `pip install -r requirements.txt`

## Запуск тестов

```bash
pytest tests/ -v
```

С сохранением результатов для Allure:

```bash
pytest tests/ -v --alluredir=allure_results
```

## Генерация Allure-отчёта

1. Установите [Allure](https://docs.qameta.io/allure/#_installing_a_commandline) (или используйте allure-pytest, результаты уже в `allure_results`).

2. Сгенерировать отчёт в папку `allure_report`:

   ```bash
   allure generate allure_results -o allure_report --clean
   ```

3. Открыть отчёт в браузере:

   ```bash
   allure open allure_report
   ```

   Или запустить временный сервер по сырым результатам:

   ```bash
   allure serve allure_results
   ```

4. Для пуша в репозиторий: в репозиторий кладётся только папка с отчётом (`allure_report/`), не `allure_results/`.

## Структура

- `page_object/` — Page Object: `locators/`, `pages/` (base_page, drawing_route_page, order_taxi_page)
- `tests/` — тесты по функциональности: отрисовка маршрута, блок выбора маршрута, подготовка к заказу такси, заказ такси и полный флоу
- `data.py` — тестовые данные (адреса, URL, тексты тарифов)
- `helpers.py` — вспомогательные функции
- `conftest.py` — фикстуры pytest (driver, build_route)
