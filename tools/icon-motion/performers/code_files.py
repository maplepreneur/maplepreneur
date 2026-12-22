"""Maplepreneur file illustrations. Coordinates are native 32-pixel cells.

A dark inset holds the emblem. The folded sheet and its colour key remain
visible above it, even when an editor scales the icon to half its size.
"""
from math import cos, sin, pi
from PIL import Image, ImageDraw, ImageFilter

# Ink, shade, accent and reflected light, in order of increasing value.
PALETTES = {
    'r': ('#762845','#CE395F','#FF6188','#FFACC0'),
    'o': ('#873D43','#D76242','#FC9867','#FFD09B'),
    'y': ('#8B4936','#DE883B','#FFD866','#FFF1A1'),
    'g': ('#265452','#4E9864','#A9DC76','#E0F8A5'),
    't': ('#185167','#298BA2','#78DCE8','#C2F9F5'),
    'b': ('#2A4175','#426FC1','#70B9FF','#BADFFF'),
    'v': ('#493879','#785ABE','#AB9DF2','#E0CDFF'),
    'p': ('#812F69','#C74A97','#FF8BC4','#FFCAE4'),
}
INK, CREAM, WHITE, EDGE, PAPER, BASE, STEEL = (
    '#1B1524','#FFF7D9','#FFFFFA','#56506A','#EDE2D7','#30283E','#AB98A5')
# Hand-set bitmaps. Triple glyphs use five columns each. Punctuation
# retains its own side bearings so dots and slashes remain distinct.
LETTERS = {
 'A':'0e11111f111111','B':'1e11111e11111e','C':'0f10101010100f',
 'D':'1e11111111111e','E':'1f10101e10101f','F':'1f10101e101010',
 'G':'0f10101711110f','H':'1111111f111111','I':'1f04040404041f',
 'J':'1f02020202120c','K':'11121418141211','L':'1010101010101f',
 'M':'111b1515111111','N':'11191515131111','O':'0e11111111110e',
 'P':'1e11111e101010','Q':'0e11111115120d','R':'1e11111e141211',
 'S':'0f10100e01011e','T':'1f040404040404','U':'1111111111110e',
 'V':'11111111110a04','W':'11111115151b11','X':'11110a040a1111',
 'Y':'11110a04040404','Z':'1f01020408101f','+':'0004041f040400',
 '#':'0a0a1f0a1f0a0a','!':'04040404040004','1':'040c040404040e',
 '2':'0e11010204081f','3':'1e01010e01011e','4':'02060a121f0202',
 '0':'0e11131519110e','5':'1f10101e01011e','6':'0e10101e11110e',
 '7':'1f010204040404','8':'0e11110e11110e','9':'0e11110f01010e',
 '@':'0e11171517100e','?':'0e110102040004','$':'040f140e051e04',
 '=':'00001f001f0000','*':'00150e1f0e1500','/':'01010204081010',
 '.':'00000000000606','~':'00000916000000',':':'00040400040400',
 '%':'19190204081313','-':'0000001f000000','>':'10080402040810',
 '<':'01020408040201','{':'03040408040403','}':'18040402040418',
 '_':'0000000000001f','|':'04040404040404','^':'040a1100000000',
}
# The two independent tables make it possible to retitle a file without
# changing its animation or its editor associations.
ITEMS = [
    ('FileHTML', 'HTML file'),
    ('FileCSS', 'CSS file'),
    ('FileJavaScript', 'JavaScript file'),
    ('FileTypeScript', 'TypeScript file'),
    ('FileJSX', 'JSX file'),
    ('FileTSX', 'TSX file'),
    ('FileReact', 'React file'),
    ('FileVue', 'Vue file'),
    ('FileSvelte', 'Svelte file'),
    ('FileAstro', 'Astro file'),
    ('FileAngular', 'Angular file'),
    ('FileNextJS', 'Next.js'),
    ('FileSass', 'Sass file'),
    ('FileSCSS', 'SCSS file'),
    ('FileLess', 'Less file'),
    ('FilePostCSS', 'PostCSS file'),
    ('FileTailwind', 'Tailwind file'),
    ('FileStylus', 'Stylus file'),
    ('FileHandlebars', 'Handlebars file'),
    ('FilePug', 'Pug file'),
    ('FileTwig', 'Twig file'),
    ('FileBlade', 'Blade file'),
    ('FileERB', 'ERB file'),
    ('FileHaml', 'Haml file'),
    ('FileRuby', 'Ruby file'),
    ('FileRails', 'Rails file'),
    ('FilePython', 'Python file'),
    ('FilePHP', 'PHP file'),
    ('FileJava', 'Java file'),
    ('FileKotlin', 'Kotlin file'),
    ('FileScala', 'Scala file'),
    ('FileGo', 'Go file'),
    ('FileRust', 'Rust file'),
    ('FileElixir', 'Elixir file'),
    ('FileErlang', 'Erlang file'),
    ('FileCrystal', 'Crystal file'),
    ('FileC', 'C file'),
    ('FileCpp', 'C++ file'),
    ('FileCSharp', 'C# file'),
    ('FileFSharp', 'F# file'),
    ('FileObjectiveC', 'Objective-C file'),
    ('FileSwift', 'Swift file'),
    ('FileDart', 'Dart file'),
    ('FileFortran', 'Fortran file'),
    ('FileZig', 'Zig file'),
    ('FileOdin', 'Odin file'),
    ('FileNim', 'Nim file'),
    ('FileAssembly', 'Assembly file'),
    ('FileClojure', 'Clojure file'),
    ('FileElm', 'Elm file'),
    ('FileGleam', 'Gleam file'),
    ('FileHaskell', 'Haskell file'),
    ('FileLisp', 'Lisp file'),
    ('FileOCaml', 'OCaml file'),
    ('FileReason', 'Reason file'),
    ('FileProlog', 'Prolog file'),
    ('FileLua', 'Lua file'),
    ('FilePerl', 'Perl file'),
    ('FileHare', 'Hare file'),
    ('FileHaxe', 'Haxe file'),
    ('FileShell', 'Shell file'),
    ('FileBash', 'Bash file'),
    ('FileFish', 'Fish file'),
    ('FileZsh', 'Zsh file'),
    ('FilePowerShell', 'PowerShell file'),
    ('FileBatch', 'Batch file'),
    ('FileAppleScript', 'AppleScript file'),
    ('FileCoffeeScript', 'CoffeeScript file'),
    ('FileSolidity', 'Solidity file'),
    ('FileWebAssembly', 'WebAssembly file'),
    ('FileOpenGL', 'OpenGL file'),
    ('FileBinary', 'Binary file'),
    ('FileJSON', 'JSON file'),
    ('FileJSONC', 'JSONC file'),
    ('FileYAML', 'YAML file'),
    ('FileTOML', 'TOML file'),
    ('FileXML', 'XML file'),
    ('FileCSV', 'CSV file'),
    ('FileR', 'R file'),
    ('FileJulia', 'Julia file'),
    ('FileMATLAB', 'MATLAB file'),
    ('FileJupyter', 'Jupyter file'),
    ('FilePolyglot', 'Polyglot notebook file'),
    ('FileSpark', 'Spark file'),
    ('FileSQL', 'SQL file'),
    ('FileMySQL', 'MySQL file'),
    ('FilePostgreSQL', 'PostgreSQL file'),
    ('FileSQLite', 'SQLite file'),
    ('FileHQL', 'HQL file'),
    ('FileGraphQL', 'GraphQL file'),
    ('FileGROQ', 'GROQ file'),
    ('FilePrisma', 'Prisma file'),
    ('FileProtocolBuffers', 'Protocol Buffers file'),
    ('FileOpenAPI', 'OpenAPI file'),
    ('FileFlink', 'Flink file'),
    ('FileHTTP', 'HTTP file'),
    ('FileMarkdown', 'Markdown file'),
    ('FileMDX', 'MDX file'),
    ('FileReST', 'reStructuredText file'),
    ('FileTeX', 'TeX file'),
    ('FileREADME', 'README file'),
    ('FileTODO', 'TODO file'),
    ('FileLicense', 'License file'),
    ('FileChangelog', 'Changelog file'),
    ('FileAsciiDoc', 'AsciiDoc file'),
    ('FileOrg', 'Org file'),
    ('FileLog', 'Log file'),
    ('FileDiff', 'Diff file'),
    ('FileVite', 'Vite file'),
    ('FileWebpack', 'Webpack file'),
    ('FileRollup', 'Rollup file'),
    ('FileGulp', 'Gulp file'),
    ('FileGrunt', 'Grunt file'),
    ('FileBun', 'Bun file'),
    ('FileNodeJS', 'Node.js'),
    ('FileDeno', 'Deno file'),
    ('FileAdonisJS', 'AdonisJS file'),
    ('FileGradle', 'Gradle file'),
    ('FileMaven', 'Maven file'),
    ('FileMakefile', 'Makefile'),
    ('FileNPM', 'npm file'),
    ('FileYarn', 'Yarn file'),
    ('FilePNPM', 'pnpm file'),
    ('FilePackageJSON', 'package.json'),
    ('FileLock', 'Dependency lock file'),
    ('FileGemfile', 'Gemfile'),
    ('FileGemspec', 'Gemspec file'),
    ('FileCargo', 'Cargo file'),
    ('FileGoMod', 'go.mod'),
    ('FilePyProject', 'pyproject.toml'),
    ('FileRequirements', 'Requirements file'),
    ('FileComposer', 'Composer file'),
    ('FileDocker', 'Dockerfile'),
    ('FileDockerCompose', 'Docker Compose file'),
    ('FileAnsible', 'Ansible file'),
    ('FileTerraform', 'Terraform file'),
    ('FileKubernetes', 'Kubernetes file'),
    ('FileHelm', 'Helm file'),
    ('FileNginx', 'Nginx file'),
    ('FileApache', 'Apache file'),
    ('FileNix', 'Nix file'),
    ('FileEnv', '.env'),
    ('FileINI', 'INI file'),
    ('FileConfig', 'Config file'),
    ('FileGit', 'Git file'),
    ('FileGitIgnore', '.gitignore'),
    ('FileGitAttributes', '.gitattributes'),
    ('FileGitModules', '.gitmodules'),
    ('FileGitHubActions', 'GitHub Actions file'),
    ('FileGitLabCI', 'GitLab CI file'),
    ('FileJenkinsfile', 'Jenkinsfile'),
    ('FileEditorConfig', 'EditorConfig file'),
    ('FileESLint', 'ESLint file'),
    ('FileOXC', 'OXC file'),
    ('FileStylelint', 'Stylelint file'),
    ('FilePrettier', 'Prettier file'),
    ('FileTest', 'Test file'),
    ('FileVitest', 'Vitest file'),
    ('FileJest', 'Jest file'),
    ('FileRSpec', 'RSpec file'),
    ('FileCypress', 'Cypress file'),
    ('FilePlaywright', 'Playwright file'),
    ('FileSublime', 'Sublime file'),
    ('FileVisualStudio', 'Visual Studio file'),
    ('FileVSCode', 'VS Code file'),
    ('FileVim', 'Vim file'),
    ('FileEmacs', 'Emacs file'),
    ('FileDebug', 'Debug file'),
    ('FileAgents', 'AGENTS.md'),
    ('FileClaude', 'CLAUDE.md'),
    ('FileGemini', 'GEMINI.md'),
    ('FileSkill', 'SKILL.md'),
    ('FilePrompt', 'Prompt file'),
    ('FileCopilot', 'Copilot file'),
    ('FileCursor', 'Cursor file'),
    ('FileKimi', 'KIMI.md'),
    ('FileModel', 'Model file'),
    ('FileSymlink', 'Symlink file'),
    ('FileSource', 'Source file'),
    ('FileHaxeAlt', 'Haxe alternate file'),
    ('FileSVG', 'SVG file'),
    ('FilePNG', 'PNG file'),
    ('FileJPEG', 'JPEG file'),
    ('FileWebP', 'WebP file'),
    ('FileGIF', 'GIF file'),
    ('FileICO', 'ICO file'),
    ('FileAVIF', 'AVIF file'),
    ('FilePSD', 'PSD file'),
    ('FileIllustrator', 'Illustrator file'),
    ('FileFigma', 'Figma file'),
    ('FileMP4', 'MP4 file'),
    ('FileMP3', 'MP3 file'),
    ('FileNuxt', 'Nuxt file'),
    ('FileRemix', 'Remix file'),
    ('FileSolid', 'SolidJS file'),
    ('FileTailwindConfig', 'Tailwind config file'),
    ('FileBootstrap', 'Bootstrap file'),
    ('FileLaravel', 'Laravel file'),
    ('FileDjango', 'Django file'),
    ('FileFlask', 'Flask file'),
    ('FilePhoenix', 'Phoenix file'),
    ('FileSpring', 'Spring file'),
    ('FileAndroid', 'Android file'),
    ('FileiOS', 'iOS file'),
    ('FileCHeader', 'C header file'),
    ('FileCppHeader', 'C++ header file'),
    ('FileCMake', 'CMake file'),
    ('FileDotNet', '.NET'),
    ('FileGradleKTS', 'Gradle Kotlin file'),
    ('FileTSConfig', 'tsconfig.json'),
    ('FileVagrantfile', 'Vagrantfile'),
    ('FileProcfile', 'Procfile'),
    ('FileProjectRoot', 'Project root'),
    ('FileProjectRootOpen', 'Open project root'),
    ('FileFolderSelected', 'Selected folder'),
    ('FileFolderSelectedOpen', 'Selected open folder'),
    ('OneSec', 'one sec'),
]
MARKS = {
    'FileHTML': ('o', '<>'),
    'FileCSS': ('b', '#'),
    'FileJavaScript': ('y', 'JS'),
    'FileTypeScript': ('b', 'TS'),
    'FileJSX': ('y', 'JSX'),
    'FileTSX': ('b', 'TSX'),
    'FileReact': ('t', 'atom'),
    'FileVue': ('g', 'vue'),
    'FileSvelte': ('o', 'S'),
    'FileAstro': ('v', 'AST'),
    'FileAngular': ('r', 'A'),
    'FileNextJS': ('v', 'N'),
    'FileSass': ('p', 'S'),
    'FileSCSS': ('p', 'SCS'),
    'FileLess': ('b', 'LES'),
    'FilePostCSS': ('o', 'PC'),
    'FileTailwind': ('t', 'wave'),
    'FileStylus': ('g', 'STY'),
    'FileHandlebars': ('y', 'HBS'),
    'FilePug': ('o', 'P'),
    'FileTwig': ('g', 'TWG'),
    'FileBlade': ('r', 'BLD'),
    'FileERB': ('r', '<%>'),
    'FileHaml': ('p', '%H'),
    'FileRuby': ('r', 'gem'),
    'FileRails': ('r', 'rail'),
    'FilePython': ('b', 'python'),
    'FilePHP': ('v', 'PHP'),
    'FileJava': ('o', 'cup'),
    'FileKotlin': ('v', 'K'),
    'FileScala': ('r', 'SC'),
    'FileGo': ('t', 'GO'),
    'FileRust': ('o', 'gear'),
    'FileElixir': ('v', 'drop'),
    'FileErlang': ('r', 'E'),
    'FileCrystal': ('r', 'CR'),
    'FileC': ('b', 'C'),
    'FileCpp': ('b', 'C++'),
    'FileCSharp': ('v', 'C#'),
    'FileFSharp': ('b', 'F#'),
    'FileObjectiveC': ('t', 'OC'),
    'FileSwift': ('o', 'SW'),
    'FileDart': ('b', 'DT'),
    'FileFortran': ('v', 'F'),
    'FileZig': ('y', 'Z'),
    'FileOdin': ('o', 'OD'),
    'FileNim': ('y', 'crown'),
    'FileAssembly': ('o', 'ASM'),
    'FileClojure': ('g', 'CLJ'),
    'FileElm': ('t', 'ELM'),
    'FileGleam': ('p', 'star'),
    'FileHaskell': ('v', 'HS'),
    'FileLisp': ('r', 'LSP'),
    'FileOCaml': ('o', 'ML'),
    'FileReason': ('r', 'RE'),
    'FileProlog': ('y', 'PL'),
    'FileLua': ('v', 'moon'),
    'FilePerl': ('t', 'PER'),
    'FileHare': ('o', 'HR'),
    'FileHaxe': ('y', 'HX'),
    'FileShell': ('g', 'term'),
    'FileBash': ('g', 'B$'),
    'FileFish': ('t', 'fish'),
    'FileZsh': ('v', 'Z$'),
    'FilePowerShell': ('b', 'PS'),
    'FileBatch': ('b', 'BAT'),
    'FileAppleScript': ('r', 'AS'),
    'FileCoffeeScript': ('y', 'CS'),
    'FileSolidity': ('y', 'SOL'),
    'FileWebAssembly': ('v', 'WA'),
    'FileOpenGL': ('b', 'GL'),
    'FileBinary': ('t', '01'),
    'FileJSON': ('y', '{}'),
    'FileJSONC': ('v', '{/}'),
    'FileYAML': ('r', 'YML'),
    'FileTOML': ('o', 'TML'),
    'FileXML': ('o', '</>'),
    'FileCSV': ('g', 'grid'),
    'FileR': ('b', 'R'),
    'FileJulia': ('v', 'JL'),
    'FileMATLAB': ('o', 'MAT'),
    'FileJupyter': ('o', 'orbit'),
    'FilePolyglot': ('t', 'book'),
    'FileSpark': ('y', 'SPK'),
    'FileSQL': ('t', 'db'),
    'FileMySQL': ('o', 'MY'),
    'FilePostgreSQL': ('b', 'PG'),
    'FileSQLite': ('b', 'LIT'),
    'FileHQL': ('v', 'HQL'),
    'FileGraphQL': ('p', 'graph'),
    'FileGROQ': ('t', 'GQ'),
    'FilePrisma': ('v', 'PR'),
    'FileProtocolBuffers': ('y', 'PB'),
    'FileOpenAPI': ('g', 'API'),
    'FileFlink': ('r', 'FL'),
    'FileHTTP': ('t', 'www'),
    'FileMarkdown': ('b', 'md'),
    'FileMDX': ('y', 'MDX'),
    'FileReST': ('v', 'RST'),
    'FileTeX': ('t', 'TEX'),
    'FileREADME': ('g', 'book'),
    'FileTODO': ('y', 'todo'),
    'FileLicense': ('y', 'seal'),
    'FileChangelog': ('v', 'chg'),
    'FileAsciiDoc': ('b', 'AD'),
    'FileOrg': ('o', 'ORG'),
    'FileLog': ('g', 'LOG'),
    'FileDiff': ('r', '+-'),
    'FileVite': ('v', 'bolt'),
    'FileWebpack': ('b', 'cube'),
    'FileRollup': ('r', 'R'),
    'FileGulp': ('o', 'GLP'),
    'FileGrunt': ('y', 'GR'),
    'FileBun': ('y', 'bun'),
    'FileNodeJS': ('g', 'hex'),
    'FileDeno': ('t', 'D'),
    'FileAdonisJS': ('v', 'AD'),
    'FileGradle': ('g', 'GD'),
    'FileMaven': ('r', 'MV'),
    'FileMakefile': ('o', 'MK'),
    'FileNPM': ('r', 'NPM'),
    'FileYarn': ('b', 'YN'),
    'FilePNPM': ('y', 'PN'),
    'FilePackageJSON': ('y', 'PKG'),
    'FileLock': ('y', 'lock'),
    'FileGemfile': ('r', 'gemfile'),
    'FileGemspec': ('r', 'GS'),
    'FileCargo': ('o', 'box'),
    'FileGoMod': ('t', 'MOD'),
    'FilePyProject': ('b', 'TOM'),
    'FileRequirements': ('t', 'REQ'),
    'FileComposer': ('v', 'CP'),
    'FileDocker': ('b', 'ship'),
    'FileDockerCompose': ('t', 'DC'),
    'FileAnsible': ('r', 'ANS'),
    'FileTerraform': ('v', 'TF'),
    'FileKubernetes': ('b', 'wheel'),
    'FileHelm': ('t', 'HM'),
    'FileNginx': ('g', 'NG'),
    'FileApache': ('r', 'HT'),
    'FileNix': ('v', 'snow'),
    'FileEnv': ('y', 'key'),
    'FileINI': ('t', 'INI'),
    'FileConfig': ('v', 'cfg'),
    'FileGit': ('o', 'git'),
    'FileGitIgnore': ('r', 'ignore'),
    'FileGitAttributes': ('v', 'GA'),
    'FileGitModules': ('b', 'GM'),
    'FileGitHubActions': ('b', 'play'),
    'FileGitLabCI': ('o', 'CI'),
    'FileJenkinsfile': ('r', 'J'),
    'FileEditorConfig': ('t', 'EC'),
    'FileESLint': ('v', 'ES'),
    'FileOXC': ('b', 'OX'),
    'FileStylelint': ('p', 'SL'),
    'FilePrettier': ('y', 'fmt'),
    'FileTest': ('g', 'check'),
    'FileVitest': ('y', 'vit'),
    'FileJest': ('r', 'chk'),
    'FileRSpec': ('r', 'RS'),
    'FileCypress': ('g', 'CY'),
    'FilePlaywright': ('t', 'PW'),
    'FileSublime': ('o', 'ST'),
    'FileVisualStudio': ('v', 'VS'),
    'FileVSCode': ('b', 'VSC'),
    'FileVim': ('g', 'V'),
    'FileEmacs': ('v', 'EM'),
    'FileDebug': ('r', 'bug'),
    'FileAgents': ('o', 'AG'),
    'FileClaude': ('o', 'sun'),
    'FileGemini': ('b', 'star'),
    'FileSkill': ('y', 'SK'),
    'FilePrompt': ('v', 'prompt'),
    'FileCopilot': ('b', 'bot'),
    'FileCursor': ('p', 'CUR'),
    'FileKimi': ('b', 'K'),
    'FileModel': ('t', 'ML'),
    'FileSymlink': ('t', 'link'),
    'FileSource': ('g', 'SRC'),
    'FileHaxeAlt': ('o', 'HXA'),
    'FileSVG': ('o', 'pen'),
    'FilePNG': ('t', 'pic'),
    'FileJPEG': ('b', 'JPG'),
    'FileWebP': ('g', 'WP'),
    'FileGIF': ('p', 'gif'),
    'FileICO': ('y', 'ico'),
    'FileAVIF': ('v', 'AV'),
    'FilePSD': ('b', 'PSD'),
    'FileIllustrator': ('o', 'AI'),
    'FileFigma': ('p', 'FIG'),
    'FileMP4': ('r', 'play'),
    'FileMP3': ('v', 'note'),
    'FileNuxt': ('g', 'mount'),
    'FileRemix': ('p', 'RM'),
    'FileSolid': ('b', 'SO'),
    'FileTailwindConfig': ('t', 'TW'),
    'FileBootstrap': ('v', 'B'),
    'FileLaravel': ('r', 'L'),
    'FileDjango': ('g', 'DJ'),
    'FileFlask': ('t', 'FLK'),
    'FilePhoenix': ('o', 'PHX'),
    'FileSpring': ('g', 'SP'),
    'FileAndroid': ('g', 'AND'),
    'FileiOS': ('b', 'IOS'),
    'FileCHeader': ('t', 'H'),
    'FileCppHeader': ('v', 'H++'),
    'FileCMake': ('b', 'CM'),
    'FileDotNet': ('v', 'NET'),
    'FileGradleKTS': ('o', 'KTS'),
    'FileTSConfig': ('b', 'TSC'),
    'FileVagrantfile': ('b', 'V'),
    'FileProcfile': ('o', 'PRC'),
    'FileProjectRoot': ('v', 'root'),
    'FileProjectRootOpen': ('v', 'rootopen'),
    'FileFolderSelected': ('y', 'select'),
    'FileFolderSelectedOpen': ('y', 'selectopen'),
}


def _one_sec(t):
    """A little interruption. Each layer is drawn on the same 32-cell grid."""
    from PIL import ImageColor
    paint = {
        'k': INK, 'w': CREAM, 'y': '#FFD866',
        'd': '#452336', 'b': '#783742', 'c': '#AE5138', 'h': '#F28A4A',
        's': '#A44945', 't': '#E8845B', 'a': '#FFB97E', 'l': '#FFDA9E',
        'r': '#842647', 'p': '#D33760', 'm': '#FF6188', 'e': '#FFADB0',
        'v': '#53416E', 'z': '#FF9075'
    }
    paint = {k:ImageColor.getrgb(v)+(255,) for k,v in paint.items()}
    art = Image.new('RGBA', (32, 32))

    def stamp(x, y, *lines):
        for j, row in enumerate(lines, y):
            for i, c in enumerate(row, x):
                if c != '.':
                    art.putpixel((i, j), paint[c])

    # A coral hoodie with a ribbed collar and two drawstrings.
    stamp(1, 20,
        '.....kkkkkkkkk......',
        '...kkmmkssssskpkkk..',
        '..kmeepkatttakpmmpk.',
        '..kempprkllakrpmmrk.',
        '.kmeemmprkkkrpmmprpk',
        'kweempkmprvrpmkmpprk',
        'kemmmrkpmprpmrkpmprk',
        'kmmmpwkprmrprkwrpmrk',
        'kmpppwkprprprkwrpmrk',
        'kppprpppprrrppprprkk',
        '.kkkkkkkkkkkkkkkkk..')

    # Forelock, cheek, then eyes and mouth, on independent beats.
    nod = int(.36 <= t < .58 or 1.23 <= t < 1.48 or 3.19 <= t < 3.51)
    relaxed = int(2.13 <= t < 3.55)
    x, y = 1, 2+nod
    stamp(x,y,
        '........kkkkkkk......',
        '.....kkkhhcccbbkk....',
        '...kkhyhcccbbbcbbk...',
        '..kcwyycccbbbbbbddk..',
        '.khyyhcbccyhhhccbddk.',
        '.khhccbbchhcccbbbddk.',
        '..kbbbbcbbddccbcbddk.',
        '.kcbdbbdlllabdcbbddk.',
        '.kdbkwlllalllllatddk.',
        '.kdbkwalllllllllatdk.',
        '.kdkwlllllllllllaadk.',
        '.kdkllllllllllllaatk.',
        '.kkallllllllllllaatk.',
        'kalkllllllllllllaatk.',
        'kastllllllllllllaask.',
        '.kstazzzllllllzztatk.',
        '..kkallllllllllaatk..',
        '....kallllllllaatk...',
        '.....kaalllllaatk....',
        '......ktaaaaatak.....',
        '.......kksstskk......',
        '.........kkkk........')
    # One brow leads the little nod. The glance to the side is brief:
    # the important beat is holding eye contact when the finger comes up.
    stamp(6, 11+nod+relaxed, '.ddd', 'd...')
    stamp(13, 12+nod, '...dd' if not relaxed else '.ddd.', 'ddd..' if not relaxed else '....d')
    for eye in (6, 14):
        if 1.26 <= t < 1.40 or 3.34 <= t < 3.46:
            stamp(eye, 16+nod, 'kkkk')
        elif 1.2 <= t < 1.46 or 3.28 <= t < 3.52:
            stamp(eye, 16+nod, 'kkkk','wkkw')
        elif 2.36 <= t < 3.34:
            stamp(eye, 15+nod, 'wwwk','wwkk','wwkk')
        else:
            stamp(eye, 15+nod, 'wwkw','wkkw','wkkw')
    stamp(11, 17+nod, '.a','tt')
    if .14 <= t < .36:
        stamp(10, 19+nod, '.kk.', 'kppk', '.kk.')
    elif .36 <= t < .52 or .76 <= t < .88:
        stamp(9, 19+nod, 'kkkkkk','skwwks')
    elif .52 <= t < .76:
        stamp(9, 19+nod, 'kkkkkk', 'kwwwk.', '.kpmk.')
    elif relaxed:
        stamp(10, 20+nod, 'kkkk')
    else:
        stamp(9, 19+nod, '....kk','kkkk..')

    # The elbow stays planted. Let the wrist ease down and the fingertip
    # lean out a little, then bring the finger up with a quick overshoot.
    def pose(*keys):
        for (a, v), (b, u) in zip(keys, keys[1:]):
            if t < b:
                q = (t-a)/(b-a)
                return round(v + (u-v) * q*q*(3-2*q))
        return keys[-1][1]

    drop = pose((0,0), (.51,0), (.70,1), (.98,0), (1.85,0), (2.43,2),
                (3.18,2), (3.35,3), (3.73,-1), (3.95,0))
    lean = pose((0,0), (.48,0), (.68,1), (.93,0), (1.88,0), (2.45,2),
                (3.30,2), (3.70,0), (4,0))
    # Sleeve and cuff, clipped to the silhouette's bottom row.
    stamp(20, 25, '.kkkkkkkk.', 'kweemmmmmrk', 'kmmmpmpprrk',
          'kppprpprrrk', 'krpprprrrk.', '.kkkkkkkk..')
    # Curled fingers. The thumb folds across in front of them.
    stamp(18, 15+drop,
        '....klakk....',
        '....klklakk..',
        '....klklaklkk',
        '...kkaklakalk',
        '..kwlkkatkatk',
        '.kwlllakksktk',
        '.klaatakkktsk',
        '.klakkktattk.',
        '..kallllaatk.',
        '..kalaaattsk.',
        '...ktttttsk..',
        '..kmkkkkkkmk.')
    stamp(19, 26+drop, 'kk')
    if drop > 0:
        stamp(19, 27+drop, 'kkmmmmmpprk' if drop < 3 else 'kkkkkkkkkkk')
    stamp(19, 30, 'kkkkkkkkkkk')
    # Shade the stepped contour at every change of angle.
    pos = [round(lean*(8-i)/8) for i in range(9)]
    for i, dx in enumerate(pos[:-1]):
        row = 7 + drop + i
        stamp(22+dx, row, ('.kk.', 'kwwk')[i] if i < 2 else 'klak')
        if pos[i+1] != dx:
            stamp(21+dx, row, 'k')
            stamp(25+dx, row+1, 'k')

    # Three little beats of sunlight radiate out from the fingertip.
    flash = min(t, 4-t)
    if flash <= .26:
        stamp(21,1,
            '...kk.....',
            '..kwyk....',
            'k.kyyk..kk',
            'yk.kk..kyk',
            'kyk...kywk',
            '.k....kyk.',
            '.......k..')
        stamp(20, 4, 'k')
    elif flash <= .36:
        stamp(23, 2, '.kk.','kyyk','.kk.')
        stamp(28, 4, '.k.', 'kyk', '.k.')
    elif flash <= .45:
        stamp(24, 2, '.k.', 'kyk', '.k.')
    return art


def draw(name, seconds):
    t = seconds % 4
    if name == 'OneSec':
        return _one_sec(t)
    art = Image.new('RGBA', (32, 32))
    pen = ImageDraw.Draw(art)
    def box(x,y,u,v,c):
        pen.rectangle((x,y,u,v),c)
    def dot(x,y,c):
        pen.point((x,y),c)
    def line(coords,c,w=1):
        pen.line(coords,c,w)
    def poly(coords,c):
        pen.polygon(coords,c)
    def disk(x,y,r,c):
        pen.ellipse((x-r,y-r,x+r,y+r),c)
    def ellipse(x,y,rx,ry,c):
        pen.ellipse((x-rx,y-ry,x+rx,y+ry),c)
    def rect(x,y,u,v,c,r=1):
        pen.rounded_rectangle((x,y,u,v),radius=r,fill=c)
    def finish():
        outline = art.getchannel('A').filter(ImageFilter.MaxFilter(3))
        base = Image.new('RGBA',art.size,INK)
        base.putalpha(outline)
        base.alpha_composite(art)
        out = Image.new('RGBA',art.size)
        out.paste(base,(0,-round(.91*sin(pi*t))))
        return out
    pal, mark = MARKS[name]
    low,mid,bright,high = PALETTES[pal]
    gold = '#FFD866' if pal!='y' else '#FF6188'
    if mark.startswith(('root','select')):
        rect(3,9,28,25,low,2)
        rect(4,6,13,15,mid,2)
        box(5,7,12,8,high)
        line([12,7,16,11,27,11],bright,2)
        box(5,14,27,23,BASE)
        rect(7,11,26,20,PAPER)
        box(8,11,24,11,CREAM)
        x=2 if mark.endswith('open') else 0
        poly([4,25,4+x,14,28+x,14,27,25],INK)
        poly([5,24,5+x,15,27+x,15,26,24],bright)
        line([6+x,15,26+x,15],high)
        box(6,23,25,24,mid)
        if mark.startswith('root'):
            poly([11,20,16,16,21,20,19,20,19,23,13,23,13,20],low)
            box(15,21,16,23,high)
        else:line([12,19,15,22,20,17],low,2)
        dot(6+x,15,CREAM)
        box(5,6,10,6,CREAM)
        box(7,11,23,11,WHITE)
        box(8,12,25,12,PAPER)
        box(9,13,25,13,STEEL)
        box(25,18,26,22,mid)
        dot(24,23,EDGE)
        dot(7+x,16,WHITE)
        return finish()
    # Folded paper with a coloured index tab and a dark enamel badge.
    rect(6,3,25,28,low,2)
    box(19,3,25,9,(0,0,0,0))
    poly([6,4,7,3,18,3,25,10,25,26,24,27,6,27],mid)
    poly([6,4,7,3,18,3,24,9,24,25,23,26,6,26],PAPER)
    box(7,3,17,3,WHITE)
    box(6,4,7,23,CREAM)
    box(8,5,14,6,mid)
    box(8,5,13,5,bright)
    box(8,8,10,8,STEEL)
    box(12,8,15,8,STEEL)
    poly([17,3,25,11,18,11,17,10],EDGE)
    poly([18,3,24,9,18,9],bright)
    line([18,4,18,9,23,9],mid)
    line([18,3,24,9],high)
    dot(19,5,CREAM)
    box(8,25,18,25,STEEL)
    box(20,25,22,25,mid)
    rect(3,10,28,24,INK,2)
    rect(4,11,27,23,low)
    rect(4,11,26,22,BASE)
    box(5,11,25,11,mid)
    box(5,11,14,11,bright)
    box(5,22,25,22,EDGE)
    box(5,22,10,22,low)
    dot(5,11,CREAM)
    def title(text):
        thick=2 if len(text)<3 else 1
        pitch=5*thick+(2 if len(text)==2 else 1)
        start=16-(pitch*(len(text)-1)+5*thick)//2
        for i,ch in enumerate(text):
            for row,bits in enumerate(bytes.fromhex(LETTERS[ch])):
                for col in range(5):
                    if bits & (16>>col):
                        x=start+pitch*i+thick*col
                        colour=high if row<2 else bright
                        if i==len(text)-1 and len(text)==3:colour=CREAM
                        box(x,13+row,x+thick-1,13+row,colour)
                        if row==6:box(x,20,x+thick-1,20,low)
    if mark=='atom':
        for a in range(3):
            angle=a*pi/3+.07*sin(pi*t)
            line([(round(15.5+8*cos(z/12)*cos(angle)-2*sin(z/12)*sin(angle)),
                   round(16.6+4.7*cos(z/12)*sin(angle)+2.7*sin(z/12)*cos(angle)))
                  for z in range(77)],bright)
        box(15,16,16,17,CREAM)
    elif mark in ('vue','mount'):
        poly([7,13,12,13,16,17,20,13,24,13,16,21],bright)
        poly([11,13,14,13,16,15,18,13,21,13,16,18],high)
        if mark=='mount':
            box(7,12,24,21,BASE)
            line([7,20,13,13,18,20,7,20],bright,2)
            line([14,17,18,13,24,20,18,20],high,2)
    elif mark in ('star','sun','snow','wheel','gear'):
        count=4 if mark=='star' else 8 if mark in ('snow','wheel') else 12
        for j in range(count):
            a=2*pi*j/count+.14*sin(pi*t)
            dx,dy=round(6*cos(a)),round(4*sin(a))
            line([15,17,15+dx,17+dy],bright,2 if mark!='snow' else 1)
        if mark in ('gear','wheel'):
            ellipse(15,17,5,4,bright)
            ellipse(15,17,3,2,BASE)
            if mark=='wheel':line([11,17,19,17],high)
            else:box(14,16,16,17,high)
        else:
            disk(15,17,2,bright)
            dot(15,16,CREAM)
        if mark=='star':
            line([21,13,21,15],gold)
            line([20,14,22,14],gold)
    elif mark=='wave':
        for y in (15,19):
            line([(x,round(y+1.35*sin(.61*x-pi*t))) for x in range(7,25)],bright,2)
    elif mark in ('gem','gemfile','crystal'):
        colour=bright if mark!='crystal' else high
        poly([8,16,11,13,20,13,23,16,16,21],mid)
        poly([8,16,11,13,20,13,23,16],colour)
        poly([13,16,16,13,19,16,16,21],high if mark!='crystal' else bright)
        line([9,16,22,16],low)
        line([11,14,14,14],CREAM)
        if mark=='gemfile':line([19,19,21,21,25,16],WHITE,2)
    elif mark=='rail':
        for i in range(7):
            line([8+i*2,20-(i*i//6),8+i*2,21-(i*i//6)],bright,2)
        line([9,17,16,16,22,12],high)
    elif mark=='python':
        rect(11,12,20,16,bright)
        rect(8,14,12,19,bright)
        rect(11,17,20,21,gold)
        rect(19,14,23,19,gold)
        line([13,17,17,17,19,15],BASE)
        dot(13,13,INK)
        dot(18,20,INK)
    elif mark in ('cup','bun'):
        rect(10,16,19,20,high,2)
        if mark=='cup':
            line([19,16,22,16,22,18,19,19],bright)
            for x in (13,16): line([x,15,x+round(sin(pi*t)),13],bright)
            line([9,21,21,21],mid)
        else:
            ellipse(15,17,7,4,bright)
            box(12,16,12,17,INK)
            box(18,16,18,17,INK)
            dot(15,18,mid)
    elif mark=='drop':
        poly([18,12,12,16,11,19,14,21,18,21,20,19],bright)
        line([17,14,13,18,14,19],high)
    elif mark=='crown':
        poly([9,13,13,16,16,12,19,16,22,13,20,20,11,20],bright)
        line([11,19,20,19],mid)
    elif mark in ('term','prompt'):
        line([9,13,13,17,9,20],bright,2)
        if t%2<1.55:box(16,19,22,20,high)
        if mark=='prompt':box(16,14,21,15,bright)
    elif mark=='fish':
        ellipse(14,17,6,3,bright)
        poly([19,17,23,14,23,20],high)
        dot(11,16,INK)
        dot(9,13,gold)
    elif mark=='moon':
        disk(15,17,4,bright)
        disk(17,15,3,BASE)
        dot(20,15,CREAM)
    elif mark in ('grid','log','chg','fmt','diff','todo'):
        for i,y in enumerate((13,16,19)):
            col=(gold,high,bright)[i]
            box(9,y,10,y+1,col)
            box(13,y,22-i*2,y+1,bright if mark!='fmt' else col)
            if mark=='grid':
                box(16,y,16,y+1,BASE)
                box(18,y,22,y+1,col)
            if mark=='log':box(12,y,23,y+1,bright if i!=2 else high)
            if mark=='chg':line([9,y,9,y+2],high)
        if mark in ('todo','diff'):
            box(16,15,24,21,BASE)
            line([17,18,19,20,24,15],high,2)
            if mark=='diff':line([10,15,10,18],CREAM)
    elif mark in ('orbit','graph','net','www'):
        ellipse(16,17,7,4,bright)
        ellipse(16,17,6,3,BASE)
        if mark=='www':
            line([9,17,23,17],high)
            line([16,13,13,17,16,21,19,17,16,13],bright)
        else:
            if mark!='orbit':line([10,18,16,13,20,20,10,18],bright)
            for x,y in [(10,13),(21,20),(22,15)]:disk(x,y,1,high)
    elif mark in ('db','book'):
        if mark=='db':
            for y in (19,16,13):
                ellipse(16,y+1,6,2,low)
                ellipse(16,y,6,1,bright)
            line([13,13,16,13],CREAM)
        else:
            for x in [8,16]:
                rect(x,13,x+6,20,high if x==8 else bright)
                for y in (15,17):box(x+1,y,x+4,y,mid)
            box(15,15,15,21,mid)
    elif mark=='md':
        line([7,20,7,13,11,18,15,13,15,20],bright,2)
        box(20,13,21,18,high)
        poly([17,17,24,17,20,21],high)
    elif mark=='seal':
        poly([13,16,11,21,16,19,21,21,19,16],gold)
        disk(16,16,3,bright)
        dot(15,15,CREAM)
    elif mark in ('bolt','vit'):
        poly([16,12,21,12,17,16,21,16,12,21,14,17,10,17],gold if mark=='bolt' else bright)
        if mark=='vit':line([16,19,19,21,24,15],PALETTES['g'][2],2)
    elif mark in ('cube','box','hex'):
        poly([9,15,16,12,22,15,22,19,16,21,9,19],bright)
        poly([9,15,16,17,22,15,22,19,16,21,9,19],mid)
        if mark=='hex':poly([11,16,16,14,20,16,20,18,16,20,11,18],BASE)
        else:line([12,14,18,16,18,18],high)
    elif mark in ('lock','key'):
        if mark=='lock':
            rect(12,12,19,18,high,2)
            box(14,14,17,17,BASE)
            rect(10,16,21,21,bright)
            box(15,17,16,19,low)
        else:
            disk(12,16,4,bright)
            disk(12,16,2,BASE)
            line([16,16,23,16],high,2)
            box(21,17,22,19,high)
    elif mark=='ship':
        for x in range(9,19,3):box(x,15,x+1,16,bright)
        for x in (12,15):box(x,12,x+1,13,high)
        poly([7,18,21,18,23,15,24,16,20,20,18,21,11,21],bright)
        dot(11,19,INK)
    elif mark in ('git','ignore'):
        poly([8,17,15,12,23,17,15,21],bright)
        line([13,13,19,17,15,15,15,19],INK)
        for x,y in [(19,17),(15,19),(15,15)]:disk(x,y,1,INK)
        if mark=='ignore':line([17,20,22,13],CREAM,2)
    elif mark in ('play','check','chk','bug','bot','cfg'):
        if mark=='play':poly([12,12,21,17,12,21],bright)
        if mark in ('check','chk'):line([9,17,13,20,22,13],bright,3)
        if mark in ('bug','bot'):
            if mark=='bug':
                for y in (14,17,20):box(8,y,23,y,mid)
            else:
                box(15,12,16,15,high)
                box(8,16,23,18,mid)
            rect(10,14,21,20,bright,2)
            for x in (13,17):box(x,16,x+1,16 if .9<t<1.13 else 18,INK)
        if mark=='cfg':title('CFG')
    elif mark=='link':
        for x in (8,15):
            rect(x,14,x+8,19,bright,2)
            box(x+2,16,x+6,17,BASE)
        box(13,16,18,17,high)
    elif mark in ('pen','pic','ico','gif','note'):
        if mark=='pen':
            poly([12,20,12,15,20,12,18,19],bright)
            line([12,20,16,16],BASE)
            disk(16,16,1,BASE)
        if mark=='pic':
            poly([7,20,13,13,18,18,21,15,25,20],bright)
            poly([11,16,13,13,15,16],CREAM)
            disk(19,14,1,gold)
        if mark=='ico':
            line([8,13,22,13,22,20,8,20,8,13],high)
            poly([13,15,19,18,16,19,14,21],bright)
        if mark=='gif':
            for x in (10,16,22):disk(x,17,2 if x==10+6*int(t*3%3) else 1,bright)
        if mark=='note':
            line([14,19,14,14,21,13,21,18],bright,2)
            ellipse(12,19,2,1,high)
            ellipse(19,18,2,1,high)
    else:
        title(mark)
    # Narrow reflection passes over the enamel once per cycle.
    if 1.33<t<2.55:
        x=round((t-1.33)*24)
        for y in range(11,23):
            u=x+(22-y)//3
            if 5<=u<=25:
                colour=art.getpixel((u,y))[:3]
                if colour==tuple(bytes.fromhex(BASE[1:])):dot(u,y,EDGE)
                elif colour==tuple(bytes.fromhex(bright[1:])):dot(u,y,CREAM)
    return finish()
