const search = document.querySelector('input[type=search]');
if (search) {
  function filter() {
    const query = search.value.trim().toLowerCase();
    document.querySelector('.featured').hidden = !!query;
    for (const section of document.querySelectorAll('section')) {
      for (const tile of section.querySelectorAll('.tile')) {
        tile.hidden = !(tile.textContent+' '+tile.dataset.search).toLowerCase().includes(query);
      }
      section.hidden = !section.querySelector('.tile:not([hidden])');
    }
    document.querySelector('[role=status]').hidden = !!document.querySelector('.tile:not([hidden])');
  }
  search.addEventListener('input', filter);
  document.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => {
    search.value = '';
    filter();
  }));
}
const share = document.querySelector('#share');
if (share) {
  share.onclick = async () => {
    const url = location.href.split('#')[0];
    const notice = document.querySelector('#notice');
    try {
      if (navigator.share) return await navigator.share({title:document.title,url});
      await navigator.clipboard.writeText(url);
      notice.textContent = '링크를 복사했습니다.';
      setTimeout(() => notice.textContent = '', 3000);
    } catch (e) {
      if (e.name !== 'AbortError') window.prompt('페이지 링크를 복사하세요.', url);
    }
  };
}
const rail = document.querySelector('.rail');
if (rail) {
  const shots = [...rail.querySelectorAll('img')];
  const arrows = document.querySelector('.arrows');
  const [prev,next] = arrows.children;
  function sync() {
    arrows.hidden = rail.scrollWidth <= rail.clientWidth + 1;
    prev.disabled = rail.scrollLeft <= 1;
    next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 1;
  }
  const observer = new ResizeObserver(sync);
  observer.observe(rail);
  shots.forEach(img => observer.observe(img));
  rail.addEventListener('scroll',sync);
  [prev,next].forEach((btn,i) => btn.onclick = () => {
    const step = shots[1].parentElement.offsetLeft - shots[0].parentElement.offsetLeft;
    rail.scrollBy({left:i ? step : -step,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
  });
  const dialog = document.querySelector('dialog');
  const image = dialog.querySelector('img');
  let current=0;
  function show(index) {
    current=(index+shots.length)%shots.length;
    image.src=shots[current].src;
    image.alt=shots[current].alt;
    dialog.querySelector('span').textContent=image.alt+' · '+(current+1)+' / '+shots.length;
  }
  shots.forEach((img,i) => img.parentElement.onclick = () => {
    show(i);
    dialog.showModal();
  });
  dialog.querySelector('.close').onclick=()=>dialog.close();
  dialog.querySelectorAll('div button').forEach((btn,i)=>btn.onclick=()=>show(current+(i?1:-1)));
  dialog.onkeydown=e=>{
    if (e.key==='ArrowLeft') show(current-1);
    if (e.key==='ArrowRight') show(current+1);
  };
  dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
}

// Keep the bundled download working without JavaScript or GitHub API access.
const download = document.querySelector('[data-release-repo]');
if (download) {
  const repo = download.dataset.releaseRepo;
  // GitHub repository IDs survive renames. Keep the owner fixed for download links.
  const repoId = download.dataset.repoId;
  function repositoryUrl(name) {
    if (!/^oxxultus\/[a-z0-9][a-z0-9_.-]*$/i.test(name)) throw new Error('Unexpected release owner');
    return 'https://github.com/' + name;
  }
  const isZip = download.dataset.archive === 'ZIP';
  const zipFiles = {
    '1508042578': 'Cadre-mac-arm64.zip',
    '1514781351': 'Passage-macOS-arm64.zip'
  };
  function matchesInstaller(file) {
    if (isZip) return typeof file === 'string' && file === zipFiles[repoId];
    return /^[a-z0-9._-]+[-_.](arm64|aarch64|universal)\.dmg$/i.test(file);
  }
  const cacheKey = 'release:' + repoId;
  const section = document.querySelector('#release');
  const date = section.querySelector('time');
  const version = document.querySelector('dl div:last-child dd');
  const fallback = version.textContent;
  function applyRelease(data) {
    if (!/^v?\d+(?:\.\d+){1,3}$/.test(data.tag) ||
        !matchesInstaller(data.file) ||
        typeof data.notes !== 'string' || !Number.isFinite(Date.parse(data.published))) return false;
    const number = data.tag.replace(/^v/, '');
    if (number.localeCompare(fallback, 'en', {numeric:true}) < 0) return false;
    const day = new Intl.DateTimeFormat('ko-KR', {
      timeZone:'Asia/Seoul', year:'numeric', month:'long', day:'numeric'
    }).format(new Date(data.published));
    const source = repositoryUrl(data.repo);
    const base = source + '/releases/';
    document.querySelector('[data-source]').href = source;
    document.querySelector('[data-history]').href = source + '/releases';
    download.href = base + 'download/' + data.tag + '/' + data.file;
    version.textContent = number;
    date.dateTime = data.published;
    date.textContent = day;
    section.querySelector('a').href = base + 'tag/' + data.tag;
    section.querySelector('p').textContent = data.notes;
    section.hidden = false;
    return true;
  }
  async function refreshRelease() {
    try {
      const saved = localStorage.getItem(cacheKey) || localStorage.getItem('release:' + repo);
      if (saved) applyRelease({...JSON.parse(saved),repo});
    } catch { /* Storage may be blocked. */ }
    const response = await fetch('https://api.github.com/repositories/' + repoId + '/releases/latest', {
      signal: AbortSignal.timeout(8000), credentials:'omit', cache:'no-cache'
    });
    if (!response.ok) return;
    const release = await response.json();
    if (release.draft || release.prerelease || !release.published_at) return;
    const name = new URL(release.html_url).pathname.split('/').slice(1,3).join('/');
    const base = repositoryUrl(name) + '/releases/';
    const candidates = release.assets.filter(asset =>
      asset.state === 'uploaded' && asset.size > 0 &&
      asset.browser_download_url === base + 'download/' + release.tag_name + '/' + asset.name);
    const installer = isZip ? candidates.find(a => matchesInstaller(a.name)) :
      candidates.find(a => /[-_.](arm64|aarch64)\.dmg$/i.test(a.name)) ||
      candidates.find(a => /[-_.]universal\.dmg$/i.test(a.name));
    if (!installer) return;
    const notes = (release.body || '').trim().replace(/\*\*|\x60/g,'')
      .replace(/^#+\s+/gm,'').replace(/^[*-] /gm,'• ').replace(/\[([^\]]+)\]\([^)]+\)/g,'$1');
    const data = {repo:name, tag:release.tag_name, file:installer.name, published:release.published_at,
      notes:notes.length > 420 ? notes.slice(0,417) + '…' : notes};
    if (applyRelease(data)) localStorage.setItem(cacheKey, JSON.stringify(data));
  }
  refreshRelease().catch(() => { /* Leave the last validated release in place. */ });
}
