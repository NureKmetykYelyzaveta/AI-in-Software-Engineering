# ЛР3 · Картки навчальних дефектів

Кметик Єлизавета Романівна · ПЗПІ-23-7 · індивідуально. Гіпотези нижче належать Codex. Самостійних гіпотез студентки до звернення до AI не надано. Симптоми й тести були відомі, тому оцінюємо пояснення та патчі. Усі файли доказів наведено відносно [каталогу діагностики](../reports/lr3/diagnostics/). Синтетичні дані, TestClient, SQLite у тимчасових каталогах.

## M1 · Повторне відкриття закритої заявки

FR-04, AC-04-06, API-07. Зріз B реконструйованого tracker-slice v1, агентний режим. На bb8a3d4807f8895c48601be51da8deafc01ec2fc створити OPEN, перевести в CLOSED, прочитати, надіслати OPEN на PATCH /issues/1/status. Очікується 409 і CLOSED. [T10](../reports/lr3/diagnostics/M1-fail.log) зупинився на assert 200 == 409. [Окреме читання](../reports/lr3/diagnostics/M1-before.jsonl) дало 200 OPEN.

**Гіпотеза AI.** Таблиця переходів дозволяє OPEN для CLOSED. Перевірка service.py:36–56 підтвердила наявність OPEN у TRANSITIONS["CLOSED"]. Тому update_issue проходив перевірку членства і записував новий статус. У routes.patch_status відповідь 409 залежить від InvalidTransition.

**Рішення.** У гілці lr3/M1-fixed змінено тільки один рядок service.py. Множина вихідних переходів CLOSED порожня. Повторне встановлення того самого статусу обробляється раніше. [Diff](../reports/lr3/diagnostics/M1-fix.diff) · 33fbc2172057f3f744190575d4c32d05e9c229b6. [Після зміни](../reports/lr3/diagnostics/M1-after.jsonl) отримано 409, invalid_status_transition, loc ["body","status"], «Такий перехід між статусами заборонено.», GET 200 CLOSED. Виправлення підтверджено для цієї копії.

## M2 · Зміна пріоритету після відмови

FR-03, FR-05, AC-05-04, PATCH-11–13. Версія f2a4db67c03c3a07314815151f9ade22b90ded27. [Початковий GET і повторне читання](../reports/lr3/experiment/logs/M2-lr3-M2.jsonl) показують OPEN, medium, Agent A (1) до запиту та OPEN, high, 1 після. Виконавця 999 немає в GET /users. Спільний PATCH high і 999 повернув 422 invalid_assignee. [На R0](../reports/lr3/experiment/logs/M2-base.jsonl) за тих самих умов залишилися medium і 1.

**Причина.** [Обробник RequestValidationError](../reports/lr3/experiment/patches/M2.patch) викликав service.update_issue лише з priority. Контекст issue_transaction завершувався успішно до генерації HTTP 422. Статус відповіді не скасовує вже зафіксований запис. Вимогу збереження виконавця окремо дотримано, порушено правило відхилення всіх змін.

**Чутливість тестів.** T08 у T0 перевіряє GET після окремого assignee_id з 0, −1 або 3. У цьому запиті немає priority. T1 додає test_priority_and_unknown_assignee, який поєднує обидва поля, перевіряє 422 і [порівнює весь об’єкт](../reports/lr3/experiment/logs/M2-T1.log). Саме GET виявив запис. Принцип виправлення — перевірити весь PATCH до запису, перевірити залежні від стану правила в єдиній транзакції, виконати одне оновлення та commit після успіху. За помилки до commit виконати rollback. M2 залишено без виправлення за планом.

## M3 · Втрата апострофа в назві

FR-01, AC-01-01, контроль FR-02, AC-02-02. Версія dac4db33d90b052f408cd3919ed33d6c7c080fb5. Адаптація картки M3 — контрольоване спотворення тексту зі збереженням параметризованого SQL. Для кожної назви виконано POST /issues і GET за поверненим id. [До зміни](../reports/lr3/diagnostics/M3-before.jsonl) Save button відтворено точно, O'Brien перетворено на OBrien. Коди в обох парах 201 і 200. [T03 та test_explicit_high](../reports/lr3/diagnostics/M3-fail.log) виявили відсутність очікуваного значення вже у відповіді POST.

**Гіпотеза AI.** Перед вставленням видаляється прямий апостроф. Перевірено шлях від payload через service.create_issue до database.insert_issue. У database.py:60 перше значення кортежу проходило title.replace("'", ""). SQLite отримувала вже змінений текст. Повторне читання підтвердило його збереження.

**Рішення.** У lr3/M3-fixed передано title без заміни. [Diff](../reports/lr3/diagnostics/M3-fix.diff) · 648d933dcc86fb9126aa4ca5ba8bca333f5db573. Усі чотири заповнювачі VALUES (?, ?, ?, ?) та окремий кортеж параметрів збережено. [Після зміни](../reports/lr3/diagnostics/M3-after.jsonl) обидві назви точно збігаються в POST 201 і GET 200. Виправлення підтверджено для цієї копії.
