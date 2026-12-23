"""Build the index of pixel controls and common migration aliases."""
from pathlib import Path
import re,json
MODEL_SHEETS = json.loads(Path(__file__).with_name('models.json').read_text())
GROUPS={
'Navigation': 'Home Menu Search Grid ArrowLeft ArrowRight ArrowUp ArrowDown ChevronLeft ChevronRight ChevronUp ChevronDown ExternalLink Refresh More MoreVertical',
'Common actions':'Plus Minus Close Check Filter Sliders Gear Download Upload Star Bookmark Heart Clock Calendar Undo Redo',
'Forms and selection':'Square SquareCheck SquareMinus Circle CircleDot ToggleOff ToggleOn CaretLeft CaretRight CaretUp CaretDown Sort SortUp SortDown Drag Grip',
'Status and help':'Info Question Success Error Warning Ban Alert Flag Spinner Bolt Lightbulb Moon Sun Lifebuoy Bug Wand',
'Media controls':'Play Pause Stop Record Backward Forward Previous Next Volume VolumeHigh Mute Music Headphones Video Expand Compress',
'Dashboards and tools':'ChartBar ChartLine ChartPie Dashboard Layers Palette Brush Crop ZoomIn ZoomOut Maximize Minimize PinNote History Timer Trophy',
'People and access':'User Users UserPlus UserMinus UserCheck IdCard SignIn SignOut Key Lock Unlock Shield ShieldCheck Fingerprint Eye EyeSlash',
'Messages and activity':'Envelope EnvelopeOpen Inbox Send Reply ReplyAll ForwardMail Comment Comments MessageDots Phone PhoneSlash Bell BellSlash ThumbsUp ThumbsDown',
'Shopping and places':'Cart CartPlus Basket Bag Store Tag Tags CreditCard Wallet Coins Gift Box Truck Pin Map Globe',
'Editing and files':'Pencil Eraser Scissors Copy Paste Save Trash Archive File FilePlus Folder FolderPlus Paperclip Link Unlink Print',
'Type and layout':'Bold Italic Underline Strikethrough Heading AlignLeft AlignCenter AlignRight Justify List ListOrdered Indent Outdent Table Columns Sidebar',
'Building and sharing':'Code Braces Terminal Branch Merge Commit PullRequest Database Server Cloud CloudUpload CloudDownload Share QrCode Image Camera',
'OpenCode Desktop':'PanelRight PanelBottom NewSession Extensions FileTree Worktree',
}
ALIASES={
'PanelRight':'panel-right sidebar-right','PanelBottom':'panel-bottom bottom-dock','NewSession':'new-session new-chat',
'Extensions':'extensions puzzle-piece','FileTree':'file-tree folder-tree','Worktree':'worktree branch-workspace',
'Home':'house home house-chimney','Menu':'bars menu navicon hamburger','Search':'search magnifying-glass','Grid':'grid table-cells-large th-large',
'ExternalLink':'external-link up-right-from-square arrow-up-right-from-square external-link-alt','Refresh':'refresh rotate sync arrows-rotate sync-alt',
'More':'ellipsis more ellipsis-h','MoreVertical':'ellipsis-vertical more-vertical ellipsis-v','Plus':'plus add','Minus':'minus subtract',
'Close':'xmark close times remove x','Check':'check done','Gear':'gear cog settings','Sliders':'sliders sliders-h','Clock':'clock clock-o',
'Calendar':'calendar calendar-days calendar-alt','Undo':'undo rotate-left undo-alt arrow-rotate-left','Redo':'redo rotate-right redo-alt arrow-rotate-right',
'Square':'square checkbox','SquareCheck':'square-check check-square checked','SquareMinus':'square-minus minus-square indeterminate',
'Circle':'circle radio','CircleDot':'circle-dot dot-circle radio-checked','Sort':'sort unsorted','SortUp':'sort-up sort-asc','SortDown':'sort-down sort-desc',
'Drag':'up-down-left-right arrows-alt move drag arrows','Grip':'grip-vertical grip grip-dots-vertical',
'Info':'circle-info info-circle info','Question':'circle-question question-circle question help','Success':'circle-check check-circle success',
'Error':'circle-xmark times-circle xmark-circle error','Warning':'triangle-exclamation exclamation-triangle warning','Ban':'ban cancel',
'Alert':'circle-exclamation exclamation-circle alert','Spinner':'spinner loading circle-notch','Bolt':'bolt flash zap','Lightbulb':'lightbulb bulb',
'Lifebuoy':'life-ring lifebuoy support','Wand':'wand-magic-sparkles wand-magic magic wand','Record':'record-vinyl record','Previous':'backward-step step-backward previous skip-back','Next':'forward-step step-forward next skip-forward',
'Volume':'volume-low volume-down volume','VolumeHigh':'volume-high volume-up','Mute':'volume-xmark volume-mute mute volume-off',
'Video':'video video-camera','Expand':'expand fullscreen','Compress':'compress exit-fullscreen',
'ChartBar':'chart-bar bar-chart chart-column','ChartLine':'chart-line line-chart','ChartPie':'chart-pie pie-chart','Dashboard':'gauge dashboard tachometer-alt gauge-high',
'Layers':'layer-group layers','Brush':'paintbrush paint-brush brush','ZoomIn':'magnifying-glass-plus search-plus zoom-in','ZoomOut':'magnifying-glass-minus search-minus zoom-out',
'Maximize':'window-maximize maximize','Minimize':'window-minimize minimize','PinNote':'thumbtack thumb-tack pin-note','History':'clock-rotate-left history','Timer':'stopwatch timer',
'User':'user person profile','Users':'users group user-group','UserPlus':'user-plus user-add','IdCard':'id-card address-card','SignIn':'right-to-bracket sign-in sign-in-alt login log-in',
'SignOut':'right-from-bracket sign-out sign-out-alt logout log-out','Unlock':'unlock lock-open','Shield':'shield shield-alt shield-halved','EyeSlash':'eye-slash eye-off',
'Envelope':'envelope mail email','EnvelopeOpen':'envelope-open mail-open','Send':'paper-plane send','ForwardMail':'share-mail forward-mail mail-forward',
'Comment':'comment message','Comments':'comments messages','MessageDots':'comment-dots commenting message-dots','BellSlash':'bell-slash bell-off',
'Cart':'cart-shopping shopping-cart cart','Basket':'basket-shopping shopping-basket basket','Bag':'bag-shopping shopping-bag bag',
'Store':'store shop','Box':'box package','Truck':'truck shipping-fast','Pin':'location-dot map-marker-alt map-marker pin map-pin','Globe':'globe earth',
'Pencil':'pencil pen edit pencil-alt pen-to-square','Scissors':'scissors cut','Copy':'copy clone','Paste':'paste clipboard','Save':'floppy-disk save','Trash':'trash-can trash trash-alt delete',
'Archive':'box-archive archive','Link':'link chain','Unlink':'link-slash unlink chain-broken','Print':'print printer',
'Heading':'heading header','AlignCenter':'align-center align-centre','Justify':'align-justify justify','List':'list-ul list unordered-list','ListOrdered':'list-ol list-ordered ordered-list',
'Columns':'table-columns columns','Sidebar':'sidebar panel-left','Braces':'braces curly-brackets','Terminal':'terminal console','Branch':'code-branch branch git-branch',
'Merge':'code-merge merge git-merge','Commit':'code-commit commit git-commit','PullRequest':'code-pull-request pull-request git-pull-request',
'CloudUpload':'cloud-arrow-up cloud-upload cloud-upload-alt','CloudDownload':'cloud-arrow-down cloud-download cloud-download-alt','Share':'share-nodes share-alt share',
'QrCode':'qrcode qr-code','Image':'image picture photo','Camera':'camera camera-alt',
}
LABEL={'PanelRight':'Right panel','PanelBottom':'Bottom panel','Home':'Home','Menu':'Menu','More':'More actions','MoreVertical':'More vertical','Square':'Checkbox','SquareCheck':'Checked','SquareMinus':'Indeterminate','Circle':'Radio off','CircleDot':'Radio on','Grip':'Drag handle','Drag':'Move','PinNote':'Thumbtack','Pin':'Location pin','QrCode':'QR code','IdCard':'ID card','Lifebuoy':'Life ring','SignIn':'Sign in','SignOut':'Sign out','ExternalLink':'External link','MessageDots':'Typing','Volume':'Volume low','List':'Bullet list','ListOrdered':'Numbered list','BellSlash':'Alerts off','EyeSlash':'Hide','Gear':'Settings','Lightbulb':'Light bulb','ForwardMail':'Forward mail','PhoneSlash':'Phone off'}
def items():
    result=[]
    taken=set()
    for title,stems in GROUPS.items():
        assert 1 <= len(stems.split()) <= 16
        for stem in stems.split():
            pretty=re.sub('([a-z])([A-Z])',r'\1 \2',stem).capitalize()
            names=ALIASES.get(stem,pretty.lower().replace(' ','-')).split()
            assert not taken.intersection(names),stem
            taken.update(names)
            result.append(dict(name='Ui'+stem, label=LABEL.get(stem,pretty),group=title,slug=names[0],aliases=names[1:]))
    for sheet in MODEL_SHEETS:
        for badge in sheet['badges']:
            assert badge['slug'] not in taken, badge['slug']
            taken.add(badge['slug'])
            result.append(dict(name=badge['name'], label=badge['label'], group=sheet['group'],
                               slug=badge['slug'], aliases=[]))
    return result
if __name__=='__main__':
    out=items()
    print(len(out),sum(len(x['aliases']) for x in out))
    Path(__file__).with_name('items.json').write_text(json.dumps(out,indent=2)+'\n')
