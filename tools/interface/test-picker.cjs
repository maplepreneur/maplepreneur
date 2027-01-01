// Run after pack.py --pages docs. Tests render the release with no network access.
const { chromium } = require('playwright-core');
const assert = require('node:assert/strict');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');
const icons = require('../../icons/web/icons.json');
const url = pathToFileURL(resolve(__dirname, '../../docs/index.html')).href;

async function check(browser) {
  const errors = [];
  const page = await browser.newPage({ viewport:{ width:1320, height:860 }, reducedMotion:'reduce' });
  page.setDefaultTimeout(5000);
  page.on('pageerror', e => errors.push(e.message));
  await page.route('https://**', route => route.abort());
  await page.goto(url);
  const covered = await page.evaluate(() => {
    const select = document.querySelector('#group');
    const found = {};
    for (const opt of Array.from(select.options)) {
      if (!opt.value.startsWith('topic:')) continue;
      select.value = opt.value;
      select.dispatchEvent(new Event('change'));
      found[opt.value.slice(6)] = Array.from(document.querySelectorAll('.grid button:not([hidden])'),b=>b.title);
    }
    return found;
  });
  const expected = {};
  for (const icon of icons) (expected[icon.group] ||= []).push('mp-'+icon.slug);
  assert.deepEqual(covered,expected);
  console.log('Every drawing appears in its topic across',Object.keys(covered).length,'topics');
  await page.click('#reset');
  await page.keyboard.press('/');
  assert.equal(await page.evaluate(()=>document.activeElement.id),'search');
  const search = page.locator('#search');
  const id = page.locator('#id');
  for (const [term,slug] of Object.entries({
    'mp-lab-deepseek':'lab-deepseek', 'mp-go-glm-5-3-flash':'go-glm-5-3-flash',
    'Kimi sunglasses':'go-kimi-k3-1-pro', 'Kimi Highspeed':'go-kimi-k3-1-pro-fast',
    'Kimi money eyes':'go-kimi-k3-1-pro-fast', 'Kimi lightning':'go-kimi-k3-2-flash',
    'Maple-UiZenBigPickle.png':'zen-big-pickle', 'mp-zen-claude-opus':'zen-claude-opus',
    'mp-sidebar-right':'panel-right', 'mp-bottom-dock':'panel-bottom', 'new session':'new-session',
    'fa-puzzle-piece':'extensions', 'Maple-UiFileTree.svg':'file-tree', 'mp-worktree':'worktree',
    'super whisper':'superwhisper', 'Superwhisper microphone':'superwhisper-record',
    'Superwhisper listening':'superwhisper-wave', 'Superwhisper captions':'superwhisper-transcript',
    'fa-superwhisper-shortcut':'superwhisper-shortcut', 'Superwhisper offline':'superwhisper-local',
    'Business Admin':'grok-bot-business-admin', 'VN Studio':'grok-bot-voxel-studio',
    'Grok storefront':'grok-bot-voxel-studio', 'Grok Shopify':'grok-bot-voxel-studio',
    'Maplepreneur Editor':'grok-bot-maple-editor', 'Membase Customer Success':'grok-bot-membase-care',
    'Grok white sphere':'grok-bot-chief-of-staff',
    'Chief of Staff':'grok-bot-chief-of-staff', 'Grok team lead':'grok-bot-chief-of-staff',
    'VN Client Desk':'grok-bot-client-desk', 'Grok headset':'grok-bot-membase-care',
    'paddle pals':'grok-bot-canoe', 'Grok debugging':'grok-bot-bug-fishing',
    'Grok s’mores':'grok-bot-marshmallow', '1700':'grok-bot-maple-cup',
    '1,700':'grok-bot-maple-cup', 'fa-grok-bot-maple-cup':'grok-bot-maple-cup',
    'Hearthstone spiral':'hearthstone-spiral', 'tavern star':'hearthstone-spiral',
    'Grok flower':'grok-bot-bloom', 'Grok delegation':'grok-bot-handoff',
    'Grok Build':'grok-build', 'folded cube':'grok-build', 'Zen Grok Build':'zen-grok-build',
    'Grok token budget':'grok-bot-budget', 'Grok A/B test':'grok-bot-experiment',
    'fa-grok-bot-review':'grok-bot-review', 'Maple-GrokBotOrchestrator-Motion.gif':'grok-bot-orchestrator',
    'mp-jira':'jira', 'fa-brands fa-zendesk':'zendesk', 'Maple-Atlassian.png':'atlassian',
    'Vampiric':'vampiric', 'Vampiric routing':'vampiric-route', 'Vampiric generator':'vampiric-scaffold',
    'vampiric.tech':'vampiric-tech', 'Vampiric Tech':'vampiric-tech', 'Vampiric Web':'vampiric',
    'original-vampiric-tech':'original-vampiric-tech', 'Original Vampiric Tech':'original-vampiric-tech',
    'original-vampiric-cloud':'original-vampiric-cloud', 'Original Vampiric Cloud':'original-vampiric-cloud',
    'original-vampiric-cloud-sky':'original-vampiric-cloud-sky', 'Original Vampiric Cloud Sky':'original-vampiric-cloud-sky',
    'original-hemocortex':'original-hemocortex', 'Original Hemocortex':'original-hemocortex',
    'original-hemocortex-tidepool':'original-hemocortex-tidepool',
    'original-hemocortex-skim':'original-hemocortex-skim',
    'original-vampiric-fangs':'original-vampiric-fangs', 'Original Vampiric Fangs':'original-vampiric-fangs',
    'original-vampiric':'original-vampiric', 'Original Vampiric Web':'original-vampiric',
    'old Vampiric Web':'original-vampiric', 'Maple-OriginalVampiric-Motion.gif':'original-vampiric',
    'vampiric.dev':'vampiric-site', 'vampiric.cloud':'vampiric-cloud-site', 'hemocortex.com':'hemocortex',
    'Ship it!':'ship-it', 'shipit':'ship-it', 'Nightliner':'ship-it', 'blimp':'ship-it',
    'airship':'ship-it', 'zeppelin':'ship-it', 'deploy Nightliner':'ship-it', 'release blimp':'ship-it',
    'mp-ship-it':'ship-it', '![[Maple-ShipIt-Motion.gif|64]]':'ship-it',
    'Vampiric Site':'vampiric-cloud-site-builder', 'mp-vampiric-site':'vampiric-site',
    'Vampiric Backend':'vampiric-cloud-backend', 'Vampiric Storage':'vampiric-cloud-storage',
    'Vampiric Cloud Site':'vampiric-cloud-site',
    'Vamp CLI':'vampiric-cli', 'Vampiric CLI':'vampiric-cli', 'Vampiric terminal':'vampiric-cli',
    'Maple-VampiricCLI-Motion.gif':'vampiric-cli', 'mp-vampiric-cli':'vampiric-cli',
    'Vampiric Cloud':'vampiric-cloud', 'Vampiric hosting':'vampiric-cloud-hosting', 'Hemocortex':'hemocortex',
    'lilac cloud cutout':'vampiric-cloud', 'Cloud cyan star bat':'vampiric-cloud', 'Tidepool':'original-hemocortex-tidepool', 'Skim Scan':'original-hemocortex-skim', 'Keep Beacon':'hemocortex', 'castle database':'hemocortex', 'cyan star database':'hemocortex', 'Vampiric SQL':'hemocortex', 'Maple-VampiricCloud-Motion.gif':'vampiric-cloud',
    '![[Maple-Hemocortex.png|64]]':'hemocortex', 'sample.com':'file-binary',
    'Blood':'blood', '.blood':'blood-file', 'src/main.blood':'blood-file', 'bloodlang':'blood',
    'blood terminal':'blood-cli', 'blood verification':'blood-test',
    'anomalyco':'anomaly', 'Anomaly workbench':'anomaly-lab',
    '.tsx':'file-tsx', 'Gemfile':'file-gemfile', 'src/App.vue':'file-vue',
    'Dockerfile':'file-docker', 'foo.test.tsx':'file-test', '.gitignore':'file-git-ignore',
    'C:\\app\\index.html.erb':'file-erb', 'One Sec':'one-sec', 'mp-file-ruby':'file-ruby',
    'raised finger':'one-sec', 'hold on':'one-sec',
    'README.md':'file-readme', '.env':'file-env', 'tsconfig.json':'file-ts-config',
    'git cherry-pick':'git-cherry-pick', 'PR':'art-git-pull-request', 'CI/CD':'github-actions',
    'git checkout':'art-git-branch', 'mp-git-branch':'code-branch', 'mp-art-git-branch':'art-git-branch',
    'nyt':'new-york-times', 'NYC taxi':'nyc-taxi', 'new york city':'nyc', 'wall-e':'wall-e',
    'Hex':'hex', 'voice dictation':'hex', 'Maple-Hex.png':'hex',
    'Hex OpenCode mascot':'open-code-hex', 'firmware.hex':'file-binary',
    'hex wave':'open-code-hex-wave', '3 lines':'web-menu','hamburger menu':'burger-menu',
    'magnifying glass':'search-lens','<i class="fa-solid fa-magnifying-glass"></i>':'search',
    '![[Maple-BurgerMenuOpen-Motion.gif|64]]':'burger-menu-open','mp mp-bars':'bars'
  })) {
    await search.fill(term);
    assert.equal(await id.textContent(),'mp-'+slug,term);
  }
  await search.fill('');
  await page.click('[data-family="Kimi"]');
  assert.equal(await page.locator('.grid button[title^="mp-go-kimi-"]:visible').count(),4);
  await page.click('[data-family="Code files"]');
  assert.equal(await page.locator('.grid button:visible').count(),217);
  await search.fill('blood');
  assert.equal(await id.textContent(),'mp-blood-file');
  assert.match(await page.locator('#tags').textContent(),/\.blood/);
  const mapping = require('../../icons/editor/files.json');
  const misses = await page.evaluate(({fileExtensions,fileNames,languageIds}) => {
    const wrong = [];
    for (const [ext,name] of Object.entries(fileExtensions)) {
      if (fileMatch('sample.'+ext)!==name) wrong.push(ext);
    }
    for (const [file,name] of Object.entries(fileNames)) {
      if (fileMatch('src/'+file.toUpperCase())!==name) wrong.push(file);
    }
    for (const [lang,name] of Object.entries(languageIds)) {
      if (fileMatch('untitled-1',lang)!==name) wrong.push(lang);
    }
    return wrong;
  },mapping);
  assert.deepEqual(misses,[]);
  await search.fill('tsx');
  assert.equal(await id.textContent(),'mp-file-tsx');
  await search.fill('');
  assert.equal(await page.evaluate(()=>fileMatch('sample.m','matlab')),'FileMATLAB');
  assert.equal(await page.evaluate(()=>fileMatch('sample.m')),'FileObjectiveC');
  await page.click('[data-family="Git"]');
  const git = icons.filter(i => ['Git essentials','Git history and remotes','Code collaboration','GitHub Actions','Coding workbench'].includes(i.group));
  assert.deepEqual(await page.locator('.grid button:visible').evaluateAll(bs=>bs.map(b=>b.title)),git.map(i=>'mp-'+i.slug));
  await search.fill('CI/CD');
  assert.equal(await page.locator('.grid button:visible').count(),git.filter(i=>i.group==='GitHub Actions').length);
  await page.click('#reset');
  await search.fill('nyc');
  await page.selectOption('#kind','motion');
  await page.selectOption('#category','Code and AI');
  assert(await page.isVisible('#empty'));
  assert.equal(await search.inputValue(),'nyc');
  assert.equal(await page.inputValue('#kind'),'motion');
  await page.click('#global');
  assert.equal(await id.textContent(),'mp-nyc');
  assert.equal(await search.inputValue(),'nyc');
  await page.click('#reset');
  assert.equal(await page.locator('.grid button:visible').count(),icons.length);

  await page.goto(url+'?group=blood-and-anomaly');
  assert.deepEqual(await page.locator('.grid button:visible').evaluateAll(bs=>bs.map(b=>b.title)),
    ['mp-blood','mp-blood-file','mp-blood-cli','mp-blood-test','mp-anomaly','mp-anomaly-lab']);

  await page.goto(url+'?group=vampiric');
  assert.deepEqual(await page.locator('.grid button:visible').evaluateAll(bs=>bs.map(b=>b.title)),
    ['mp-vampiric','mp-ship-it','mp-vampiric-site','mp-vampiric-cloud-site','mp-original-vampiric','mp-vampiric-tech','mp-vampiric-cli','mp-vampiric-cloud','mp-vampiric-cloud-site-builder','mp-vampiric-cloud-hosting','mp-vampiric-cloud-backend','mp-vampiric-cloud-storage','mp-hemocortex','mp-vampiric-route','mp-vampiric-scaffold','mp-original-vampiric-tech','mp-original-vampiric-cloud','mp-original-vampiric-cloud-sky','mp-original-hemocortex','mp-original-hemocortex-tidepool','mp-original-hemocortex-skim','mp-original-vampiric-fangs']);
  const vampiric = icons.filter(i=>i.group==='Vampiric');
  assert(vampiric.every(i=>i.category==='Code and AI' && i.motion && i.size===32));

  await page.goto(url+'?set=grok-workflows');
  const grokTopics = ['Grok Bot avatars','Grok Bot roles','Grok Bot teams','Grok Bot at work','Grok Bot optimization'];
  const workflows = icons.filter(i=>grokTopics.includes(i.group));
  assert.equal(workflows.length,54);
  assert(workflows.every(i=>i.motion && i.size===32));
  const visibleTiles = page.locator('.grid button:visible');
  assert.deepEqual(await visibleTiles.evaluateAll(bs=>bs.map(b=>b.title)), workflows.map(i=>'mp-'+i.slug));
  await page.click('[data-family="Grok Bot"]');
  const grok = icons.filter(i=>/^(?:Grok|UiGoGrok|UiZenGrok)/.test(i.name));
  assert.deepEqual(await visibleTiles.evaluateAll(bs=>bs.map(b=>b.title)), grok.map(i=>'mp-'+i.slug));

  await page.goto(url+'?group=grok-bot-roles');
  const roles = icons.filter(i=>i.group==='Grok Bot roles');
  assert.equal(roles.length,6);
  assert.deepEqual(await visibleTiles.evaluateAll(bs=>bs.map(b=>b.title)), roles.map(i=>'mp-'+i.slug));
  for (const project of ['Membase','Voxel North']) {
    await page.click(`[data-family="${project}"]`);
    const projectRoles = roles.filter(i=>i.label.includes(project));
    const tiles = await visibleTiles.evaluateAll(bs=>bs.map(b=>b.title));
    assert.deepEqual(tiles.filter(t=>t.startsWith('mp-grok-bot-')), projectRoles.map(i=>'mp-'+i.slug));
  }

  await page.goto(url+'?group=grok-bot-at-the-lake');
  const lake = icons.filter(i=>i.group==='Grok Bot at the lake');
  assert.equal(lake.length,4);
  assert(lake.every(i=>i.category==='Code and AI' && i.motion && i.size===32));
  assert.deepEqual(await visibleTiles.evaluateAll(bs=>bs.map(b=>b.title)), lake.map(i=>'mp-'+i.slug));
  await page.click('[data-family="Hobbies"]');
  const hobbies = await visibleTiles.evaluateAll(bs=>bs.map(b=>b.title));
  assert(lake.every(i=>hobbies.includes('mp-'+i.slug)));

  await page.goto(url+'?group=superwhisper');
  const dictation = icons.filter(i=>i.group==='Superwhisper');
  assert.equal(dictation.length,6);
  assert(dictation.every(i=>i.category==='Code and AI' && i.motion && i.size===32));
  assert.deepEqual(await visibleTiles.evaluateAll(bs=>bs.map(b=>b.title)), dictation.map(i=>'mp-'+i.slug));

  await page.goto(url+'?group=opencode-desktop');
  assert.deepEqual(await page.locator('.grid button:visible').evaluateAll(bs=>bs.map(b=>b.title)),
    ['mp-panel-right','mp-panel-bottom','mp-new-session','mp-extensions','mp-file-tree','mp-worktree']);

  for (const [slug,cls] of [['web-menu','maple-bars'],['burger-menu','maple-burger']]) {
    await page.goto(url+'?set=web-controls&q=mp-'+slug);
    await page.click('#try');
    const snippet = await page.inputValue('#snippet');
    assert(snippet.includes('data:image/png;base64,'));
    assert(snippet.includes('class="'+cls+'"'));
    const details = page.locator('#demo details');
    await page.keyboard.press('Enter');
    assert(await details.evaluate(d=>d.open));
    await details.locator('summary').click();
    assert(!(await details.evaluate(d=>d.open)));
    const mobile = await browser.newPage({ viewport:{ width:320, height:640 },hasTouch:true,javaScriptEnabled:false });
    await mobile.setContent(snippet);
    const toggle = mobile.locator('summary');
    const state = () => toggle.evaluate(s=>getComputedStyle(s,'::before').backgroundPositionX);
    // Animation frames in the document cannot run page scripts in this context.
    const settled = async x => {
      for (let i=0;i<40;i++) {
        if (parseFloat(await state())===x) return;
        await new Promise(done=>setTimeout(done,25));
      }
      assert.equal(parseFloat(await state()),x);
    };
    assert.equal(parseFloat(await state()),0);
    await toggle.tap();
    await settled(100);
    assert(await mobile.isVisible('nav'));
    await toggle.tap();
    await settled(0);
    assert(!(await mobile.isVisible('nav')));
    await mobile.emulateMedia({reducedMotion:'reduce'});
    await toggle.tap();
    assert.equal(await state(),'100%');
    await mobile.close();
  }
  assert.deepEqual(errors,[]);
  console.log('Search, filter recovery, keyboard, touch, copyable menus and reduced motion passed');
}

(async () => {
  const browser = await chromium.launch({ executablePath:process.env.CHROMIUM });
  try { await check(browser); } finally { await browser.close(); }
})().catch(e=>{ console.error(e); process.exitCode=1; });
