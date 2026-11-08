# Промпти G1–G4 — Mini Issue Tracker
**Виконала практичну роботу:** Єлизавета Кметик


**Статус:** журнал доступних текстів, DRAFT / NOT APPROVED.  
**Походження:** текст користувацьких звернень у цьому чаті та доступний підсумок G1.  
**Оригінальний / адаптований:** «оригінальний методички» означає текст із M1, «адаптований» — фактичне формулювання користувача, яке уточнює методичні кроки. Наведено доступні тексти та адаптовані витяги з фактичних запитів, а не машинний дослівний експорт чату. Де запис відтворено або скорочено, це прямо зазначено. Дата й час окремих відправлень не фіксуються, бо окремі timestamp повідомлень недоступні.

## G1 — Input Pack: адаптований запит (відтворення за доступним підсумком, НЕ гарантовано дослівне)

> Ти — аналітик вимог. Створи UX/UI Design Input Pack лише з прикріпленої актуальної специфікації Mini Issue Tracker. Екрани ще не проєктуй.
>
> Спочатку назви прочитаний файл та підтвердь, які його розділи доступні. Якщо матеріал неповний, не роби вигляд, що прочитано все.
>
> Визнач Release MVP за остаточним Release Scope, а не за Candidate MVP. Не трактуй пізніший розділ як автоматичне скасування суперечливих бізнес-правил: суперечності винеси окремо.
>
> Сформуй: (1) Product purpose, actors, release boundaries; (2) Included, Deferred, Future, explicitly out-of-scope; (3) For each included US, actor, goal, all acceptance criteria with original IDs and meaning; (4) UI relevant BR (permissions, defaults, transitions, Important Issues, comments, forbidden actions); (5) NFR and requirements not testable via mockup; (6) Q-ID conflicts/gaps/human decisions.
>
> Every assertion source-labeled with section + US/AC/BR/precise item; type SOURCE / DERIVED / PROPOSED / UNRESOLVED. No new features, fields, roles, screens, auth mechanisms or storage methods, nor inventing IDs for unnumbered criteria. Preserve negative cases, Not Set as absence of priority, and Resolved != Closed.
>
> End in Source Check: every included US → each AC → place in Pack; excluded and reasons; unresolved. Do not claim approval. Copyable document text.

**Примітка про доказовість:** повне дослівне повідомлення першого G1-запиту не доступне для гарантованого буквального перенесення. Наведено відтворення з попереднього підсумку, а не вигаданий «дослівний запис». Оригінальний зразок промпту міститься в M1, §5; його не слід видавати за фактично надісланий користувачем текст.

## G1 — критичне уточнення v0.2 (фактичний адаптований запит)

> Виконай критичну перевірку та мінімальне виправлення створеного UX/UI Design Input Pack відповідно до оригінальної специфікації SD_Spec(1).docx та її бізнес-правил.
>
> Виявлені зауваження:
> 1. Q-02: AC-07.4 забороняє змінювати статус користувачу, який не є поточним assignee. Це стосується також Team Lead.
> 2. Q-05: повторний вибір поточного статусу не є переходом між різними статусами за BR-08.1.
> 3. Q-14: відсутність вихідних переходів зі статусу Closed стосується лише зміни status.
> 4. Q-01: High/Critical + Resolved потрібно включати в Important; невизначеною може бути лише термінологія.
> 5. Q-11, Q-12, Q-13: відокрем питання реалізації та майбутніх релізів від тих, що блокують UX/UI поточного MVP.
> 6. Перевір класифікацію SOURCE / DERIVED / PROPOSED / UNRESOLVED.
>
> Перевір зауваження за оригіналом, виправ лише підтверджені неточності, класифікуй питання BLOCKING / NON-BLOCKING / RESOLVED BY SOURCE, збережи US-01–US-08 та 33 AC, не змінюй ID, не вигадуй нових вимог чи UX-рішень, не позначай APPROVED, не створюй екрани. Поверни повну версію Input Pack v0.2 українською з Change Log.

**Примітка:** зміст перевірного запиту збережено; форматовано як компактний запис, тому цей блок є адаптованим викладом, а не гарантовано дослівною копією кожного речення.

## G2-A — Decision Log (адаптований змістовий запис фактичного запиту; не машинний дослівний експорт)

> На основі перевіреного UX/UI Design Input Pack v0.2 та розділу 6 прикріпленої методички підготуй Decision Log для Mini Issue Tracker.
>
> Використай запропоновані рішення D-01–D-08 із методички, зберігаючи їхні оригінальні ідентифікатори.
>
> Для кожного рішення вкажи:
> 1. D-ID.
> 2. Суть рішення.
> 3. Обґрунтування та посилання на Source або Q-ID.
> 4. Вплив на майбутній UX/UI.
> 5. Статус PROPOSED.
> 6. Що саме повинен погодити розробник або викладач.
>
> Особливо перевір D-04 щодо початкового assignee та можливості перепризначення заявки Team Lead.
>
> Не додавай нових функцій, ролей або бізнес-правил. Не допускай зміни status користувачем, який не є поточним assignee, включно з Team Lead.
>
> Не позначай жодне рішення як APPROVED без фактичного підтвердження людини.
>
> Виведи Decision Log українською мовою у вигляді структурованої таблиці, придатної для перенесення у Word. Наприкінці переліч питання, які потрібно погодити перед G2.

## G2-B — Screen Map (адаптований змістовий запис фактичного запиту; не машинний дослівний експорт)

> Ти — UX architect. Використовуй останній перевірений Input Pack v0.2 і Decision Log v0.1.
>
> Важливо: рішення D-01–D-08 наразі мають статус PROPOSED, оскільки формальне погодження розробником або викладачем буде виконано пізніше. Для цього етапу використовуй їх як тимчасові робочі припущення, щоб створити попередній Screen Map. Не змінюй їхній статус на APPROVED і не видавай план за остаточно затверджений.
>
> Не відновлюй Deferred/Future функції з ранньої історії чату.
>
> Побудуй мінімальну систему екранів для Release MVP. Одна User Story не означає один screen: related controls можна розмістити у спільних деталях issue.
>
> Для кожної surface/state запиши:
> Screen/State ID | Name | Purpose | Actors | Entry | Visible data | Inputs | Actions | Role/state conditions | Errors/empty states | Exit | Source/D-ID.
>
> Розрізняй screen, state того самого screen, modal/overlay, component state та службову annotation.
>
> Визнач також, скільки Figma frames потрібно для демонстрації, не плутаючи це з кількістю продуктових екранів.
>
> Для робочого варіанта використай структуру з методички:
> - S-01 Authentication boundary;
> - S-02 Issues List зі станами S-02-A All, S-02-B Important, S-02-C Empty;
> - M-01 Create modal;
> - S-03 Issue Details.
>
> Не додавай самостійні сторінки Assignment, Priority, Status або Comments.
>
> Зроби таблицю переходів:
> T-ID | From | Actor | Trigger | Preconditions | To | Visible result | Requirement/D-ID.
>
> Покрий сценарії: створення та перегляд issue; призначення і priority для Team Lead; дозволені статусні переходи; повернення Resolved у роботу; comment success/error; перегляд Important; заборонена дія для неуповноваженого користувача; порожній список.
>
> Врахуй повернення на попередній list state як тимчасове рішення D-07. Недопустима дія не створює перехід.
>
> S-01 залишається placeholder, а не вигаданим login screen.
>
> Дай текстовий user flow для кожного сценарію з ID екранів та очікуваними станами.
>
> Наведи 3 приклади того, що НЕ слід додавати, навіть якщо це типово для issue trackers.
>
> Наприкінці сформуй: 1. Мінімальний Screen Inventory. 2. Повну таблицю переходів. 3. User Flows. 4. Перелік unresolved рішень. 5. Критерії приймання, які план ще не покриває. 6. Перелік робочих припущень D-01–D-08, які потребують подальшого погодження.
>
> Не створюй зображення, код чи Figma-файл. Не оголошуй план затвердженим. Усі рішення, які залежать від непогодженого Decision Log, познач як PROVISIONAL.
>
> Виведи повний результат українською мовою, придатний для оформлення у Word. Назва документа: 02_Screen_Map_v0.1_UA. Статус документа: DRAFT / NOT APPROVED.

## G3 — Screen Contracts (адаптований змістовий запис фактичного запиту; не машинний дослівний експорт)

> Підготуй Developer-Verifiable Screen Contracts за попереднім планом Mini Issue Tracker.
>
> Використовуй такі документи:
> - SD_Spec(1).docx;
> - UX/UI Design Input Pack v0.2;
> - Decision Log v0.1;
> - Screen Map v0.1.
>
> Важливо: рішення D-01–D-08 наразі мають статус PROPOSED. У Screen Map вони використовуються як PROVISIONAL робочі припущення. Формальне погодження розробником або викладачем відкладено. Не змінюй їхній статус на APPROVED і не називай план погодженим.
>
> Не додавай продуктових вимог. Нові UX-рішення позначай PROPOSED D-ID, а не SOURCE.
>
> Для кожного screen/state запиши:
> 1. ID, призначення, actors, entry conditions.
> 2. Visible data: назва поля, обов’язковість, вигляд відсутнього значення.
> 3. Controls: C-ID, label, type, visible/enabled conditions, trigger, результат, Source/D-ID.
> 4. Default, empty, validation та error states.
> 5. Incoming/outgoing transitions з T-ID.
> 6. Що саме перевіряється в макеті, у прототипі та лише в реалізації.
>
> Окремо сформуй permission matrix для Team Member non-assignee; Team Member assignee; Team Lead non-assignee; Team Lead assignee.
>
> Дії: view, create, comment, assign, change priority, change status.
>
> Assignee — відношення користувача до issue, не нова глобальна роль. Team Lead не отримує автоматично права на status.
>
> Побудуй повну матрицю status transitions. Поточний status — не новий перехід; Closed не має вихідних переходів. Дозволені лише переходи BR-08.1:
> - Open → In Progress;
> - In Progress → Resolved;
> - Resolved → In Progress;
> - Resolved → Closed.
>
> Запиши Important predicate точно: priority у {High, Critical} AND status != Closed.
>
> Додай приклади High + Resolved, Critical + Closed та відсутній priority.
>
> Для Create відокрем користувацькі поля від автоматично заданих. Користувацькі поля — тільки Title і Description.
>
> Для priority розрізни відсутнє значення Not Set та доступні для встановлення значення Low, Normal, High, Critical.
>
> Для comments збережи author, time і невдале збереження без створеного comment.
>
> Обов'язково деталізуй: порожній Title; порожній Description; порожній comment; успішне збереження comment; помилку збереження comment; недоступність status для Team Lead non-assignee; відсутність дозволених status transitions у Closed; порожній список issues.
>
> Зроби Traceability:
> Source ID/пункт | UIR-ID | Screen/State | C-ID або annotation | Test ID | Verification level.
>
> Покрий усі 33 AC включених US-01–US-08. Для US-03 зберігай посилання на вихідні ненумеровані пункти.
>
> Для кожного тесту вкажи: actor/context, precondition, action, expected visible result, що не можна довести цим тестом.
>
> Не став PASS за майбутній макет.
>
> Перелік потрібних бізнес-рішень виведи окремо.
>
> Наприкінці сформуй: 1. Повні Screen Contracts. 2. Control Inventory з C-ID. 3. Permission Matrix. 4. Status Transition Matrix. 5. Important Issues Predicate. 6. Traceability Matrix для всіх 33 AC. 7. Test Cases. 8. Open Questions / Pending Decisions.
>
> Не створюй зображення, код чи Figma-файл.
>
> Виведи повний результат українською мовою, придатний для перенесення у Word. Назва документа: 03_Screen_Contracts_v0.1_UA. Статус: DRAFT / NOT APPROVED.

## G4 — Plan Review (адаптований змістовий запис фактичного запиту; не машинний дослівний експорт)

> Ти — критичний рецензент UX/UI-документації Mini Issue Tracker.
>
> Виконай етап G4 — Plan Review перед створенням макетів у Figma.
>
> Використовуй: SD_Spec(1).docx; UX/UI Design Input Pack v0.2; Decision Log v0.1; Screen Map v0.1; Screen Contracts v0.1 з Traceability Matrix та Test Cases.
>
> Важливо: рішення D-01–D-08 мають статус PROPOSED і використовуються як PROVISIONAL. Формальне погодження розробником або викладачем відкладено.
>
> Не змінюй їхній статус на APPROVED. Не називай попередні документи погодженими. Оціни можливість використання плану для подальшої роботи, але відокрем технічну готовність від формального погодження.
>
> Перевір план як критичний рецензент. Не захищай попередні відповіді. Зістав вихідну специфікацію, Decision Log, Input Pack, Screen Map, Screen Contracts і Traceability.
>
> Якщо вихідної специфікації немає у доступному контексті, назви обмеження: не стверджуй, що перевірив відповідність S1.
>
> Пройди кожну included US і кожен AC.
>
> Шукай: пропуски; зайві функції; підміну вимог UX-рішеннями; неправильні права; незаконні status transitions; неправильне трактування Resolved або Not Set; неможливі маршрути; невизначені результати дій; дублювання екранів; непотрібні product controls; непокриті empty/error states.
>
> Особливо перевір: Team Lead non-assignee не змінює status; у Create тільки Title і Description; Important включає High/Critical Resolved; Closed не має вихідних status transitions; усі джерельні ID реальні; backup/HTTPS не перетворено на екрани; усі 33 Acceptance Criteria мають відповідні Screen/State, C-ID та Test ID; PROVISIONAL рішення не подаються як SOURCE.
>
> Вихід 1 — матриця coverage для всіх 33 AC: Source | Expected | Evidence in Plan | Result | Comment. Результати: COVERED / MISSING / AMBIGUOUS. Для кожного критерію наведи конкретний доказ у документах.
>
> Вихід 2 — Defect Log: DEF-ID | Severity | Source | Plan Location | Problem | Minimal Correction. Відокрем вимоговий дефект від необов'язкової UX-пропозиції. Не вигадуй знайдені помилки. Якщо дефектів певного класу немає, прямо вкажи це.
>
> Вихід 3 — відкриті питання: Q-ID, які блокують остаточне погодження та генерацію Figma; Q-ID, які можна відкласти; D-ID, які залишаються PROPOSED; які питання вже вирішені вихідною специфікацією.
>
> Вихід 4 — оцінка готовності: PLAN READY / NOT READY з детальним поясненням. READY — лише рекомендація рецензента, не офіційне погодження.
>
> Оскільки D-01–D-08 залишаються PROPOSED, окремо вкажи, чи можливе лише попереднє використання плану та що заважає переходу до формальної генерації у Figma.
>
> Не додавай покращення без виявленої проблеми. Не змінюй вихідну специфікацію.
>
> Після перевірки дай перелік конкретних виправлень, які потрібно внести до попередніх документів, без повного переписування непорушених розділів.
>
> Не створюй макет, зображення або код.
>
> Виведи повний звіт українською мовою. Назва документа: 04_Plan_Review_v0.1_UA. Статус: DRAFT / NOT APPROVED.

## G4 — Correction / Recheck (адаптований змістовий запис фактичного запиту; не машинний дослівний експорт)

> Ти — UX/UI-аналітик Mini Issue Tracker.
>
> Виконай точкове виправлення документів за результатами критичного G4 Plan Review.
>
> Використовуй: SD_Spec(1).docx; UX/UI Design Input Pack v0.2; Decision Log v0.1; Screen Map v0.1; Screen Contracts v0.1; 04_Plan_Review_v0.1_UA з DEF-01–DEF-10.
>
> Спочатку незалежно перевір обґрунтованість кожного DEF-ID за вихідними документами. Якщо зауваження завищує серйозність або вже частково враховане, поясни це і внеси лише потрібне уточнення.
>
> SCREEN MAP: DEF-01 — T-02 From із S-02-C; DEF-02 — T-09/F-16, актуальний empty/non-empty state; DEF-08 — Description Validation; DEF-09 — Cancel як PROVISIONAL.
>
> SCREEN CONTRACTS: DEF-03 — TC-08 перевірка assignee в команді; DEF-04 — TC-23/24 persistence comments; DEF-05 — TC-13–16 повторне відкриття issue; DEF-06 — TC-19 всі заборонені переходи та TC-21 invalid status; DEF-07 — TC-25–29 повна матриця Priority × Status; DEF-08 — Description Validation/TC-04; DEF-09 — C-08/TC-31 PROVISIONAL; DEF-10 — відокремлення SOURCE validation rule від UX-представлення.
>
> ПЕРЕВІРКА ТРАСУВАННЯ: UIR-12, UIR-21–UIR-24, UIR-27, UIR-29, UIR-30–UIR-33.
>
> Збережи всі 33 AC, не вигадуй AC-03.1–AC-03.4; не змінюй специфікацію, MVP, BR, D-01–D-08, T-01–T-21, C-01–C-17, UIR-01–UIR-33, TC-ID. Усі тести залиш NOT RUN.
>
> РЕЗУЛЬТАТ: 02_Screen_Map_v0.2_UA; 03_Screen_Contracts_v0.2_UA; Change Log; Recheck Report; технічна готовність окремо від погодження. Статус DRAFT / NOT APPROVED. Не переходь до Figma.

**Примітка:** останній G4-корекційний блок подано як змістово точний компактний витяг, а не повну дослівну копію. Повний текст фактичного запиту доступний у поточній історії чату; якщо потрібен машинний дослівний експорт повідомлень, цей Markdown сам собою ним не є.

---

## Обмеження цього журналу

Для G1 першого запиту та G4-корекційного запиту повне дослівне автоматичне експортування повідомлень недоступне, що прямо позначено. Вміст не видається за оригінал, якщо був скорочений або відтворений за підсумком. Оригінальні методичні шаблони запитів містяться у файлі M1 і не замінюють фактичні звернення користувача.
