# Cybersecurity Beginner Lab

Kolmest väikesest projektist koosnev algtaseme küberturbe õppelabor:

1. **SHA-256 failikontroll** – arvutab failide SHA-256 kontrollsummad ja võrdleb neid.
2. **Wiresharki võrguliikluse analüüs** – kogub liiklust enda seadmes/laborivõrgus ning uurib PCAP-faile.
3. **Linuxi logide analüüs** – otsib näidis- või süsteemilogidest ebaõnnestunud sisselogimisi ja muid huvipakkuvaid sündmusi.

## Eesmärgid
- Mõista tervikluse kontrollimise põhimõtet.
- Õppida lugema võrguliikluse põhiandmeid.
- Oskada otsida Linuxi logidest korduvaid või ebatavalisi sündmusi.
- Harjutada tulemuste dokumenteerimist.

## Nõuded
- Python 3.9 või uuem (ainult standardteegid).
- Wireshark (projekt 2 jaoks).
- Linux või virtuaalmasin (projekt 3 jaoks).

## Kaustade struktuur
```text
Cybersecurity-Beginner-Lab/
├── README.md
├── project-1-sha256/
│   ├── sha256_tool.py
│   └── README.md
├── project-2-wireshark/
│   ├── README.md
│   └── filters.txt
├── project-3-linux-logs/
│   ├── log_analyzer.py
│   ├── sample_auth.log
│   └── README.md
└── reports/
    └── report-template.md
```

## Kiire alustamine

### Projekt 1 – SHA-256
```bash
python project-1-sha256/sha256_tool.py hash README.md
python project-1-sha256/sha256_tool.py compare README.md README.md
```

### Projekt 2 – Wireshark
Ava Wireshark, vali enda arvuti aktiivne võrguliides, salvesta enda liiklus PCAPNG-vormingus ning uuri seda filtritega failis `project-2-wireshark/filters.txt`.

### Projekt 3 – Linuxi logid
```bash
python project-3-linux-logs/log_analyzer.py project-3-linux-logs/sample_auth.log
```
Autentimislogi asukoht võib olla `/var/log/auth.log` (Debian/Ubuntu) või `/var/log/secure` (mõned teised distributsioonid).

## Ohutus ja eetika
- Kasuta ainult enda seadmeid, enda loodud faile ja võrke, mille analüüsimiseks sul on luba.
- Ära skaneeri ega testi võõraid süsteeme ilma loata.
- Logides ja PCAP-failides võib olla tundlikku infot. Hoia need privaatsena.
- See labor on õppimiseks, mitte automaatseks ründetööriistaks.

Iga projekti lõpus täida `reports/report-template.md`.
