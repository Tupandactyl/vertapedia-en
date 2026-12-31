"""한국어 화면 문구 → 영어. 긴 것부터 바꾼다."""
RANK_JS = {'o: "목"': 'o: "Order"', 'u: "아목"': 'u: "Suborder"', 'i: "하목"': 'i: "Infraorder"', 'v: "소목"': 'v: "Parvorder"', 'p: "상과"': 'p: "Superfamily"', 'f: "과"': 'f: "Family"', 's: "아과"': 's: "Subfamily"',
           'sf: "아과"': 'sf: "Subfamily"', 'g: "속"': 'g: "Genus"', 'h: "아속"': 'h: "Subgenus"', 'sp: "종"': 'sp: "Species"', 's: "종"': 's: "Species"',
           'A: "조류"': 'A: "Birds"', 'R: "파충류"': 'R: "Reptiles"', 'X: "파충류(조류 포함)"': 'X: "Reptiles (incl. birds)"'}
S = {}
S["head"] = {
    "이름 찾기 (한글·학명·초성)": "Search names", 'aria-label="이름 찾기"': 'aria-label="Search names"', "무작위 종 문서": "Random species", "무작위 종": "Random", 'aria-label="메뉴"': 'aria-label="Menu"',
    '<a href="find.html">분류군</a>': '<a href="find.html">Taxa</a>', '<a href="region.html">지역</a>': '<a href="region.html">Regions</a>', '<a href="review.html">명칭 기준</a>': "",
    'title="맨 위로"': 'title="Back to top"', 'aria-label="분류군"': 'aria-label="Taxa"', "</span> 분류군</button>": "</span> Taxa</button>", "불러오는 중입니다.": "Loading…",
    '<link rel="stylesheet" href="comments.css">\n': "", '<link rel="preconnect" href="https://api.vertapedia.org" crossorigin>\n': "",
    "세계 척추동물 온라인 사전": "Vertebrates of the World"}
S["misc"] = {"무작위 종 문서를 여는 중입니다.": "Opening a random species…", "이름 찾기 · 분류군": "Browse taxa", "Random species를 여는 중입니다.": "Opening a random species…"}
S["theme"] = {'{ url: "https://en.vertapedia.org/", lang: "en", label: "English", title: "영문판으로 보기 (English)" }': '{ url: "https://vertapedia.org/", lang: "ko", label: "\\uD55C\\uAD6D\\uC5B4", title: "Korean edition" }',
              "◐ 자동": "◐ Auto", "☀ 밝게": "☀ Light", "☾ 어둡게": "☾ Dark", '"화면 모드: "': '"Theme: "', " (누르면 바뀜)": " (click to change)",
              '"대표 사진 고르기 (관리자)"': '""', '"대표 사진"': '""'}
S["tree"] = {**RANK_JS, ' title="모식종: ': ' title="Type species: ', 'title="사진 있음"': 'title="Has photos"', "펼치기": "Expand", '"접기"': '"Collapse"',
             "끌어서 너비 조절 · 두 번 누르면 처음 너비로": "Drag to resize, double-click to reset", "분류군 창 너비": "Panel width", 'aria-label="분류군 보기"': 'aria-label="View"',
             '">서랍</button>': '">Ranks</button>', '">분기도</button>': '">Phylogeny</button>', "분류군 찾기": "Find a taxon", '"분기도 무리"': '"Tree"', '"전체"': '"All"', '? "종" :': '? "Species" :',
             "분기도를 불러오는 중…": "Loading tree…", "분기도를 불러오지 못했습니다.": "The tree could not be loaded.", '"종</small>"': '" species</small>"',
             # 영명이 없으면 학명을 두 번 적지 않는다
             "'<span class=\"torig\"><i>' + esc(sci) + \"</i></span></a>\"": "(n[1] ? '<span class=\"torig\"><i>' + esc(sci) + \"</i></span>\" : \"\") + \"</a>\""}
S["phylo"] = {**RANK_JS, " · 단계통 아님": " · not monophyletic", " · 이 무리는 단계통이 아님(다른 곳에도 나뉘어 있음)": " · not monophyletic (split across the tree)",
              " · 유전자 자료가 없어 위치를 추정해 둔 종": " · no genetic data; position estimated", 'aria-label="분기도"': 'aria-label="Phylogeny"', "백만 년 전": "million years ago", 'aria-label="끝 단계"': 'aria-label="Tip rank"',
              "선형 시간": "Linear time", '">주황</span> 단계통 아님': '">Orange</span> not monophyletic', "유전자 자료 없음(위치 추정)": "no genetic data (position estimated)",
              "분기도를 불러오는 중…": "Loading tree…", "분기도 자료를 불러오지 못했습니다.": "The tree could not be loaded.",
              "출처:": "Source:", "유린목": "Squamata:", "거북목": "Testudines:", "악어목": "Crocodylia:", "인룡류": "Lepidosauria:", "뿌리": "root:", "주룡류": "Archosauria:"}
S["suggest"] = {**RANK_JS, "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ": "", "/^[ㄱ-ㅎ]+$/": "/^$a/", '"북한 동물명"': '""', '"국내 관용명"': '""', '"국가기관 지정명"': '""', '"아종"': '""', "min-width:18px": "min-width:52px"}
S["index"] = {
    "https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@700&text=": "https://fonts.googleapis.com/css2?family=Noto+Serif:wght@700&x=", '"Noto Serif KR"': '"Noto Serif"',
    "이름·학명·영명·초성": "Species or family", "<button>찾기</button>": "<button>Search</button>", 'aria-label="바로가기"': 'aria-label="Shortcuts"',
    '#drawer">분류군</a>': '#drawer">Taxa</a>', '#phylo">계통수</a>': '#phylo">Phylogeny</a>', '<a href="region.html">지역</a>': '<a href="region.html">Regions</a>',
    '과별로 둘러보기<a class="all" href="find.html">분류군 전체 ›</a>': 'Browse by family<a class="all" href="find.html">All taxa ›</a>', 'aria-label="동물군"': 'aria-label="Group"', 'aria-label="앞으로"': 'aria-label="Previous"', 'aria-label="뒤로"': 'aria-label="Next"',
    "<h2>최근 바뀐 문서</h2>": "<h2>Critically Endangered, found in one country</h2>",
    '최근 명칭 제안<a class="all" href="review.html">명칭 기준 ›</a>': 'Countries with the most endemics<a class="all" href="region.html">All regions ›</a>',
    '한국에서 기록된 종 <span id="krn" style="font-size:14px;font-weight:500;color:var(--muted)"></span><a class="all" href="region.html?r=KR">모두 보기 ›</a>': 'Only in <span id="krn"></span><a class="all" id="krall" href="region.html">See all ›</a>',
    'title="무작위로 다시 섞기">섞기</button>': 'title="Show another country">Another country</button>', 'title="과를 무작위로 다시 섞기">섞기</button>': 'title="Shuffle families">Shuffle</button>',
    "}종</span></a>`).join": "} species</span></a>`).join", ">조류 ${n(D.famn.A)}과<": ">Birds ${n(D.famn.A)}<", ">파충류 ${n(D.famn.R)}과<": ">Reptiles ${n(D.famn.R)}<",
    # 아래 칸: 바뀐 문서·명칭 제안·한국 기록종 대신 위급종·고유종 많은 나라·한 나라 고유종
    "const KIND={n:'새 한국어 설명',r:'설명 개정',c:'바뀐 국명 반영'};": "",
    "D.recent.map(e=>row(e,KIND[e.k]||KIND.n)).join('')": "mix(D.cr).slice(0,8).map(e=>row(e,esc(e.at))).join('')",
    "${tag==='편집진 제안'&&e.en?`<i> · ${esc(e.en)}</i>`:''}": "",
    "D.props.map(e=>row(e,'편집진 제안')).join('')": "D.top.map((c,i)=>`<a class=\"tp\" href=\"region.html?r=${c.id}&t=e\"><b>${esc(c.name)}</b><span>${n(c.n)}</span></a>`).join('')",
    "$('krn').textContent=n(C.kr)+'종';": "let ei=Math.floor(Math.random()*D.en.length);",
    "const krDraw=()=>{$('kr').innerHTML=mix(D.kr).slice(0,24)": "const krDraw=()=>{const c=D.en[ei=(ei+1)%D.en.length];$('krn').textContent=c.name;$('krall').href='region.html?r='+c.id+'&t=e';$('kr').innerHTML=c.sp",
    "</style>\n<body class=\"home\">": ".tp{display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid var(--line);font-size:16px}.tp span{color:var(--muted)}.tp:hover b{text-decoration:underline}@media (max-width:640px){#props{display:block}.tp:nth-child(n+7){display:none}.tp{font-size:15px}}\n@media (min-width:900px){#kr{display:grid;grid-template-rows:auto auto;grid-auto-flow:column;grid-auto-columns:150px;gap:16px 10px}}\n</style>\n<body class=\"home\">",
    '<span class="en">${esc(T.en)}</span>': '<span class="en"></span>'}
S["find"] = {
    '<a href="https://github.com/Tupandactyl/vertapedia">GitHub</a>': "", "국명·학명·영명·초성 (예: 두견이, ㄷㄹㅁ, Gekko)": "Common or scientific name (e.g. kingfisher, Gekko)", 'aria-label="동물군"': 'aria-label="Group"',
    'data-g="">전체<': 'data-g="">All<', 'data-g="A">조류<': 'data-g="A">Birds<', 'data-g="R">파충류<': 'data-g="R">Reptiles<', "목록을 Loading…": "Loading…", ">더 보기</button>": ">Show more</button>",
    "학명은 eBird/Clements·AviList(조류)와 The Reptile Database(파충류)를 따릅니다. 조류 국명은 한국조류목록 2025 → 편집진 합의 → 편집진 제안 순으로 씁니다. 파충류 국명은 한국양서파충류학회 2025 → 편집진 합의 순입니다. 국명이 없으면 영명을 표시합니다. 북한 동물명은 국립생물자원관 「국가 생물종 목록집(북한지역 척추동물)」(2012)을 따릅니다.": "Taxonomy follows AviList for birds and The Reptile Database for reptiles.",
    "편집진 시트는 약 15분마다 확인하며, 변경을 처음 감지하면 1시간 안에 최신 내용을 반영합니다. ": "", "`마지막 갱신: ${META.built}`": "`Last updated ${META.built}`",
    "<span>조류 <b>": "<span>Birds <b>", "<span>파충류 <b>": "<span>Reptiles <b>", "</b>종 · 국명 <b>${s.AVES.named.toLocaleString()}</b> · 사진 <b>": "</b> species · with photos <b>", "</b>종 · 국명 <b>${s.REPTILIA.named.toLocaleString()}</b> · 사진 <b>": "</b> species · with photos <b>",
    " · 번역 <b>${s.AVES.translated.toLocaleString()}</b>": "", " · 번역 <b>${s.REPTILIA.translated.toLocaleString()}</b>": "",
    "const ST={kos:'한국조류목록 2025',kshr:'한국양서파충류학회 2025',consensus:'편집진 합의',proposal:'편집진 제안',none:'국명 없음',split:'국명 없음',kos_held:'보류종 국명',derived:'과 국명에서 만든 이름'};": "const ST={};",
    '<span class="st ${st}">${ST[st]||st}</span>': "", "{o:'목',u:'아목',p:'상과',f:'과',sf:'아과',g:'속',h:'아속',s:'종'}": "{o:'Order',u:'Suborder',p:'Superfamily',f:'Family',sf:'Subfamily',g:'Genus',h:'Subgenus',s:'Species'}",
    "'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'": "''", "/^[ㄱ-ㅎ]+$/": "/^$a/", "['북한 동물명','국내 관용명','국가기관 지정명']": "[]", "'북한 동물명'": "''", "'국내 관용명'": "''", "'국가기관 지정명'": "''",
    "${hits.length.toLocaleString()}건": "${hits.length.toLocaleString()} results", 'title="사진 있음"': 'title="Has photos"', "검색 결과 없음 · 학명·영명·초성(ㄷㄹㅁ)으로도 검색": "No matches", "목록을 불러오지 못했습니다. 새로고침해 주세요.": "The list could not be loaded. Please refresh."}
S["region"] = {
    "<h1>지역으로 찾기</h1><p class=\"sub\">지도나 목록에서 나라·지역을 고르면 그곳의 조류·파충류를 봅니다. 숫자는 자생종 수.</p>": "<h1>Regions</h1><p class=\"sub\">Pick a country or region to see its birds and reptiles. Numbers are native species.</p>",
    "<title>지역으로 찾기": "<title>Regions", "' · 지역 · Vertapedia'": "' · Regions · Vertapedia'", "지도를 Loading…": "Loading map…", 'aria-label="세계 지도"': 'aria-label="World map"', 'aria-label="확대"': 'aria-label="Zoom in"', 'aria-label="축소"': 'aria-label="Zoom out"',
    "자생종 적음 <i": "Fewer native species <i", "</i> 많음 · 휠·두 손가락으로 확대": "</i> More · scroll or pinch to zoom", "나라·지역 이름 (예: 일본, 하와이)": "Country or region (e.g. Japan, Hawaii)", 'aria-label="나라·지역 찾기"': 'aria-label="Find a region"',
    "분포: GBIF 야생 기록(eBird·iNaturalist 연구등급·표본)을 나라·지역별로 모아 판정": "Ranges are inferred from GBIF records of wild animals (eBird, iNaturalist research grade, specimens).", "<small>자생종 ${n(tot(byId[c]))}</small>": "<small>${n(tot(byId[c]))} native species</small>",
    "지도를 불러오지 못했습니다.": "The map could not be loaded.", "${n(r.n.e+r.n.m)}종": "${n(r.n.e+r.n.m)}",
    "['m','자생종','이 지역이 원래 서식권인 종(고유종 포함)']": "['m','Native','Species whose natural range includes this region, endemics included']", "['e','고유종','서식국이 모두 이 지역 안에 있는 종']": "['e','Endemic','Species found nowhere else']",
    "['i','이입종','사람에 의해 들어와 정착한 종']": "['i','Introduced','Species brought here by people and now established']", "['r','드문 기록','기록이 적은 종. 길 잃은 개체나 잘못된 기록이 섞여 있을 수 있음']": "['r','Rare records','Species with few records; may include vagrants and misidentifications']",
    "{VU:'취약',EN:'위기',CR:'위급',EW:'야생 절멸',EX:'절멸'}": "{VU:'Vulnerable',EN:'Endangered',CR:'Critically Endangered',EW:'Extinct in the Wild',EX:'Extinct'}", 'title="IUCN 적색목록 ${': 'title="IUCN Red List: ${',
    '<a href="region.html">지역</a> ›': '<a href="region.html">Regions</a> ›', "자생종: 조류 ${n(nA)}종 · 파충류 ${n(nR)}종": "Native species: ${n(nA)} birds · ${n(nR)} reptiles", 'aria-label="갈래"': 'aria-label="Status"',
    'data-g="">전체<': 'data-g="">All<', 'data-g="A">조류<': 'data-g="A">Birds<', 'data-g="R">파충류<': 'data-g="R">Reptiles<', "기록 많은 순": "Most recorded", ">분류 순<": ">Taxonomic<", ">목록<": ">List<", ">사진<": ">Photos<", "이 목록에서 찾기": "Filter this list", ">더 보기</button>": ">Show more</button>",
    "기록 수: 이 지역의 GBIF 야생 기록(eBird·iNaturalist 연구등급·표본) 수. 많을수록 자주 관찰되는 종<br>분류 순: 조류 AviList, 파충류 The Reptile Database 순서": "Records: GBIF records of wild animals in this region (eBird, iNaturalist research grade, specimens).<br>Taxonomic order: AviList for birds, The Reptile Database for reptiles.",
    " · <b>${n(rec)}</b>건": " · <b>${n(rec)}</b> records", "<b>${n(rec)}</b>건": "<b>${n(rec)}</b> records", "'과 미상'": "'Family unknown'", "${n(fc[r[4]])}종": "${n(fc[r[4]])}", "해당하는 종이 없습니다.": "No species here.", "`${n(L.length)}종`": "`${n(L.length)} species`",
    "지역을 찾지 못했습니다.": "Region not found.", ">지역 목록</a>": ">All regions</a>", "!d.dataset.k.includes(q)": "!d.dataset.k.toLowerCase().includes(q.toLowerCase())", "(r[2]||'').includes(q)": "(r[2]||'').toLowerCase().includes(q.toLowerCase())", "(r[5]||'').includes(q)": "(r[5]||'').toLowerCase().includes(q.toLowerCase())"}
S["fam"] = {
    "const ST={kos:'한국조류목록 2025',kshr:'한국양서파충류학회 2025',consensus:'편집진 합의',proposal:'편집진 제안',none:'국명 없음',split:'국명 없음',kos_held:'보류종 국명',derived:'과 국명에서 만든 이름'};": "const ST={};", 'aria-label="시트 순서로 넘기기"': 'aria-label="Previous and next"',
    "‹ 이전 과": "‹ Previous family", "다음 과 ›": "Next family ›", "'조류':'파충류'": "'Birds':'Reptiles'", "if(d.refs.kos)refs.push(['한국조류목록 2025',d.refs.kos]);": "",
    "${d.status==='kos'||d.status==='official'?`${ST[d.status]} 국명 그대로`:'명칭 근거 미기재'}": "", "<h2>아과</h2>": "<h2>Subfamilies</h2>", "모식종: $": "Type species: $", ">모식종</span>": ">Type</span>", "${g.species.length}종": "${g.species.length}", 'title="사진 있음"': 'title="Has photos"',
    '<span class="st ${s[3]}">${ST[s[3]]||s[3]}</span>': "", "'미분류'": "'Unassigned'", "${x.list.length}종": "${x.list.length}", "${x.list.length}속": "${x.list.length}", '<div class="kind">과 FAMILY</div>': '<div class="kind">FAMILY</div>',
    '<span class="st ${d.status}">${ST[d.status]||d.status}</span>': "", "속 ${d.counts.genera} · 종 ${d.counts.species.toLocaleString()} · 국명 ${d.counts.named.toLocaleString()}": "${d.counts.genera} ${d.counts.genera===1?'genus':'genera'} · ${d.counts.species.toLocaleString()} species",
    "<section><h2>명칭 근거</h2>${why}</section>": "", "<h2>포함 속·종</h2>": "<h2>Genera and species</h2>", "“${esc(sci)}” 과를 찾지 못했습니다. <a href=\"find.html\">이름 찾기</a>로 돌아가기": "Family “${esc(sci)}” not found. <a href=\"find.html\">Browse taxa</a>",
    "<b>${esc(g.name||g.sci)}</b>": "<b><i class=\"gn\">${esc(g.sci)}</i></b>"}
_card = '''<div class="card namecard"><h3>국명</h3>
        <div class="big">${d.name?esc(d.name):'—'}</div>
        <span class="st ${d.status}">${ST[d.status]||d.status}</span>
        ${why}
        ${refs.length?`<dl>${refs.map(r=>`<dt>${r[0]}</dt><dd>${r[1].startsWith('<')?r[1]:esc(r[1])}</dd>`).join('')}</dl>`:''}
      </div>'''
_new = '''<div class="card namecard"><h3>Classification</h3>
        <dl>${[['Order',d.order&&esc(d.order.sci)],['Family',d.family&&`<a href="fam/${encodeURIComponent(d.family.sci)}.html">${esc(d.family.sci)}</a>${d.family.en?`<br>${esc(d.family.en)}`:''}`],['Subfamily',d.subfamily&&esc(d.subfamily.sci)],['Genus',d.genus&&`<i>${esc(d.genus.sci)}</i>`],['Subgenus',d.subgenus&&`<i>${esc(d.subgenus.sci)}</i>`],['Described by',d.author&&esc(d.author)],['Synonyms',d.synonyms&&d.synonyms.length&&d.synonyms.map(s=>`<i>${esc(s)}</i>`).join(', ')],['Taxonomy',d.group==='AVES'?'AviList v2026':'The Reptile Database']].filter(x=>x[1]).map(x=>`<dt>${x[0]}</dt><dd>${x[1]}</dd>`).join('')}</dl>
      </div>'''
S["sp"] = {
    _card: _new, "${para(p,d.sci)}": "${paraEn(p,d.sci)}", 'title="${esc(x[0])}">${esc(x[1])}</a>': 'title="${esc(x[3])}">${esc(x[1])}</a>', "  admCover();\n": "",
    "<h2>설명${d.wiki_ko?langTog():''}</h2>": "<h2>Overview</h2>", "return esc(x[5]||'')+(go?`<a href=\"${go}\" title=\"${esc(x[0])}\">${esc(x[1])}</a>`:esc(x[1]));": "const o=x[2]==='S'||x[2]==='g'?`<i>${esc(x[1])}</i>`:esc(x[1]);return esc(x[5]||'')+(go?`<a href=\"${go}\" title=\"${esc(x[3])}\">${o}</a>`:o);", "종 문서 없음 · <b>속(<i>${esc(w.title)}</i>) 문서</b>로 대신함": "No species article; showing the genus article, <b><i>${esc(w.title)}</i></b>", "출처: ": "Source: ", " (판 ${w.revision})": " (revision ${w.revision})", "deed.ko": "deed.en", "위키백과 문서 없음": "No Wikipedia article",
    "원문을 불러오지 못했습니다.": "Could not load the text.", "접기 ▴": "Show less ▴", "더 보기 ▾": "Read more ▾", "’조류’": "", "'조류':'파충류'": "'Birds':'Reptiles'", 'title="모식종: ${': 'title="Type species: ${', '의 모식종">모식종</span>': ' type species">Type species</span>',
    "{EX:'절멸',EW:'야생절멸',CR:'위급',EN:'위기',VU:'취약',NT:'준위협',LC:'관심대상',DD:'정보부족',NE:'미평가'}": "{EX:'Extinct',EW:'Extinct in the Wild',CR:'Critically Endangered',EN:'Endangered',VU:'Vulnerable',NT:'Near Threatened',LC:'Least Concern',DD:'Data Deficient',NE:'Not Evaluated'}",
    'title="IUCN 적색목록 ${': 'title="IUCN Red List: ${', "'작자 미상'": "'Unknown author'", "CC0 (저작권 없음)": "CC0", "} 사진 ${i+1}": "} photo ${i+1}", "여러 장 보기": "Show several", "한 장씩 보기": "One at a time", "'사진 없음':'사진 준비 중'": "'No photo':'Photo pending'",
    "‹ 이전 종": "‹ Previous", "다음 종 ›": "Next ›", "'이전 종':'다음 종'": "'Previous species':'Next species'", 'aria-label="시트 순서로 넘기기"': 'aria-label="Previous and next"',
    'aria-label="공유" title="공유"': 'aria-label="Share" title="Share"', ">링크 복사<": ">Copy link<", ">명칭 복사<": ">Copy name<", "'링크를 복사했습니다':'명칭을 복사했습니다'": "'Link copied':'Name copied'",
    "<h3>아종</h3>": "<h3>Subspecies</h3>", " ${esc(s.ko)}": "", "<h3>더 보기</h3>": "<h3>Elsewhere</h3>", "eBird 종 정보 ↗</a><small>분포 지도, 관찰 기록": "eBird ↗</a><small>Range map, sightings", "Macaulay Library 사진 ↗</a><small>eBird 사진·소리": "Macaulay Library ↗</a><small>Photos and sounds",
    "코넬대 종 해설 (구독)": "Species account (subscription)", "<small>분류, 분포, 문헌": "<small>Taxonomy, range, literature", "<small>관찰 기록, 사진": "<small>Sightings, photos", "영문 위키백과 ↗": "Wikipedia ↗",
    "}” 종을 찾지 못했습니다. <a href=\"find.html\">이름 찾기</a>로 돌아가기": "}” not found. <a href=\"find.html\">Browse taxa</a>", "'분류 경로 전체 보기'": "'Show full classification'",
    "<h3 class=\"iucnh\">보전 현황 <span>Conservation status</span></h3>": "<h3 class=\"iucnh\">Conservation status</h3>", 'aria-label="IUCN 적색목록 ': 'aria-label="IUCN Red List: ', "' · 야생절멸 가능성':' · 절멸 가능성'": "' · possibly extinct in the wild':' · possibly extinct'", " — 등급 칸 밖(평가 자료 부족)": " — too little data to assess",
    "<b>${IUCN[c]}</b> <i>${IUCN_EN[c]}</i>": "<b>${IUCN[c]}</b>", "외 ${m.length-FEW}곳": "${m.length-FEW} more", ">이입: $": ">Introduced: $", "<h3>분포$": "<h3>Range$", "분포 지도. 누르면 ${d.inat?'iNaturalist':'GBIF'} 관찰 지도로 갑니다": "Range map. Opens the ${d.inat?'iNaturalist':'GBIF'} map",
    "</span>서식국가 ${d.dist.mn.toLocaleString()}건": "</span>Native: ${d.dist.mn.toLocaleString()} records", "</span>이입국가 ${d.dist.inn.toLocaleString()}건": "</span>Introduced: ${d.dist.inn.toLocaleString()}", "</span>소수기록 ${d.dist.rn.toLocaleString()}건": "</span>Few records: ${d.dist.rn.toLocaleString()}",
    "`서식국가 ${d.dist.mn.toLocaleString()}건`": "`Native: ${d.dist.mn.toLocaleString()} records`", "`이입국가 ${d.dist.inn.toLocaleString()}건`": "`Introduced: ${d.dist.inn.toLocaleString()}`", "`소수기록 ${d.dist.rn.toLocaleString()}건`": "`Few records: ${d.dist.rn.toLocaleString()}`",
    "진한 칸: GBIF 기록(약 40km 격자) · 옅은 바탕: 기록이 있는 나라·지역": "Dark cells: GBIF records (about 40 km grid) · Light fill: countries and regions with records", "iNaturalist 관찰 <b>${d.inat.observations.toLocaleString()}</b>건 ↗": "<b>${d.inat.observations.toLocaleString()}</b> iNaturalist observations ↗",
    "AviList 분포 설명": "Range (AviList)", "GBIF 기록 ${d.dist.n.toLocaleString()}건": "${d.dist.n.toLocaleString()} GBIF records", " · 원자료 학명으로 검색: ": " · searched as ", "자료: ${": "${", "`자료: ": "`Data: ", "Natural Earth · vertapedia.org": "Natural Earth · en.vertapedia.org",
    "'세계 지도':'분포 확대'": "'World map':'Zoom to range'", "'세계 분포'": "'World'", "'지역 분포'": "'Range'", "지도 저장 ": "Save map ", "지도를 저장하지 못했습니다.": "The map could not be saved.", "지도를 불러오지 못했습니다.": "The map could not be loaded.",
    'crumb=[d.group===': 'nm=x=>x?`${/^[A-Z][a-z]+(idae|inae|oidea|formes)$/.test(x.sci)||x===d.order||x===d.suborder?esc(x.sci):`<i>${esc(x.sci)}</i>`}`:"",crumb=[d.group===',
    "const famLink=d.family&&d.family.name!==undefined?`<a href=\"fam/${encodeURIComponent(d.family.sci)}.html\">${nm(d.family)}</a>`:d.family?nm(d.family):null;": "const famLink=d.family?`<a href=\"fam/${encodeURIComponent(d.family.sci)}.html\">${esc(d.family.sci)}</a>`:null;",
    "`<h1 class=\"en\">${esc(d.en||d.sci)}</h1>`": "`<h1><i>${esc(d.sci)}</i></h1>`"}

# 공룡·익룡(속 문서)은 한국어판에만 있다: 링크와 검색 목록을 뺀다
S["find"]['<a href="fossil.html">공룡·익룡</a>'] = ""
S["find"]['<button aria-pressed="false" data-g="F">공룡·익룡</button>'] = ""
S["find"][",getJ('data/fossil.drawer.json').catch(()=>null)"] = ""
S["find"]["['A','R','F']"] = "['A','R']"
S["tree"][', F: "공룡·익룡"'] = ""
S["tree"]['"속</small>"'] = '" genera</small>"'
_st = next(k for k in S["find"] if k.startswith("const ST={kos"))
S["find"][_st.replace("};", ",translit:'학명 한글 표기'};")] = "const ST={};"
S["find"][",getJ('data/fossil.min.json').catch(()=>[])"] = ",[]"
S["suggest"][', get("data/fossil.min.json").catch(function () { return []; })'] = ", []"
