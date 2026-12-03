# Smart Diary - uzdevumu plānotājs

## Statuss
🚧 Izstrādē (MVP fāze)

## Apraksts
Lietotne paredzēta lietotāja darba uzdevumu un ikdienas plānošanai. Lietotājs tajā varēs pārvaldīt savas ikdienas aktivitātes.

## MVP apjoms
- [x] Pirmais strādājošais logs
- [x] Uzdevumu pievienošana
- [ ] Uzdevumu dzēšana
- [x] Datu saglabāšana lokālā failā

## Lietotnes funkcionalitāte
- Lietotājs var ievadīt jaunu uzdevumu teksta ievades laukā.
- Nospiežot pogu Pievienot, uzdevums tiek pievienots uzdevumu sarakstam.
- Tukši uzdevumi un uzdevumi, kas satur tikai atstarpes, netiek pievienoti.
- Pēc veiksmīgas uzdevuma pievienošanas ievades lauks tiek attīrīts.
- Lietotājs var apskatīt uzdevumu sarakstu.
- Lietotāja saskarne pielāgojas loga izmēra izmaiņām.
- Uzdevumi tiek saglabāti arī pēc programmas aizvēršanas.
- Atkārtoti palaižot lietotni, iepriekš saglabātie uzdevumi tiek automātiski ielādēti.

## Datu glabāšana (PD03)
- Programmas darbības laikā aktuālie uzdevumi tiek glabāti Python sarakstā `self.tasks`.
- Metode `update_ui()` attēlo saraksta saturu vidžetā `QListWidget`.
- Metode `save_tasks()` pēc katra veiksmīgi pievienota uzdevuma saglabā sarakstu lokālajā datnē `tasks.json` UTF-8 kodējumā.
- Metode `load_tasks()` programmas palaišanas laikā nolasa saglabātos uzdevumus.
- Ja datne `tasks.json` nepastāv, programma sāk darbu ar tukšu sarakstu. Datne tiek izveidota pēc pirmā uzdevuma pievienošanas.

## Tehnoloģijas
Python 3.14.0, PySide6, Git

## Autors
[Aivars Jirgensons]