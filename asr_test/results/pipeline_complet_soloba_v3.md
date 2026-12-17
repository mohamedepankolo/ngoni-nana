# Pipeline complet (ASR réel + moteur de décision) : RobotsMali/soloba-ctc-0.6b-v3

Intention correcte, bout en bout (ASR réel, pas le texte de référence) : **45/60 (75 %)**

Montant exact, bout en bout : **37/51 (73 %)**

Latence ASR moyenne : 0.99 s

## Détail

| id | locuteur | transcription ASR | intention attendue | intention trouvée | montant attendu | montant trouvé |
|---|---|---|---|---|---|---|
| P01 | L01 | ne ka kɛmɛ duuru bɛ mariya min na | client | client ✅ | 2500 | 2500 ✅ |
| P02 | L01 | n ye saba saba f wa bi duuru | vente | None ❌ | 250000 | None ❌ |
| P03 | L01 | n ye tia bɛ fila fere waa saba | vente | vente ✅ | 15000 | 15000 ✅ |
| P04 | L01 | ne ye safunɛ fe kɛmɛ | vente | None ❌ | 500 | None ❌ |
| P05 | L01 | n ye gansa tan f kɛmɛ duuru | vente | None ❌ | 2500 | None ❌ |
| P06 | L01 | ne ye fini tafe kelen feere waa kelen ni kɛmɛ duuru | vente | vente ✅ | 7500 | 7500 ✅ |
| P07 | L01 | n ye sanɔ bɔrɛ kelen san wa duuru | depense | depense ✅ | 25000 | 25000 ✅ |
| P08 | L01 | ne ye sutlu san kɛmɛ fila ni bi duuru | depense | depense ✅ | 1250 | 1250 ✅ |
| P09 | L01 | ne ye sɛ den duuru san waa fila ni kɛmɛ duuru | depense | depense ✅ | 12500 | 12500 ✅ |
| P10 | L01 | n ye n ka pase sara kɛmɛ ni bi duuru | depense | depense ✅ | 750 | 750 ✅ |
| P11 | L01 | ne ye n ka so sigiyɔrɔ sara dɔrɔmɛ mugan | depense | depense ✅ | 100 | 100 ✅ |
| P12 | L01 | ne ye waa kelen kɛ ka mana foroko san | depense | depense ✅ | 5000 | 5000 ✅ |
| P13 | L01 | ne ka waa fila juru bɛ awwa la | client | client ✅ | 10000 | 10000 ✅ |
| P14 | L01 | ne ka kɛmɛ wolonwula juru min bɛ fanta la a y'o sara | client | client ✅ | 3500 | 3500 ✅ |
| P15 | L01 | ne ka jagokun ye wa ta | capital | capital ✅ | 50000 | None ❌ |
| P16 | L01 | n ye waa naani fara n ka jagokun kan | capital | capital ✅ | 20000 | 20000 ✅ |
| P17 | L01 | ne ye joli de feere nin kalo in na | consultation | consultation ✅ | None | None ✅ |
| P18 | L01 | ne ka juru bɛ mɔgɔ jɔn na | consultation | consultation ✅ | None | None ✅ |
| P19 | L01 | sanɔ bɔrɔ naani de bɛ ne bolo a tɔ la | stock | stock ✅ | None | None ✅ |
| P20 | L01 | n ye saga saba fere waaugan ni duuru | vente | vente ✅ | 125000 | 25 ❌ |
| P01b | L02 | ne ka kɛmɛ duuru bɛ maria min na | client | client ✅ | 2500 | 2500 ✅ |
| P02b | L02 | ne ye saga sa feere bi duuru | vente | vente ✅ | 250000 | 250 ❌ |
| P03b | L02 | ne ye bɔrɛ ti bɔrɛ fila ne y'o f waa saba | vente | None ❌ | 15000 | None ❌ |
| P04b | L02 | ne ye safunɛ fe yen | vente | None ❌ | 500 | None ❌ |
| P05b | L02 | ne ye gan sa feere kɛmɛ duuru | vente | vente ✅ | 2500 | 2500 ✅ |
| P06b | L02 | ne ye f feere a kelen ni kɛmɛ duuru | vente | vente ✅ | 7500 | 2505 ❌ |
| P07b | L02 | ne ye saɔ bɔrɛ kɛ feere wa duuru | depense | vente ❌ | 25000 | 25000 ✅ |
| P08b | L02 | n ye si tulu feere kɛmɛ fila ni bi duuru | depense | vente ❌ | 1250 | 1250 ✅ |
| P09b | L02 | n ye sɛ duuru feere waa fila ni kɛmɛ duuru | depense | vente ❌ | 12500 | 12500 ✅ |
| P10b | L02 | n ye paase sara kɛmɛ ni bi duuru | depense | depense ✅ | 750 | 750 ✅ |
| P11b | L02 | n ye n ka sugu sigiyɔrɔ sara mugan | depense | depense ✅ | 100 | 100 ✅ |
| P12b | L02 | n ye manafroko ni bɛw san | depense | depense ✅ | 5000 | None ❌ |
| P13b | L02 | ne ka waa fila bɛ a juru bɛ a walah | client | client ✅ | 10000 | 10000 ✅ |
| P14b | L02 | fan ta ye kɛmɛ wolonwula sara ne ka juru la | client | client ✅ | 3500 | 3500 ✅ |
| P15b | L02 | ne ka jagokun bɛɛ ye waa tan | capital | capital ✅ | 50000 | 50000 ✅ |
| P16b | L02 | n ye waa naani fara n ka jagokun kan | capital | capital ✅ | 20000 | 20000 ✅ |
| P17b | L02 | ne yɛrɛ ka minan tɔ tora joli nin kalo in na | consultation | consultation ✅ | None | None ✅ |
| P18b | L02 | mɔgɔ jɔn ni jɔn de ka ne ka juru b' olu la | consultation | consultation ✅ | None | None ✅ |
| P19b | L02 | ɛɛ ɲɔ bɛ naani de tora an bolo | stock | stock ✅ | None | None ✅ |
| P20b | L02 | n ye saga saba feere waa mugan ni duuru | vente | vente ✅ | 125000 | 125000 ✅ |
| P01c | L03 | ne ka kɛmɛ duuru bɛ mari min fɛ | client | client ✅ | 2500 | 2500 ✅ |
| P02c | L03 | sanga saba ferelen bɛn na wa biz ma i sɔnna | vente | vente ✅ | 250000 | 15 ❌ |
| P03c | L03 | ne ye tiga bɛ fila fere waa saba | vente | vente ✅ | 15000 | 15000 ✅ |
| P04c | L03 | ne ye safunɛ san | vente | depense ❌ | 500 | None ❌ |
| P05c | L03 | ne ye gan sara tan kɛmɛ duuru | vente | depense ❌ | 2500 | 2500 ✅ |
| P06c | L03 | ne ye fini san waa kelen ni kɛmɛ duuru | vente | depense ❌ | 7500 | 7500 ✅ |
| P07c | L03 | ne ye ɲɔ bɔrɔrɔɛ kelen san wa duuru | depense | depense ✅ | 25000 | 25000 ✅ |
| P08c | L03 | ne ye si tulu san ne ye si tulu kɛmɛ fila ni bi duuru la san | depense | depense ✅ | 1250 | 1250 ✅ |
| P09c | L03 | ne ye sɛ san san waa fila ni kɛmɛ duuru | depense | depense ✅ | 12500 | 12500 ✅ |
| P10c | L03 | ne ye pase sara kɛmɛ ni bi duuru | depense | depense ✅ | 750 | 750 ✅ |
| P11c | L03 | ne ye n sigiyɔrɔ sara d mugan | depense | depense ✅ | 100 | 100 ✅ |
| P12c | L03 | ne ye wa kelen don bɛw la | depense | None ❌ | 5000 | None ❌ |
| P13c | L03 | ne ka waa fila de bɛ' la | client | client ✅ | 10000 | 10000 ✅ |
| P14c | L03 | fant ye ne ka kɛmɛ wolonwula sara | client | depense ❌ | 3500 | 3500 ✅ |
| P15c | L03 | ne ka jagokun tun ye wa tan ye | capital | capital ✅ | 50000 | 50000 ✅ |
| P16c | L03 | ne ye waa naani fa' kan | capital | None ❌ | 20000 | None ❌ |
| P17c | L03 | ne ye joli feere nin kalo in na | consultation | consultation ✅ | None | None ✅ |
| P18c | L03 | ne ka wari bɛ jɔn na | consultation | consultation ✅ | None | None ✅ |
| P19c | L03 | ne ka ɲɔ tɔ ye bɔrɔɛ naani ye | stock | None ❌ | None | None ✅ |
| P20c | L03 | ne ye saga saba feere wa mugan ni duuru | vente | vente ✅ | 125000 | 125000 ✅ |
