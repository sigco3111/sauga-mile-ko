import io, sys, pathlib

R = []

def edit(path, pairs):
    p = pathlib.Path(path)
    s = p.read_text(encoding='utf-8')
    for old, new in pairs:
        n = s.count(old)
        if n == 0:
            if new in s:
                continue
            print(f'!! {path}: missing: {old[:70]}')
            sys.exit(1)
        s = s.replace(old, new)
    p.write_text(s, encoding='utf-8')
    print(f'ok {path} ({len(pairs)})')

KOFONT = '"Sofia Sans Extra Condensed","Malgun Gothic","Apple SD Gothic Neo","Noto Sans KR",sans-serif'

edit('src/rig.js', [
    ("export const SF='\"Sofia Sans Extra Condensed\"'", "export const SF='" + KOFONT + "'"),
])
edit('src/comic.js', [
    ("const SF='\"Sofia Sans Extra Condensed\"'", "const SF='" + KOFONT + "'"),
    ("d.innerHTML='<div class=\"sk\">SKIP</div>'", "d.innerHTML='<div class=\"sk\">건너뛰기</div>'"),
    ("this.sk.textContent=this.touch?'TAP':'PRESS ANY KEY'", "this.sk.textContent=this.touch?'탭':'아무 키나 누르세요'"),
])
edit('src/volt.js', [("R.name='VOLT';R.say='HITS INSTANTLY'", "R.name='볼트';R.say='즉발 가속'")])
edit('src/moose.js', [("R.name='MOOSE';R.say='SHOVES TRAFFIC'", "R.name='무스';R.say='차를 밀어낸다'")])
edit('src/slider.js', [("R.name='SLIDER';R.say='GOES SIDEWAYS'", "R.name='슬라이더';R.say='옆으로 미끄러진다'")])

edit('src/sign.js', [
    ("x.fillText('BEAT THE ARCHITECT',0,0,960)", "x.fillText('아키텍트를 이겨라',0,0,960)"),
    ("this.touch?'TAP TO START':'PRESS ANY KEY'", "this.touch?'탭하여 시작':'아무 키나 누르세요'"),
    ("B('play','PLAY',", "B('play','플레이',"),
    ("B('who','WHO IS ARCHITECT?',", "B('who','아키텍트는 누구?',"),
    ("L=[['ARCHITECT',this.arch]", "L=[['아키텍트',this.arch]"),
    ("const L=[['YOU',r.t,YEL],['ARCHITECT',r.arch,WHT]]", "const L=[['나',r.t,YEL],['아키텍트',r.arch,WHT]]"),
    ("txt(x,win?'YOU BEAT':'ARCHITECT',W/2,132,112,W*.92,win?TL:RD);txt(x,win?'THE ARCHITECT'+by:'WINS'+by,W/2,262,92,W*.90,win?TL:RD)",
     "txt(x,win?'아키텍트를':'아키텍트',W/2,132,112,W*.92,win?TL:RD);txt(x,win?'이겼다'+by:'승리'+by,W/2,262,92,W*.90,win?TL:RD)"),
    ("btn('again','AGAIN',W/2,800,800,150);btn('share',r.sent||'SHARE',300,968,440,110);btn('menu','MENU',724,968,350,110)",
     "btn('again','다시',W/2,800,800,150);btn('share',r.sent||'공유',300,968,440,110);btn('menu','메뉴',724,968,350,110)"),
    ("txt(x,(win?'YOU BEAT THE ARCHITECT':'ARCHITECT WINS')+by,W/2,150,118,W*.94,win?TL:RD);btn('again','AGAIN',400,322,660,164);btn('share',r.sent||'SHARE',232,498,330,100);btn('menu','MENU',578,498,280,100)",
     "txt(x,(win?'아키텍트를 이겼다':'아키텍트 승리')+by,W/2,150,118,W*.94,win?TL:RD);btn('again','다시',400,322,660,164);btn('share',r.sent||'공유',232,498,330,100);btn('menu','메뉴',578,498,280,100)"),
    ("r.rec?'NEW PERSONAL BEST':'YOUR BEST '+r.best.toFixed(2)", "r.rec?'개인 최고 기록':'내 최고 '+r.best.toFixed(2)"),
])

edit('src/road.js', [
    ("text(x,'START',cx+w*.015", "text(x,'출발',cx+w*.015"),
    ("text(x,'BACK',cx+w*.16", "text(x,'뒤로',cx+w*.16"),
    ("text(x,'PICK YOUR RIDE',W/2,H*.77", "text(x,'차를 골라라',W/2,H*.77"),
])

edit('src/look.js', [
    ("$('#pn').textContent=['TURBO','RAM','-1 SECOND'][d]", "$('#pn').textContent=['터보','들이받기','-1초'][d]"),
    ("say(matchMedia('(pointer:coarse)').matches||small?'DRAG TO STEER, TAP ON GO':'SPACE ON GO, THEN SPACE BRAKES',0,5.4)",
     "say(matchMedia('(pointer:coarse)').matches||small?'드래그로 조향, GO에서 탭':'GO에서 스페이스, 이어서 스페이스로 제동',0,5.4)"),
    ("say(`ARCHITECT ${d<0?'-':'+'}${Math.abs(d).toFixed(2)}`", "say(`아키텍트 ${d<0?'-':'+'}${Math.abs(d).toFixed(2)}`"),
    ("say(f<AR?'ARCHITECT IS BEATEN':`ARCHITECT +${(f-AR).toFixed(2)}`", "say(f<AR?'아키텍트를 이겼다':`아키텍트 +${(f-AR).toFixed(2)}`"),
])

edit('src/look.html', [
    ('<html lang="en">', '<html lang="ko">'),
    ('<title>Sauga Mile: Beat the Architect</title>', '<title>사우가 마일: 아키텍트를 이겨라</title>'),
    ('content="Sauga Mile"><meta name="description" content="One mile of Burnhamthorpe Road at one in the morning. Beat the Architect.">',
     'content="사우가 마일"><meta name="description" content="새벽 한 시, 번햄손 로드 1마일. 아키텍트를 이겨라.">'),
    ('<meta property="og:title" content="Sauga Mile: Beat the Architect"><meta property="og:description" content="One mile of Burnhamthorpe Road at one in the morning. Beat the Architect.">',
     '<meta property="og:title" content="사우가 마일: 아키텍트를 이겨라"><meta property="og:description" content="새벽 한 시, 번햄손 로드 1마일. 아키텍트를 이겨라.">'),
    ('aria-label="Three race cars at a red light under the twisting M City towers. Press PLAY, pick a car, choose paint and stripes, press START. Keys: Enter, arrows, Escape"',
     'aria-label="비틀린 M 시티 타워 아래 신호등 앞에 선 세 대의 경주차. 플레이를 누르고 차와 색·줄무늬를 고른 뒤 출발을 누르세요. 키: Enter, 방향키, Escape"'),
    ('aria-label="Sound"', 'aria-label="소리"'),
    ('<a href="about/">ABOUT</a>', '<a href="about/">소개</a>'),
    ('© OpenStreetMap<span> contributors</span>', '© OpenStreetMap<span> 기여자</span>'),
    ("const L=['WRAPPING SHAWARMA','SHAKING BUBBLE TEA','SCOOPING ICE CREAM','TURNING UP BILLY TALENT','ASKING THE GEESE TO MOVE','TWISTING THE TOWERS','BOILING RAMEN. MORE RAMEN.','CIRCLING FOR PARKING','ADDING ONE MORE CONDO','CLOSING A LANE FOR NO REASON','PUTTING MILK IN A BAG','FOLDING SAMOSAS']",
     "const L=['샤와르마 말기','버블티 흔들기','아이스크림 푸기','빌리 탤런트 볼륨 올리기','거위에게 비켜 달라고 하기','타워 비틀기','라면 끓이기. 라면 더.','주차 자리 빙빙 돌기','콘도 하나 더 올리기','이유 없이 차선 막기','우유를 봉지에 담기','사모사 접기']"),
])
print('done')
