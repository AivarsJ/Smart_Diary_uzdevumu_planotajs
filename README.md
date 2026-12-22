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
- [x] Uzdevumu prioritāšu izvēle un rediģēšana
- [x] Vecā formāta uzdevumu datu savietojamība
- [x] Visu pabeigto uzdevumu dzēšana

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

- Lietotājs var izvēlēties uzdevumu un nospiest pogu „Rediģēt”, lai mainītu tā tekstu un prioritāti.
- Rediģēšanu var atcelt; tukšs teksts un teksts, kas satur tikai atstarpes, netiek saglabāts.
- Lietotājs var izvēlēties uzdevumu, nospiest pogu „Dzēst” un apstiprināt dzēšanu.
- Ja uzdevums nav izvēlēts, rediģēšana un dzēšana nemaina datus.

- Lietotājs var izvēlēties prioritāti „Zema”, „Normāla” vai „Augsta”. Palaižot lietotni, noklusējuma izvēle ir „Normāla”.
- Uzdevumu sarakstā redzams izpildes statuss, prioritāte un teksts.
- Nospiežot pogu „Dzēst pabeigtos uzdevumus” un apstiprinot darbību, tiek dzēsti visi pabeigtie uzdevumi, saglabājot nepabeigtos.

## Datu glabāšana (PD03)
- Programmas darbības laikā aktuālie uzdevumi tiek glabāti Python sarakstā `self.tasks`.
- Metode `update_ui()` attēlo saraksta saturu vidžetā `QListWidget`.
- Metode `save_tasks()` pēc katra veiksmīgi pievienota uzdevuma saglabā sarakstu lokālajā datnē `tasks.json` UTF-8 kodējumā.
- Metode `load_tasks()` programmas palaišanas laikā nolasa saglabātos uzdevumus.
- Ja datne `tasks.json` nepastāv, programma sāk darbu ar tukšu sarakstu. Datne tiek izveidota pēc pirmā uzdevuma pievienošanas.

## Uzdevuma izpildes stāvoklis (PD04)
- Sarakstā `self.tasks` PD04 posmā katrs uzdevums tika glabāts kā Python vārdnīca ar īpašībām `text` un `done`. PD07 datu modelis papildināts ar `priority`.
- Jauns uzdevums tiek izveidots ar `done = False`.
- Metode `complete_task()` izvēlētajam uzdevumam piešķir `done = True`, saglabā datus un atjauno saskarni. Ja uzdevums nav izvēlēts, dati netiek mainīti.
- Uzdevumu teksts un izpildes stāvoklis tiek saglabāti datnē `tasks.json` un automātiski atjaunoti pēc programmas restartēšanas.
- Iepriekšējā PD03 JSON formāta automātiska pārveidošana netiek veikta.

## Uzdevumu rediģēšana un dzēšana (PD05)
- Metode `edit_task()` nosaka izvēlētā uzdevuma indeksu ar `currentRow()` un atver `QInputDialog.getText()` dialoglodziņu ar pašreizējo tekstu.
- PD05 posmā pēc ievades apstiprināšanas un validācijas tika mainīts uzdevuma teksts, saglabājot izpildes stāvokli. PD07 rediģēšana papildināta ar prioritātes izvēli.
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
| Update | Uzdevuma teksta, prioritātes un izpildes stāvokļa maiņa | `edit_task()`, `complete_task()` |
| Delete | Izvēlētā uzdevuma vai visu pabeigto uzdevumu dzēšana | `delete_task()`, `delete_done_tasks()` |

## Kļūdu apstrāde

- Ja datne `tasks.json` neeksistē, metode `load_tasks()` apstrādā `FileNotFoundError`, un programma sāk darbu ar tukšu uzdevumu sarakstu bez brīdinājuma.
- Ja datne satur bojātu JSON vai ir pilnīgi tukša (0 baitu), metode `load_tasks()` apstrādā `json.JSONDecodeError`, parāda brīdinājumu un atgriež tukšu sarakstu.
- Metode `show_corrupted_data_warning()` izmanto `QMessageBox.warning()`, lai informētu lietotāju, ka saglabātos datus neizdevās nolasīt un lietotne turpinās darbu ar tukšu uzdevumu sarakstu.
- Pēc kļūdu apstrādes ieviešanas veiksmīgi pārbaudīti visi četri datu ielādes scenāriji un visas sešas CRUD regresijas pārbaudes (PASS).

## Uzdevumu prioritātes un veco datu savietojamība (PD07)

- Datu modelis papildināts ar lauku `priority`.
- Konstantes `PRIORITIES` un `DEFAULT_PRIORITY` definētas vienuviet ārpus klases `MainWindow`.
- Metodē `input_window()` prioritātes izvēlei izmantots `QComboBox`.
- Metode `add_task()` saglabā lietotāja izvēlēto prioritāti kopā ar uzdevuma tekstu un izpildes statusu.
- Metode `update_ui()` attēlo, piemēram, `[ ] [Augsta] Sagatavot atskaiti`.
- Metode `edit_task()` izmanto `QInputDialog.getText()` un `QInputDialog.getItem()`. Izmaiņas saglabā tikai pēc abu dialoglodziņu apstiprināšanas un teksta validācijas. Izpildes statuss netiek mainīts.
- Metode `save_tasks()` bez papildu izmaiņām saglabā arī jauno lauku JSON datnē.
- Metode `load_tasks()` ielādes laikā uzdevumiem ar trūkstošu vai neatļautu prioritāti piešķir `DEFAULT_PRIORITY`. Derīgas prioritātes, teksti un izpildes statusi netiek mainīti. Tādējādi tiek atbalstīts iepriekšējais vārdnīcu formāts ar laukiem `text` un `done`.

Jaunā datu formāta piemērs:

```json
[
    {
        "text": "Sagatavot atskaiti",
        "done": false,
        "priority": "Augsta"
    }
]
```

### Papildu funkcionalitāte
- Metode `delete_done_tasks()` pēc lietotāja apstiprinājuma atlasa tikai nepabeigtos uzdevumus, saglabā datus un atjauno saskarni.
- Ja nav pabeigtu uzdevumu vai lietotājs atceļ dzēšanu, dati netiek mainīti.

### Pārbaudes
- Visas 10 PD07 regresijas pārbaudes veiksmīgi izpildītas (10/10 PASS), tostarp jaunā un vecā datu formāta ielāde, prioritāšu saglabāšana un PD06 kļūdu apstrāde.
- Visu pabeigto uzdevumu dzēšanas funkcijas pārbaudes: 5/5 PASS.
- Pēc failu pārbaudēm atjaunots korekts jaunā formāta `tasks.json`.

## Tehnoloģijas
Python 3.14.0, PySide6, Git

## Autors
[Aivars Jirgensons]
