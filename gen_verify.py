#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""index.html → 검증용 임시 페이지(verify-jam.html) 생성 — 잼 구역·트랩·도감 화면 확인용"""
import sys

src = open('index.html', encoding='utf-8').read()
v = src

v = v.replace('<title>논산 딸기 훔치기 온라인</title>',
"""<title>[검증] 논산 딸기 훔치기 — 잼 구역 · 도감</title>
<script>try{localStorage.setItem('ns_on_dex', JSON.stringify({'설향':12,'비타베리':4,'딸기우유':7,'👑 로얄 딸기케이크':2,'🍓 수제 딸기잼':3,'🍯 황금 딸기잼':1}));localStorage.setItem('ns_on_money','9000000');localStorage.setItem('ns_on_slots','16');}catch(e){}</script>""", 1)

v = v.replace("let player = { x: 200, y: 350, z: 0,", "let player = { x: 5520, y: 330, z: 0,", 1)

v = v.replace("""    dexScanOwned();
  }""",
"""    player.base = [
      { name: '설향', img: 'berry', inc: 15, weight: 0.05, hold: 0.35 },
      { name: '🥛 딸기우유', img: 'milk_pink', inc: 2200, weight: 0.30, hold: 0.80 },
      { name: '🧁 딸기 컵케잌', img: 'cupcake', inc: 150000, weight: 0.50, hold: 1.20 },
      { name: '👑 로얄 딸기케이크', img: 'royal_cake', inc: 2000000, weight: 0.80, hold: 1.55 }
    ];
    player.bag = [{ name: '🍓 수제 딸기잼', img: 'jam_berry', inc: 3500000, weight: 0.85, hold: 1.70 }];
    player.jamSlowTimer = 20;
    jamTraps = [
      { x: player.x - 150, y: player.y - 50, r: 36, life: 90, seed: 1.2 },
      { x: player.x - 250, y: player.y + 70, r: 32, life: 90, seed: 3.4 },
      { x: player.x - 330, y: player.y - 90, r: 38, life: 90, seed: 5.1 },
      { x: player.x - 420, y: player.y + 30, r: 34, life: 90, seed: 2.3 }
    ];
    cam.x = player.x - 300;
    dexScanOwned();
  }""", 1)

if 'verify-jam' not in v and 'player.jamSlowTimer = 20' not in v:
    print('seed block failed')
    sys.exit(1)
open('verify-jam.html', 'w', encoding='utf-8').write(v)
print('verify-jam.html written', len(v))
