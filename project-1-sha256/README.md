# Projekt 1: failide SHA-256 kontroll

## Mida õpid?

SHA-256 on räsifunktsioon, mis teisendab sisendi kindla pikkusega 256-bitiliseks kontrollsummaks. Seda kasutatakse näiteks faili tervikluse kontrollimiseks. Räsi ei ole krüpteerimine: sellest ei saa algset faili tagasi taastada.

## Käivitamine

```bash
python sha256_tool.py hash ../README.md
python sha256_tool.py compare ../README.md ../README.md
```

Võrdle kaht eri faili. Seejärel tee testfaili väike muudatus ja arvuta räsi uuesti.

## Ülesanded

1. Arvuta sama faili räsi kaks korda. Kas tulemus muutub?
2. Kopeeri fail teise nimega ja võrdle kontrollsummasid.
3. Muuda koopias üht märki ja arvuta mõlema faili räsi uuesti.
4. Selgita, miks sama räsi ei tõesta faili päritolu ega autentsust.

## Oodatav tulemus

Sama baitide sisuga failidel on sama SHA-256 räsi. Sisu muutmisel muutub tavaliselt ka räsi.
