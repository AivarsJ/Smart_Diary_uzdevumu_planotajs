# Smart Diary - uzdevumu plānotājs

## Statuss
🚧 Izstrādē (MVP fāze)

## Apraksts
Lietotne paredzēta lietotāja darba uzdevumu un ikdienas plānošanai. Lietotājs tajā varēs pārvaldīt savas ikdienas aktivitātes.

## MVP apjoms
- [x] Pirmais strādājošais logs
- [x] Uzdevumu pievienošana
- [x] Uzdevumu dzēšana
- [x] Datu saglabāšana lokālā failā
- [x] Uzdevuma atzīmēšana kā pabeigtam
- [x] Uzdevuma teksta rediģēšana

## Lietotnes funkcionalitāte
- Lietotājs var ievadīt jaunu uzdevumu teksta ievades laukā.
- Nospiežot pogu Pievienot, uzdevums tiek pievienots uzdevumu sarakstam.
- Tukši uzdevumi un uzdevumi, kas satur tikai atstarpes, netiek pievienoti.
- Pēc veiksmīgas uzdevuma pievienošanas ievades lauks tiek attīrīts.
- Lietotājs var apskatīt uzdevumu sarakstu.
- Lietotāja saskarne pielāgojas loga izmēra izmaiņām.
- Uzdevumi tiek saglabāti arī pēc programmas aizvēršanas.
- Atkārtoti palaižot lietotni, iepriekš saglabātie uzdevumi tiek automātiski ielādēti.

- Nepabeigtie uzdevumi tiek attēloti ar `[ ]`, bet pabeigtie ar `[x]`.
- Lietotājs var izvēlēties uzdevumu sarakstā un nospiest pogu „Pabeigt uzdevumu”.

- Lietotājs var izvēlēties uzdevumu un nospiest pogu „Rediģēt”, lai mainītu tā tekstu.
- Rediģēšanu var atcelt; tukšs teksts un teksts, kas satur tikai atstarpes, netiek saglabāts.
- Lietotājs var izvēlēties uzdevumu, nospiest pogu „Dzēst” un apstiprināt dzēšanu.
- Ja uzdevums nav izvēlēts, rediģēšana un dzēšana nemaina datus.

## Datu glabāšana (PD03)
- Programmas darbības laikā aktuālie uzdevumi tiek glabāti Python sarakstā `self.tasks`.
- Metode `update_ui()` attēlo saraksta saturu vidžetā `QListWidget`.
- Metode `save_tasks()` pēc katra veiksmīgi pievienota uzdevuma saglabā sarakstu lokālajā datnē `tasks.json` UTF-8 kodējumā.
- Metode `load_tasks()` programmas palaišanas laikā nolasa saglabātos uzdevumus.
- Ja datne `tasks.json` nepastāv, programma sāk darbu ar tukšu sarakstu. Datne tiek izveidota pēc pirmā uzdevuma pievienošanas.

## Uzdevuma izpildes stāvoklis (PD04)
- Sarakstā `self.tasks` katrs uzdevums tiek glabāts kā Python vārdnīca ar īpašībām `text` un `done`.
- Jauns uzdevums tiek izveidots ar `done = False`.
- Metode `complete_task()` izvēlētajam uzdevumam piešķir `done = True`, saglabā datus un atjauno saskarni. Ja uzdevums nav izvēlēts, dati netiek mainīti.
- Uzdevumu teksts un izpildes stāvoklis tiek saglabāti datnē `tasks.json` un automātiski atjaunoti pēc programmas restartēšanas.
- Iepriekšējā PD03 JSON formāta automātiska pārveidošana netiek veikta.

## Uzdevumu rediģēšana un dzēšana (PD05)
- Metode `edit_task()` nosaka izvēlētā uzdevuma indeksu ar `currentRow()` un atver `QInputDialog.getText()` dialoglodziņu ar pašreizējo tekstu.
- Pēc ievades apstiprināšanas un validācijas tiek mainīta `self.tasks[row]["text"]` vērtība, saglabājot uzdevuma izpildes stāvokli.
- Metode `delete_task()` pieprasa dzēšanas apstiprinājumu ar `QMessageBox.question()` un izņem izvēlēto uzdevumu no datu modeļa ar `self.tasks.pop(row)`.
- Abas metodes pārtrauc darbību, ja `currentRow()` atgriež `-1`.
- Pēc veiksmīgas rediģēšanas vai dzēšanas metode `save_tasks()` saglabā aktuālos datus datnē `tasks.json`, un `update_ui()` atjauno saskarni.
- Pēc programmas restartēšanas rediģētais teksts saglabājas, bet izdzēstie uzdevumi neatgriežas.

## CRUD datu pārvaldība
Lietotne demonstrē visas četras CRUD pamatdarbības:

| Darbība | Funkcionalitāte | Metode |
| --- | --- | --- |
| Create | Jauna uzdevuma izveidošana | `add_task()` |
| Read | Uzdevumu nolasīšana un attēlošana | `load_tasks()`, `update_ui()` |
| Update | Uzdevuma teksta un izpildes stāvokļa maiņa | `edit_task()`, `complete_task()` |
| Delete | Izvēlētā uzdevuma dzēšana | `delete_task()` |

## Kļūdu apstrāde

- Ja datne `tasks.json` neeksistē, metode `load_tasks()` apstrādā `FileNotFoundError`, un programma sāk darbu ar tukšu uzdevumu sarakstu bez brīdinājuma.
- Ja datne satur bojātu JSON vai ir pilnīgi tukša (0 baitu), metode `load_tasks()` apstrādā `json.JSONDecodeError`, parāda brīdinājumu un atgriež tukšu sarakstu.
- Metode `show_corrupted_data_warning()` izmanto `QMessageBox.warning()`, lai informētu lietotāju, ka saglabātos datus neizdevās nolasīt un lietotne turpinās darbu ar tukšu uzdevumu sarakstu.
- Pēc kļūdu apstrādes ieviešanas veiksmīgi pārbaudīti visi četri datu ielādes scenāriji un visas sešas CRUD regresijas pārbaudes (PASS).

## Tehnoloģijas
Python 3.14.0, PySide6, Git

## Autors
[Aivars Jirgensons]