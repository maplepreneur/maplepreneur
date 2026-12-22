"""Read the published galleries, reserve existing control names and build the offline web kit."""
from pathlib import Path
from urllib.parse import quote
import json
import re
import unicodedata
import xml.etree.ElementTree as ET

from catalog import items

HERE = Path(__file__).resolve().parent
CONTROLS = 'Interface controls'
# First choice is the stable public slug. Keep common spellings as aliases.
SPECIAL = {
    'GitHubActions':'github-actions',
    'Leaf':'leaf maple-leaf canadian-maple-leaf maplepreneur',
    'Books':'books book blog-books', 'Notebook':'notebook notes-notebook',
    'Crypto':'blockchain crypto block-chain', 'IcedCoffee':'iced-coffee cold-brew',
    'Coffee':'coffee mug-hot', 'Camera':'art-camera camera-retro',
    'X':'x-twitter twitter x-com art-x', 'GitHub':'github git-hub',
    'ChatGPT':'chatgpt chat-gpt openai open-ai', 'Dots':'dots chatgpt-dots',
    'GrokBot':'grok-bot grokbot', 'Go':'go golang', 'Vue':'vue vuejs vue-js',
    'Rails':'rails ruby-on-rails', 'PostgreSQL':'postgresql postgres postgre-sql',
    'AWS':'aws amazon-web-services', 'DigitalOcean':'digitalocean digital-ocean',
    'KimiTuque':'kimi-tuque kimi-toque', 'GrokBotTuque':'grok-bot-tuque grok-bot-toque',
    'KimiTims':'kimi-tims kimi-tim-hortons', 'GrokBotTims':'grok-bot-tims grok-bot-tim-hortons',
    'KimiAI':'kimi-ai-mark kimi-logo', 'KimiMascot':'kimi-mascot kim',
    'KimiDesktop':'kimi-desktop kimi-work', 'KimiClaw':'kimi-claw kimiclaw',
    'KimiCLI':'kimi-cli kimi-code-cli', 'KimiIDE':'kimi-ide kimi-vscode',
    'KimiTools':'kimi-tools kimi-mcp', 'KimiSlides':'kimi-slides kimi-ppt',
    'KimiSheets':'kimi-sheets kimi-spreadsheets', 'KimiDocs':'kimi-docs kimi-documents',
    'KimiResearch':'kimi-research kimi-deep-research', 'KimiSwarm':'kimi-swarm kimi-agent-swarm',
    'KimiGoal':'kimi-goal kimi-goal-mode', 'KimiWebsites':'kimi-websites kimi-web',
    'DotCrown':'dot-crown crowned-dot chatgpt-dot', 'GrokBotSignal':'grok-bot-signal grok-bot-webhook',
    'HerdrAlert':'herdr-alert herdr-blocked', 'TailscaleExit':'tailscale-exit tailscale-exit-node',
    'TailscaleMesh':'tailscale-mesh tailnet',
    'Kimi':'kimi kimi-ai', 'Moonshot':'moonshot moonshot-ai',
    'VitePlus':'vite-plus viteplus vite', 'Astro':'astro astro-js',
    'OpenCode':'opencode open-code', 'T3Code':'t3-code t3code',
    'T3CodeBadge':'t3-code-badge t3code-badge', 'IntelliJ':'intellij intellij-idea',
    'RubyMine':'rubymine ruby-mine', 'VSCode':'vscode vs-code visual-studio-code',
    'OBSStudio':'obs-studio obs', 'JetBrainsToolbox':'jetbrains-toolbox jet-brains-toolbox',
    'JetBrains':'jetbrains jet-brains', 'JetBrainsAir':'jetbrains-air jet-brains-air',
    'LinkedIn':'linkedin linkedin-in linked-in', 'YouTube':'youtube you-tube',
    'YouTubeMusic':'youtube-music you-tube-music', 'WhatsApp':'whatsapp whats-app',
    '1Password':'1password 1-password', 'Membase':'membase membase-ca', 'VoxelNorth':'voxel-north voxelnorth',
    'Wealthsimple':'wealthsimple', 'Shakepay':'shakepay', 'Webflow':'webflow',
    'Chat':'chat comments-art', 'ChessCom':'chess-com chesscom','MTG':'mtg magic-the-gathering',
    'SC2':'sc2 starcraft-2', 'BattleNet':'battle-net battlenet', 'SpaceX':'spacex space-x',
    'TimHortons':'tim-hortons timhortons','TimsCup':'tims-cup tim-hortons-cup',
    'BubbleTea':'bubble-tea boba', 'BlueJays':'blue-jays toronto-blue-jays',
    'Spurs':'spurs tottenham tottenham-hotspur', 'MapleLeafs':'maple-leafs toronto-maple-leafs',
    'Sceptres':'sceptres toronto-sceptres', 'Raptors':'raptors toronto-raptors',
    'CNTower':'cn-tower','F1':'f1 formula-one','McLaren':'mclaren mc-laren',
    'Linux':'linux tux', 'Zorin':'zorin zorin-os', 'PopOS':'pop-os popos',
    'BarWifi4':'bar-wifi-4 wifi wi-fi', 'BarBluetooth':'bar-bluetooth bluetooth',
    'BarBattery10':'bar-battery-10 battery-full', 'BarBattery5':'bar-battery-5 battery-half',
    'BarBattery0':'bar-battery-0 battery-empty', 'BarNetworkOff':'bar-network-off wifi-off',
    'BarPower':'bar-power power-off','BarMicMuted':'bar-mic-muted microphone-slash',
    'BarEthernet':'bar-ethernet ethernet','BarCpu':'bar-cpu microchip',
    'Bitcoin':'bitcoin btc', 'BitcoinMark':'bitcoin-mark bitcoin-sign',
    'Hockey':'hockey hockey-puck', 'Pizza':'pizza pizza-slice',
    'Bucs':'bucs tampa-bay-buccaneers',
    'BrushTeeth':'brush-teeth toothbrush','DrinkWater':'drink-water glass-water',
    'LocalSend':'localsend local-send', 'Gmail':'gmail google-mail',
    'League':'league league-of-legends','Dota':'dota dota-2',
    'FileMusic':'file-music file-audio', 'FileSheet':'file-sheet file-excel',
    'FileSlides':'file-slides file-powerpoint', 'FileBlank':'file-blank file-empty',
    'FileText':'file-text file-lines','TaskList':'task-list list-check tasks',
    'Football':'football football-ball', 'SoccerBall':'soccer-ball futbol',
    'Microphone':'microphone mic',
    'Snow':'snow snowflake','ChristmasTree':'christmas-tree tree-christmas',
    'Canada':'canada canadian-flag', 'Evie':'evie dog-evie',
    'BarHeadphonesMuted':'bar-headphones-muted headphones-muted',
    'BarWifiWeak':'bar-wifi-weak wifi-weak', 'BarNight':'bar-night weather-night',
    'BarPlug':'bar-plug plug', 'BarVpn':'bar-vpn vpn', 'BarWind':'bar-wind wind',
    'BarCloudy':'bar-cloudy cloudy', 'BarRain':'bar-rain rain',
    'BarDnd':'bar-dnd do-not-disturb', 'BarWebcam':'bar-webcam webcam',
}

# Food & Drink search keys plus seafood and the red mushroom.
FOOD_EMOJI = {
    'Amphora': ('🏺', 'amphora'),
    'Avocado': ('🥑', 'avocado'),
    'BabyBottle': ('🍼', 'baby bottle'),
    'Bacon': ('🥓', 'bacon'),
    'Bagel': ('🥯', 'bagel'),
    'Baguette': ('🥖', 'baguette bread'),
    'Banana': ('🍌', 'banana'),
    'Beans': ('🫘', 'beans'),
    'BeerMug': ('🍺', 'beer mug'),
    'BellPepper': ('🫑', 'bell pepper'),
    'BentoBox': ('🍱', 'bento box'),
    'BirthdayCake': ('🎂', 'birthday cake'),
    'Blueberries': ('🫐', 'blueberries'),
    'BowlSpoon': ('🥣', 'bowl with spoon'),
    'Bread': ('🍞', 'bread'),
    'Broccoli': ('🥦', 'broccoli'),
    'BrownMushroom': ('🍄\u200d🟫', 'brown mushroom'),
    'BubbleTea': ('🧋', 'bubble tea'),
    'Burger': ('🍔', 'hamburger'),
    'Burrito': ('🌯', 'burrito'),
    'Butter': ('🧈', 'butter'),
    'Candy': ('🍬', 'candy'),
    'CannedFood': ('🥫', 'canned food'),
    'Carrot': ('🥕', 'carrot'),
    'Champagne': ('🍾', 'bottle with popping cork'),
    'Cheers': ('🍻', 'clinking beer mugs'),
    'CheeseWedge': ('🧀', 'cheese wedge'),
    'ChefKnife': ('🔪', 'kitchen knife'),
    'Cherries': ('🍒', 'cherries'),
    'Chestnut': ('🌰', 'chestnut'),
    'ChickenLeg': ('🍗', 'poultry leg'),
    'ChocolateBar': ('🍫', 'chocolate bar'),
    'Chopsticks': ('🥢', 'chopsticks'),
    'Cocktail': ('🍸', 'cocktail glass'),
    'Coconut': ('🥥', 'coconut'),
    'Coffee': ('☕', 'hot beverage'),
    'CookedRice': ('🍚', 'cooked rice'),
    'Cookie': ('🍪', 'cookie'),
    'Crab': ('🦀', 'crab'),
    'Croissant': ('🥐', 'croissant'),
    'Cucumber': ('🥒', 'cucumber'),
    'CupWithStraw': ('🥤', 'cup with straw'),
    'Cupcake': ('🧁', 'cupcake'),
    'CurryRice': ('🍛', 'curry rice'),
    'Custard': ('🍮', 'custard'),
    'Dango': ('🍡', 'dango'),
    'Doughnut': ('🍩', 'doughnut'),
    'Dumpling': ('🥟', 'dumpling'),
    'EarOfCorn': ('🌽', 'ear of corn'),
    'Egg': ('🥚', 'egg'),
    'Eggplant': ('🍆', 'eggplant'),
    'Falafel': ('🧆', 'falafel'),
    'FishCake': ('🍥', 'fish cake with swirl'),
    'Flatbread': ('🫓', 'flatbread'),
    'Fondue': ('🫕', 'fondue'),
    'ForkAndKnife': ('🍴', 'fork and knife'),
    'FortuneCookie': ('🥠', 'fortune cookie'),
    'FriedShrimp': ('🍤', 'fried shrimp'),
    'Fries': ('🍟', 'french fries'),
    'Garlic': ('🧄', 'garlic'),
    'GingerRoot': ('🫚', 'ginger root'),
    'Grapes': ('🍇', 'grapes'),
    'GreenApple': ('🍏', 'green apple'),
    'GreenSalad': ('🥗', 'green salad'),
    'HoneyPot': ('🍯', 'honey pot'),
    'HotDog': ('🌭', 'hot dog'),
    'HotPepper': ('🌶️', 'hot pepper'),
    'IceCream': ('🍦', 'soft ice cream'),
    'IceCreamSundae': ('🍨', 'ice cream'),
    'IceCube': ('🧊', 'ice'),
    'Jar': ('🫙', 'jar'),
    'JuiceBox': ('🧃', 'beverage box'),
    'KiwiFruit': ('🥝', 'kiwi fruit'),
    'LeafyGreen': ('🥬', 'leafy green'),
    'Lemon': ('🍋', 'lemon'),
    'Lime': ('🍋\u200d🟩', 'lime'),
    'Lobster': ('🦞', 'lobster'),
    'Lollipop': ('🍭', 'lollipop'),
    'Mango': ('🥭', 'mango'),
    'Mate': ('🧉', 'mate'),
    'MeatOnBone': ('🍖', 'meat on bone'),
    'Melon': ('🍈', 'melon'),
    'Milk': ('🥛', 'glass of milk'),
    'Mooncake': ('🥮', 'moon cake'),
    'Mushroom': ('🍄', 'mushroom'),
    'Oden': ('🍢', 'oden'),
    'Olive': ('🫒', 'olive'),
    'Onion': ('🧅', 'onion'),
    'Oyster': ('🦪', 'oyster'),
    'Paella': ('🥘', 'shallow pan of food'),
    'Pancakes': ('🥞', 'pancakes'),
    'PeaPod': ('🫛', 'pea pod'),
    'Peach': ('🍑', 'peach'),
    'Peanuts': ('🥜', 'peanuts'),
    'Pear': ('🍐', 'pear'),
    'Pickle': ('\U0001fadd', 'pickle'),
    'Pie': ('🥧', 'pie'),
    'Pineapple': ('🍍', 'pineapple'),
    'Pizza': ('🍕', 'pizza'),
    'PlaceSetting': ('🍽️', 'fork and knife with plate'),
    'Popcorn': ('🍿', 'popcorn'),
    'Potato': ('🥔', 'potato'),
    'PouringLiquid': ('🫗', 'pouring liquid'),
    'Pretzel': ('🥨', 'pretzel'),
    'Ramen': ('🍜', 'steaming bowl'),
    'RedApple': ('🍎', 'red apple'),
    'RiceBall': ('🍙', 'rice ball'),
    'RiceCracker': ('🍘', 'rice cracker'),
    'RoastedSweetPotato': ('🍠', 'roasted sweet potato'),
    'RootVegetable': ('🫜', 'root vegetable'),
    'Sake': ('🍶', 'sake'),
    'SaltShaker': ('🧂', 'salt'),
    'Sandwich': ('🥪', 'sandwich'),
    'ShavedIce': ('🍧', 'shaved ice'),
    'Shortcake': ('🍰', 'shortcake'),
    'Shrimp': ('🦐', 'shrimp'),
    'Skillet': ('🍳', 'cooking'),
    'Spaghetti': ('🍝', 'spaghetti'),
    'Spoon': ('🥄', 'spoon'),
    'Squid': ('🦑', 'squid'),
    'Steak': ('🥩', 'cut of meat'),
    'StewPot': ('🍲', 'pot of food'),
    'Strawberry': ('🍓', 'strawberry'),
    'StuffedFlatbread': ('🥙', 'stuffed flatbread'),
    'Sushi': ('🍣', 'sushi'),
    'Taco': ('🌮', 'taco'),
    'TakeoutBox': ('🥡', 'takeout box'),
    'Tamale': ('🫔', 'tamale'),
    'Tangerine': ('🍊', 'tangerine'),
    'TeaBowl': ('🍵', 'teacup without handle'),
    'Teapot': ('🫖', 'teapot'),
    'ToastGlasses': ('🥂', 'clinking glasses'),
    'Tomato': ('🍅', 'tomato'),
    'TropicalDrink': ('🍹', 'tropical drink'),
    'Waffle': ('🧇', 'waffle'),
    'Watermelon': ('🍉', 'watermelon'),
    'Whisky': ('🥃', 'tumbler glass'),
    'WineGlass': ('🍷', 'wine glass'),
}

def slugify(text):
    text = unicodedata.normalize('NFKD', text).encode('ascii','ignore').decode()
    text = re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', '-', text)
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')

def gallery(root):
    """Use the human-curated group, spelling and order already shown in the gallery."""
    for rel in re.findall(r'\]\((gallery/[a-z0-9-]+\.md)\)', (root/'README.md').read_text().split('## Browse',1)[1]):
        category = group = ''
        for row in (root/rel).read_text().splitlines():
            if row.startswith('# '):
                category = row[2:]
            elif row.startswith('## '):
                group = row[3:]
            elif row.startswith('| [<img'):
                match = re.search(r'\.\./PNG/Maple-([a-zA-Z0-9]+)\.png', row)
                if not (category and group and match):
                    raise ValueError(f'Invalid gallery row in {rel}: {row}')
                yield match[1], row.split(' | ')[1], category, group

def catalogue(root):
    controls = {c['name']:c for c in items()}
    used = {word for c in controls.values() for word in [c['slug'], *c['aliases']]}
    data = []
    for name, label, category, group in gallery(root):
        if name in controls:
            entry = controls[name].copy()
            if (category, group, label) != (CONTROLS,entry['group'],entry['label']):
                raise ValueError(f'Check control name and group for {name}')
        else:
            if category == CONTROLS:
                raise ValueError(f'Unknown control {name}')
            names = SPECIAL.get(name,slugify(name)).split()
            if name.startswith('Bar'):
                names[0] = re.sub(r'(?<=[a-z])(?=[0-9])','-',names[0])
            slug = names[0]
            if slug in used:
                slug = 'art-' + slug
            if slug in used:
                raise ValueError(f'Duplicate slug {slug}')
            entry = dict(name=name, label=label, group=group, slug=slug, aliases=names[1:])
            used.add(slug)
        if name in FOOD_EMOJI:
            entry['emoji'], entry['emojiLabel'] = FOOD_EMOJI[name]
        entry['category']=category
        entry['motion']=(root/'Motion'/f'Maple-{name}-Motion.gif').is_file()
        data.append(entry)
    stems={e['name'] for e in data}
    if len(stems)!=len(data) or not controls.keys()<=stems:
        raise ValueError('Missing control or duplicate gallery entries')
    for ext in ('SVG','PNG'):
        files={p.stem[6:] for p in (root/ext).glob('Maple-*.'+ext.lower())}
        if files!=stems:
            raise ValueError(f'{ext} gallery mismatch: {stems ^ files}')
    # Existing control aliases have priority over an illustration's informal name.
    for entry in data:
        if entry['name'] in controls:
            continue
        aliases=[]
        for word in [*entry['aliases'],slugify(entry['name'])]:
            if word in aliases:
                continue
            if word in used:
                if word in entry['aliases']:
                    raise ValueError(f'Duplicate alias {word}')
                continue
            aliases.append(word)
            used.add(word)
        entry['aliases']=aliases
    for word in used:
        if not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',word):
            raise ValueError(f'Unsafe slug {word}')
    return data

def artwork(path):
    """Retain only pixel paths and the native viewBox. Original file dimensions vary."""
    svg=ET.parse(path).getroot()
    view=svg.attrib['viewBox']
    if view not in ('0 0 16 16','0 0 32 32'):
        raise ValueError(f'Unexpected grid in {path}')
    paths=[]
    for node in svg:
        if node.tag=='{http://www.w3.org/2000/svg}title':
            continue
        d=node.get('d','')
        color=node.get('fill','')
        if (node.tag!='{http://www.w3.org/2000/svg}path' or set(node.keys())!={'d','fill'} or
            not re.fullmatch(r'[mMhHvVzZ0-9 -]+',d) or not re.fullmatch(r'#[\da-fA-F]{6}',color)):
            raise ValueError(f'Unexpected SVG element or attribute in {path}')
        paths.append(f'<path fill="{color}" d="{d}"/>')
    if not paths:
        raise ValueError(f'Empty SVG {path}')
    return int(view.split()[-1]), ''.join(paths)

CSS = """/* Maplepreneur | https://github.com/maplepreneur/maplepreneur/tree/main/icons/web */
.mp {
  display: inline-block;
  width: var(--mp-size, 1em);
  height: var(--mp-size, 1em);
  vertical-align: -0.125em;
  background-position: center;
  background-size: contain;
  background-repeat: no-repeat;
  image-rendering: pixelated;
  flex-shrink: 0;
}
.mp::before { content: none; }"""

def render(root, out, controls_only=False, motion_dir='../Motion', art_root=None, portable=False):
    out.mkdir(parents=True,exist_ok=True)
    data=catalogue(root)
    if controls_only:
        data=[e for e in data if e['category']==CONTROLS]
    css=[CSS]
    sprite=['<svg xmlns="http://www.w3.org/2000/svg">']
    motion=['/* Add mp-animate and supply the matching Motion GIF. */',
            '@media (prefers-reduced-motion: no-preference) {']
    for item in data:
        name,slug=item['name'],item['slug']
        size,face=artwork((art_root or root)/'SVG'/f'Maple-{name}.svg')
        item['size']=size
        bounds=f'viewBox="0 0 {size} {size}" shape-rendering="crispEdges"'
        sprite.append(f'<symbol id="mp-{slug}" {bounds}>{face}</symbol>')
        selectors=[f'.mp.{prefix}-{key}' for key in [slug,*item['aliases']] for prefix in ('mp','fa')]
        image=f'<svg xmlns="http://www.w3.org/2000/svg" {bounds}>{face}</svg>'
        url=quote(image,safe='/:=,;-')
        css.append(', '.join(selectors)+' { background-image: url("data:image/svg+xml,'+url+'"); }')
        if item['motion']:
            selectors=[s+'.mp-animate' for s in selectors]
            motion.append('  '+', '.join(selectors)+f' {{ background-image: url("{motion_dir}/Maple-{name}-Motion.gif"); }}')
    (out/'maple.svg').write_text('\n'.join(sprite+['</svg>','']))
    (out/'maple.css').write_text('\n'.join(css)+'\n')
    if len(motion)>2:
        (out/'maple-motion.css').write_text('\n'.join(motion+['}','']))
    (out/'icons.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    leaf=(HERE/'leaf.svg').read_text().replace('<svg ', '<svg aria-hidden="true" width="32" height="32" ', 1)
    picker=(HERE/'picker.html.in').read_text().replace('@@LEAF@@',leaf)
    picker=picker.replace('@@STRIPS@@', '{}' if controls_only else (HERE/'menu-strips.json').read_text().strip())
    mapping = {} if controls_only else json.loads((root/'editor/files.json').read_text())
    if mapping:
        available = {entry['name'] for entry in data}
        for table, associations in mapping.items():
            missing = set(associations.values()) - available
            if missing:
                raise ValueError(f'Unknown icons in {table}: {sorted(missing)}')
    picker=picker.replace('@@FILEMAP@@',json.dumps(mapping,separators=(',', ':')).replace('<',r'\u003c'))
    picker=picker.replace('@@SYMBOLS@@',(out/'maple.svg').read_text())
    picker=picker.replace('@@DATA@@',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
    picker=picker.replace('@@MOTION@@',motion_dir).replace('@@PORTABLE@@',json.dumps(portable))
    picker=picker.replace('@@TITLE@@', 'Interface controls' if controls_only else 'Icon library')
    (out/'index.html').write_text(picker)
    print(f"Built {len(data)} icons, {sum(len(e['aliases']) for e in data)} aliases, "
          f"{sum(e['motion'] for e in data)} optional loops")
    return data
