# Projekt 3: Linuxi logide uurimine

## Eesmärk

Otsida autentimislogidest ebaõnnestunud SSH sisselogimiskatseid ja märgata korduvaid katseid sama lähteaadressi kaudu.

## Käivitamine näidislogiga

```bash
python log_analyzer.py sample_auth.log
python log_analyzer.py sample_auth.log --threshold 2
```

## Oma Linuxi süsteemi logi

- Debian/Ubuntu: sageli `/var/log/auth.log`
- RHEL/Fedora ja mõned teised: sageli `/var/log/secure`
- systemd-põhistes süsteemides saab kasutada ka `journalctl -u ssh` või `journalctl -u sshd`.

Näiteks:

```bash
sudo python3 log_analyzer.py /var/log/auth.log
```

Kui teenuse nimi või logi asukoht erineb, kontrolli oma distributsiooni dokumentatsiooni.

## Ülesanded

1. Käivita analüsaator näidislogiga.
2. Muuda lävendit `--threshold 2` ja võrdle tulemust.
3. Lisa näidislogisse üks ebaõnnestunud katse teiselt IP-aadressilt.
4. Selgita, miks mitu ebaõnnestunud sisselogimist ei tõesta automaatselt pahatahtlikku tegevust.
5. Uuri, kas logis on ka edukaid sisselogimisi ja administraatori käske.

## Piirangud

See on lihtne õppelahendus, mitte SIEM ega sissetungituvastussüsteem. Logivormingud erinevad distributsiooniti ning analüsaator ei tuvasta kõiki võimalikke sündmusi. Ära jaga logisid avalikult: need võivad sisaldada kasutajanimesid, IP-aadresse ja muud tundlikku teavet.
