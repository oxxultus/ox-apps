from pathlib import Path
from html import escape
import os
os.chdir(Path(__file__).resolve().parent.parent)
github='https://github.com/oxxultus/'
def item(name,subtitle,category,platform,version,desc,stack,features,shots,repo='',release='',flow=(),status=''):
 return dict(name=name,subtitle=subtitle,category=category,platform=platform,version=version,desc=desc,stack=stack,features=features,shots=shots,repo=repo,release=release,flow=flow,status=status)
items={
'bettermac':item('BetterMac','Mac 배터리 관리와 팬 제어','유틸리티','macOS 14+','0.6.3',
'화면 상단의 노치에 마우스를 올리고 두 눈을 클릭해 보세요. 배터리를 누르면 충전 상태를, 터빈을 누르면 팬 회전수를 확인할 수 있습니다. 전원에 오래 연결해 둘 때는 충전 상한을 정하고, 조용한 곳에서 작업할 때는 저소음 프리셋을 선택하세요.',
'Swift · SwiftUI · WidgetKit',
[('배터리와 충전 상한','잔량과 온도, 충전 사이클과 충전 추이를 확인하세요. 충전 제어를 지원하는 MacBook에서는 평소에 충전 상한을 80%로 두고 외출 전에 100%로 바꿀 수 있습니다.'),
 ('팬 속도와 온도별 제어','팬별 회전수(RPM)를 확인하고 자동·저소음·균형·최대 모드를 선택하세요. 사용자 프리셋에서는 온도에 따라 팬 속도를 다르게 지정할 수 있습니다.'),
 ('노치 빠른 제어','모양과 노치 설정에서 자주 쓰는 기능만 골라 순서를 바꾸세요. 노치에서 항목을 누르면 바로 아래에 조작부가 펼쳐집니다.'),
 ('데스크탑 위젯','배터리와 팬 상태를 한눈에 보고, 위젯에서 잠자기 방지 타이머를 30분 또는 1시간으로 시작할 수 있습니다.'),
 ('사진 변환','사진을 노치에 놓고 JPEG, PNG, WebP 중 원하는 형식과 저장 위치를 선택하세요. 원본은 그대로 남습니다.'),
 ('기종별 지원 범위','충전 제어와 팬 센서 접근에는 각각 헬퍼 승인이 필요합니다. 팬이 없는 MacBook Air에서는 팬 제어가 표시되지 않습니다. macOS와 펌웨어에 따라 충전 상한이 적용되지 않거나 잔량 보정 중 일시적으로 초과될 수 있습니다.')],
[('notch','노치에서 배터리 상태 확인'),('notch-fan','팬 회전수와 프리셋'),('notch-light','잠자기 방지 타이머'),('appearance','모양과 노치 설정'),('widget-combined','데스크탑 위젯')],github+'ox-bettermac','v0.6.3/BetterMac-0.6.3-arm64.dmg'),
'cadre':item('Cadre','AI 코딩 에이전트 작업 공간','개발 도구','macOS','0.1.67',
'Cadre는 Codex와 Claude Code에 작업을 나눠 맡기고 결과를 한 창에서 검토하는 Mac 앱입니다. 예를 들어 한 에이전트가 테스트를 실행하는 동안 다른 에이전트에게 코드 리뷰를 맡길 수 있습니다. 두 결과를 확인한 뒤 출시를 승인하면 릴리스 노트 작성으로 이어집니다.',
'Electron · React · Rust',
[('프로젝트별 작업 공간','폴더를 열고 프로젝트마다 아이콘과 색상을 지정하세요. 대화 옆에서 Git 변경 사항을 비교하고 터미널과 내장 브라우저로 결과를 확인할 수 있습니다.'),
 ('에이전트별 도구 설정','도구에서 프로젝트와 에이전트를 선택해 스킬, 플러그인, MCP 서버를 연결하세요. 각 에이전트의 로그인과 도구 설정은 따로 관리됩니다.'),
 ('워크플로와 승인','함께 실행할 작업은 나란히 놓고, 두 작업이 끝난 뒤에 승인 단계를 연결하세요. 실행 기록에서 각 단계의 결과를 읽고 승인하거나 보류할 수 있습니다.')],
[('workflow','테스트와 코드 리뷰를 병렬로 연결한 워크플로 편집기'),('review','결과를 확인하고 출시를 승인하거나 보류하는 화면'),('complete','릴리스 노트 작성까지 마친 실행 기록')],github+'ox-cadre','v0.1.67/Cadre-mac-arm64.zip'),
'passage':item('Passage','Mac용 VPN 프로필 관리','유틸리티','macOS 14+','0.1.6',
'Passage는 WireGuard, L2TP/IPsec, Tailscale의 연결 상태를 한 창에 보여주는 Mac 앱입니다. 자주 쓰는 프로필을 즐겨찾기에 모아 두고, 여러 VPN을 함께 쓸 때는 IP 대역이 겹치는지 비교할 수 있습니다.',
'Swift · Rust',
[('프로필 관리','WireGuard 설정 파일을 창에 끌어다 놓으면 저장하기 전에 서버와 허용 IP, DNS를 확인할 수 있습니다.'),
 ('대역 비교','전체 프로필이나 현재 연결된 프로필을 선택하면 IPv4와 IPv6 주소 범위가 겹치는 구간을 보여줍니다.'),
 ('Tailscale 기기 검색','기기 이름이나 IP로 검색하고 온라인 상태인 기기의 주소를 복사할 수 있습니다.')],
[('dashboard','한눈에 보는 VPN 연결 상태'),('profile','WireGuard 연결 경로와 실시간 트래픽'),('compare','프로필 간 IP 대역 비교'),('mesh','Tailscale 기기와 온라인 상태')],github+'ox-passage','v0.1.6/Passage-macOS-arm64.zip'),
'moyeoul':item('Moyeoul','친구와 함께 가꾸는 작은 농장','생활 게임','iOS','',
'모여울은 작은 텃밭에서 시작하는 3D 생활 게임입니다. 농장에서 작물을 수확하고, 작은 차를 타고 시계탑이 있는 마을로 떠나 보세요. 친구와 함께 농장을 가꾸거나 곁을 따라다니는 새와 상점가를 둘러볼 수 있습니다.',
'Unity · C# · iOS',
[('농장 가꾸기','구역마다 주어진 수확 목표를 달성하면 8×8칸씩 땅을 넓힐 수 있어요. 최대 40×40칸의 농장을 원하는 대로 꾸며 보세요.'),('여울 마을 탐험','농장 밖으로 나가 마을 회관과 상점가를 둘러보세요.'),('함께하는 시간','친구와 같은 마을에서 만나 농장 생활을 즐길 수 있습니다.')],
[('play1','모여울 타이틀'),('play3','여울 마을 드라이브'),('play2','농장과 반려 새')]),
'eventdock':item('EventDock','중복 처리에 강한 이벤트 전송','개발 도구','Java','0.4.0',
'주문 저장에는 성공했는데 메시지 발행이 실패하면 어떻게 될까요? EventDock은 업무 데이터와 발행할 이벤트를 함께 저장하고, 소비자가 같은 이벤트를 다시 받아도 중복 처리하지 않도록 돕는 Java 라이브러리입니다.',
'Java · PostgreSQL · Kafka · Spring Boot',
[('Transactional outbox','업무 데이터와 발행할 이벤트를 하나의 트랜잭션에 기록합니다.'),('Idempotent inbox','같은 주문 이벤트가 두 번 도착하면 처리 이력을 확인합니다. 재전송 때문에 후속 작업이 중복 실행되는 일을 줄입니다.'),('모듈 선택','발행 측과 소비 측의 처리 방식을 독립적으로 선택하세요. Spring Boot 프로젝트에서는 스타터와 PostgreSQL, Kafka를 조합해 시작할 수 있습니다.')],
[],github+'EventDock',flow=[('Outbox','업무 데이터와 이벤트 저장'),('Kafka','저장한 이벤트 전달'),('Inbox','중복 확인 후 처리')]),
'lastdish':item('LastDish','우리 동네 마감팩 예약과 픽업','푸드 서비스','모바일 · 웹','',
'영업이 끝나기 전, 매장에서 남은 음식을 묶어 할인된 가격의 마감팩으로 등록합니다. 퇴근길에 지도를 열어 가까운 가게를 찾고, 수량과 픽업 시간을 확인한 뒤 예약하세요. 매장에서 픽업 코드를 보여주면 주문한 음식을 받을 수 있습니다.',
'React Native · Expo · Spring Boot · PostgreSQL · Kafka',
[('주변 매장 찾기','지도에서 가까운 매장을 찾고 남은 수량과 픽업 시간을 확인합니다.'),('마감팩 예약','원하는 상품을 장바구니에 담아 결제하고 주문 내역에서 픽업 코드를 확인합니다.'),('매장 관리','판매자는 준비한 수량을 등록하고 주문 확인, 픽업 처리, 정산까지 이어서 진행합니다.')],
[('buyer-home','주변 매장'),('buyer-map','지도 탐색'),('buyer-product-detail','마감팩 상세'),('buyer-cart','장바구니'),('buyer-orders','주문 내역')],'https://github.com/prgrms-be-adv-devcourse/beadv7_7_Congcongpodpod_BE'),
'velo':item('Velo','AI로 만드는 프로젝트 개발 환경','개발 도구','웹 서비스','',
'Velo는 만들고 싶은 웹 서비스를 글로 설명하면 프로젝트 구조와 소스 코드를 생성하는 개발 도구입니다. 예를 들어 할 일 목록 앱을 요청하고 React를 선택하면, 생성된 파일을 트리에서 열어 코드가 어떻게 구성됐는지 확인할 수 있습니다. 빌드 중에는 현재 단계와 로그가 실시간으로 표시됩니다.',
'Java · Spring Boot · FastAPI · Docker',
[('프로젝트 생성','React, Vue, Next.js, Spring Boot 등 만들고 싶은 서비스에 맞는 구성을 선택합니다.'),('빌드 상태 확인','격리된 환경에서 빌드를 실행하고 진행 로그를 실시간으로 확인합니다.'),('결과 탐색','생성된 폴더와 파일을 트리로 살펴보고 각 파일의 내용을 확인합니다.')],[],flow=[('요청','서비스와 기술 선택'),('생성','파일과 코드 작성'),('빌드','실행 결과 확인')])
}
release_ids={'bettermac':1495728684,'cadre':1508042578,'passage':1514781351}
apps=['bettermac','cadre','passage','moyeoul']
projects=['lastdish','velo','eventdock']
keys=apps+projects
def icon(k,base):
 return f'<span class="icon {k}"><img src="{base}{k}/icon.png" alt=""></span>'
def tile(k,base):
 d=items[k]
 terms=escape(' '.join([d['category'],d['platform'],d['stack'],d['desc'],*[v[0] for v in d['features']]]))
 return f'<a class="tile" data-search="{terms}" href="{base}{k}/">{icon(k,base)}<span><strong>{d["name"]}</strong><small>{d["subtitle"]}</small></span><b>보기</b></a>'
def page(title,description,content,key=''):
 base='../' if key else './'
 return f'''<!doctype html>
<html lang="ko"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Oxxultus</title><meta name="description" content="{escape(description)}">
<link rel="icon" href="{base}{key+'/icon.png' if key else 'cat.svg'}">
<link rel="stylesheet" href="{base}store.css"><script defer src="{base}store.js"></script>
</head><body>
<header><nav><a class="brand" href="{base}">Oxxultus<span>.</span></a><a href="{base}#apps">Apps</a><a href="{base}#projects">Projects</a><a class="profile" href="https://github.com/oxxultus">GitHub ↗</a></nav></header>
<main>{content}</main>
<footer><a href="{base}">Oxxultus</a><a href="https://oxxultus.github.io/ox-resume/">Portfolio ↗</a><a href="mailto:oxxultus@gmail.com">Email ↗</a></footer>
</body></html>'''
def listing(section,group,base):
 return f'<section id="{section.lower()}"><h2>{section}</h2><div class="grid">'+''.join(tile(k,base) for k in group)+'</div></section>'
home='''<div class="headline"><div><h1>Apps &amp; Projects</h1><input type="search" aria-label="앱과 프로젝트 검색" placeholder="이름 또는 기능 검색"></div><img src="cat.svg" alt=""></div>
<div class="featured">
<a href="bettermac/" class="feature mac"><strong>BetterMac</strong><span>노치에서 충전 상한과 팬 속도 조절</span><picture><source media="(prefers-color-scheme: dark)" srcset="bettermac/notch.png"><img src="bettermac/notch-light.png" alt=""></picture></a>
<a href="moyeoul/" class="feature village"><strong>Moyeoul</strong><span>친구와 함께하는 여울 마을 이야기</span><img src="moyeoul/play3.png" alt=""></a>
</div>'''
home+=listing('Apps',apps,'./')+listing('Projects',projects,'./')+'<p role="status" hidden>검색 결과가 없습니다. 다른 이름이나 기능으로 검색해 보세요.</p>'
Path('index.html').write_text(page('앱과 프로젝트','Oxxultus의 앱과 프로젝트를 둘러보세요.',home))
for key,d in items.items():
 name=d['name']
 group='Apps' if key in apps else 'Projects'
 action=''
 if d['release']:
  archive=d['release'].rsplit('.',1)[-1].upper()
  action=f'<a class="primary" data-archive="{archive}" data-release-repo="{d["repo"].split("github.com/")[1]}" data-repo-id="{release_ids[key]}" href="{d["repo"]}/releases/download/{d["release"]}">다운로드</a><small>Apple Silicon · {archive}</small>'
 elif d['repo']:
  action=f'<a class="primary" href="{d["repo"]}">GitHub에서 보기 ↗</a>'
 else:
  action='<a class="primary" href="#about">자세히 보기</a>'
 content=f'''<a class="back" href="../#{group.lower()}">‹ &nbsp;{group}</a>
<div class="intro">{icon(key,'../')}<div><h1>{name}</h1><p>{d['subtitle']}</p><div class="actions">{action}</div></div><button id="share" aria-label="페이지 공유">공유 ↗</button></div>
<div id="notice" role="status"></div>'''
 meta=[('유형',group[:-1]),('카테고리',d['category']),('플랫폼',d['platform'])]
 if d['status']:meta.append(('상태',d['status']))
 elif d['version']:meta.append(('버전',d['version']))
 elif key=='moyeoul':meta.append(('언어','한국어'))
 else:meta.append(('개발',d['stack'].split(' · ')[0]))
 content+='<dl>'+''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in meta)+'</dl>'
 if d['shots']:
  cards=''
  for img,label in d['shots']:
   caption=f'<span>{label}</span>' if key in ('cadre','passage') else ''
   cards+=f'<button class="shot" aria-label="{label} 확대"><img src="{img}.png" alt="{label}">{caption}</button>'
  content+=f'''<section class="gallery {key}"><div class="head"><h2>미리보기</h2><div class="arrows"><button aria-label="이전 화면">‹</button><button aria-label="다음 화면">›</button></div></div><div class="rail">{cards}</div></section>
<dialog aria-label="화면 확대"><button class="close" aria-label="닫기">×</button><img alt=""><div><button aria-label="이전 이미지">‹</button><span></span><button aria-label="다음 이미지">›</button></div></dialog>'''
 if d['release']:
  content+='''<section id="release" hidden>
<div class="head"><h2>새로운 기능</h2><a href="">릴리스 노트 ↗</a></div>
<small><time></time></small><p></p>
</section>'''
 if d['flow']:
  content+='<section><h2>작동 방식</h2><ol class="flow">'+''.join(f'<li><small>0{i}</small><strong>{a}</strong><p>{b}</p></li>' for i,(a,b) in enumerate(d['flow'],1))+'</ol></section>'
 content+=f'<section id="about"><h2>소개</h2><p>{d["desc"]}</p><div class="details">'+''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in d['features'])+'</div></section>'
 content+=f'<section><h2>정보</h2><div class="info"><span>사용 기술</span><strong>{d["stack"]}</strong></div>'
 if d['repo']:content+=f'<a class="info" data-source href="{d["repo"]}"><span>소스 코드</span>GitHub ↗</a>'
 if d['release']:content+=f'<a class="info" data-history href="{d["repo"]}/releases"><span>버전 기록</span>릴리스 보기 ↗</a>'
 content+='</section>'+listing('다른 앱과 프로젝트',[keys[(keys.index(key)+j)%len(keys)] for j in (1,2,3)],'../')
 Path(key,'index.html').write_text(page(name,d['subtitle'],content,key))
