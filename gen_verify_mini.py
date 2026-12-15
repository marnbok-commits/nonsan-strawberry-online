#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""미니앱 index.html → 검증용 임시 페이지(verify-mini.html) 생성"""
import sys

src = open('/workspace/mini-apps/nonsan-strawberry-expo/index.html', encoding='utf-8').read()
v = src

v = v.replace('<title>논산 딸기 훔치기</title>',
"""<title>[검증] 논산 딸기 훔치기 미니앱 — 잼 구역 · 도감</title>""", 1)

# 시작 위치를 잼 구역 앞으로
v = v.replace("Object.assign(p1, { x: 200, y: isTwo ? 250 : 350,",
              "Object.assign(p1, { x: 5520, y: 330,", 1)

# 시작 시 기지·가방 아이템, 잼 소지, 트랩 심기
v = v.replace("""    if (!isTwo) loadSingleSave();
    dexScanOwned();""",
"""    if (!isTwo) loadSingleSave();
    p1.base = [
      { name: '설향', img: 'berry', inc: 15, weight: 0.05, hold: 0.35 },
      { name: '🥛 딸기우유', img: 'milk_pink', inc: 2200, weight: 0.30, hold: 0.80 },
      { name: '👑 로얄 딸기케이크', img: 'royal_cake', inc: 2000000, weight: 0.80, hold: 1.55 }
    ];
    p1.carrying = { name: '🍓 수제 딸기잼', img: 'jam_berry', inc: 3500000, weight: 0.85, hold: 1.70, zoneIdx: 15 };
    jamTraps = [{ x: p1.x - 10, y: p1.y, r: 40, life: 90, seed: 1.1 }];
    cam.x = p1.x - 300;
    dexScanOwned();""", 1)

if 'p1.x = 5520' in v or 'Object.assign(p1, { x: 5520' not in v:
    print('seed block failed')
    sys.exit(1)
open('/workspace/online-game/verify-mini.html', 'w', encoding='utf-8').write(v)
print('verify-mini.html written', len(v))
