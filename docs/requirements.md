# Követelmények

Kitalált értékek, tanulási célra.

| ID | Követelmény | Állapot |
|---|---|---|
| REQ-001 | Bekapcsolás után a pumpa `IDLE` állapotban van, a beadott mennyiség 0 ml. | kész |
| REQ-002 | A sebesség 0,1 és 999,0 ml/h között állítható, a két határérték is érvényes. Minden más értéket a pumpa `InvalidRateError` hibával utasít el, és a korábbi beállítás megmarad. | kész, ellenőrizendő |
| REQ-003 | Az infúzió csak beállított sebességgel indítható. Enélkül `PumpStateError` a válasz, és az állapot nem változik. | kész, ellenőrizendő |
| REQ-004 | Futás közben a beadott mennyiség a sebesség és az eltelt idő szorzata. | 2. lépés |
| REQ-005 | A beállított összmennyiség elérésekor a pumpa leáll, és nem ad be többet. | 2. lépés |
| REQ-006 | Elzáródás jelzésekor a pumpa azonnal leáll és `ALARM` állapotba kerül. Innen csak nyugtázás után indítható újra. | 3. lépés |
