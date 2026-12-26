# The pages before the commands. Every fact is from the code: modules/ssh, config/access.go, cli/firstsetup.go, shell.go, commands.go, care.go.
def pg(n, g, lead, bar, *blocks, keys=''): return dict(n=n, g=g, lead=lead, bar=bar, b=blocks, k=keys)
GUIDE = [
 pg('What the command line is', 'Introduction', 'HibraOS has its own command line. It works on the same settings, accounts and roles as the web interface, so a change made in one shows in the other.', '> help',
  ['table', ['Where', 'When to use it'], [
    ['SSH', 'From your own computer, over the network. It is off on a new firewall: turn it on first.'],
    ['The console', 'A screen and keyboard, or a serial cable, at the firewall itself. It always works, also without a network.'],
    ['Web interface', 'System > Command line opens it in a page, already signed in as you. SSH may stay off.']]],
  ['h', 'What you see after signing in'],
  ['term', '''  HibraOS 1.0.0 on fw01.office.lan, up 3 days 04:12
  Internet: WAN1 up, WAN2 up
  Signed in as anna (Operator)
  Changes waiting to be applied: none
  Type help or ? at any time.

fw01 [view] >'''],
  ['p', 'fw01 is the firewall’s name. The word in brackets is your level. You always start at view, where nothing can be changed.'],
  ['note', 'It is not a Linux shell. Only HibraOS commands work here.'], keys='introduction intro start begin'),
 pg('How to read these pages', 'Introduction', 'Each command is shown the same way: what it does, the level it needs, what you can add, and examples.', '> add rule <interface> pass | block',
  ['table', ['You see', 'It means'], [
    ['<name>', 'A value you type in its place, without the brackets.'],
    ['a | b', 'Choose one.'],
    ['[ ... ]', 'You may leave it out.'],
    ['"<text>"', 'Put text with spaces between double quotes.'],
    ['# text', 'A remark beside an example. Do not type it.'],
    ['View, Admin, Edit', 'The level the command needs.']]], keys='notation symbols brackets'),
 pg('First start at the console', 'Sign in', 'A new firewall has no account yet. The console asks a few questions and makes the first one.', '> help',
  ['steps', [
    ['Connect a screen and keyboard', 'A serial cable works as well when the system was installed over one: 115200 baud unless it was set otherwise.'],
    ['Press Enter to begin', 'To answer in a browser instead, type web. It shows the address to open and the setup code. Type usb-restore to bring back a backup from a USB stick.'],
    ['Choose the ports', 'Pick the port for the internet (WAN) and the one for your network (LAN), by number or name. Not sure which is which? Plug in or pull a cable and press Enter: the list is read again.'],
    ['Say how the internet port gets its address', 'dhcp, static or pppoe. For pppoe, have the user name, the password and the VLAN tag from your provider ready.'],
    ['Give the firewall its address on your network', 'And say whether it hands out addresses there (DHCP).'],
    ['Make the administrator', 'An account name and a password of at least 12 characters.']]],
  ['h', 'Choosing the ports'],
  ['term', '''  No.  Port    Hardware address   Driver  Cable
  1    enp1s0  00:00:5e:00:53:01  igb     connected, 1000 Mbit/s
  2    enp2s0  00:00:5e:00:53:02  igb     no cable

Which port goes to the internet (WAN): 1
Which port goes to your network (LAN): 2'''],
  ['p', 'When it is done, the console shows the address to open from a computer on your network.'], keys='setup code wan lan install console first'),
 pg('Turn on SSH', 'Sign in', 'SSH is off on a new firewall. An administrator turns it on in the web interface.', '$ ssh admin@192.168.1.1',
  ['steps', [
    ['Open System > General', 'Sign in to the web interface as an administrator first.'],
    ['Choose Access, then Admin access', ''],
    ['In the SSH card, set SSH access to On', 'It uses port 22.'],
    ['Save, then apply the change', 'SSH runs from that moment, and after every restart.']]],
  ['h', 'Who can reach it'],
  ['table', ['From', 'SSH is'], [
    ['Your own networks', 'Open to private addresses, such as 192.168.x, on every interface that is not a WAN. This is the setting Keep a way in.'],
    ['The internet', 'Closed. Add your address under Also allow from to open it for that address alone.']]],
  ['note', 'To manage the firewall from outside, a VPN is safer than opening SSH to the internet.'],
  ['h', 'Check it'],
  ['p', 'In System > Command line, or at the console:'],
  ['term', '> show access\n> show settings ssh'], keys='enable ssh port 22 access activate hidupkan'),
 pg('Sign in over SSH', 'Sign in', 'Use the name and password of your firewall account: the same ones as in the web interface.', '$ ssh <account>@<firewall address>',
  ['steps', [
    ['Open a terminal on your computer', 'PowerShell or Terminal on Windows, Terminal on macOS and Linux. PuTTY works too.'],
    ['Connect', 'Type your account’s name, @, and the firewall’s address.'],
    ['Compare the fingerprint, the first time only', 'Your computer asks whether to trust the firewall. The console’s sign-in screen shows the fingerprints under SSH host keys.'],
    ['Type your password', 'Nothing shows while you type. If your account uses an authenticator app, it is asked for once more, together with the code.']]],
  ['term', '''$ ssh anna@192.168.1.1
anna@192.168.1.1's password:

fw01 [view] >'''],
  ['p', 'When the port was changed, add it: ssh -p 2222 anna@192.168.1.1'],
  ['h', 'When it does not work'],
  ['table', ['You see', 'What to look at'], [
    ['Connection refused, or it times out', 'SSH is off, the port is another one, or your address is not allowed. See Turn on SSH.'],
    ['Permission denied', 'The name or password is wrong, or accounts sign in with a key only.'],
    ['root is refused', 'That is normal. Sign in with a firewall account.']]], keys='login log in ssh putty password connect masuk'),
 pg('Sign in with a key', 'Sign in', 'A key is safer than a password. Each account can have several.', '> add ssh-key <account> <type> <key>',
  ['steps', [
    ['Make a key on your computer', 'Skip this when you have one.', '$ ssh-keygen -t ed25519'],
    ['Copy the line in the .pub file', 'This is the public half. The other file stays on your computer.'],
    ['Add it to your account', 'Paste the whole line after the account’s name.', '> unlock\n> edit\n> add ssh-key anna ssh-ed25519 AAAAC3Nza... anna@laptop'],
    ['Let the key sign in', 'Without this, the password is still asked for.', '> change ssh accountAuth key-or-password\n> review\n> apply'],
    ['Try it in a second window', 'Keep the first one open until it works. If the change is on trial, type keep.', '> show ssh-keys']]],
  ['h', 'The choices for accountAuth'],
  ['table', ['Value', 'How accounts sign in'], [
    ['password', 'With the password. This is how a new firewall is set.'],
    ['key', 'A key first, then the password.'],
    ['key-only', 'The key alone. An account without a key cannot sign in over SSH.'],
    ['key-or-password', 'Either one.']]], keys='public key ed25519 ssh-keygen'),
 pg('Lost password', 'Sign in', 'You need to be at the firewall, with a screen and keyboard or a serial cable.', '> password-reset',
  ['steps', [
    ['Type password-reset as the account', 'At the console’s sign-in.'],
    ['Say which account, and type a password for one sign-in', 'It also offers to turn off that account’s two-step sign-in, for a lost phone.'],
    ['Sign in with it', 'You choose a password of your own at once.']]],
  ['note', 'factory-reset as the account sets the whole firewall back to new. Settings, accounts and backups are gone, and cannot be brought back.'], keys='forgot reset password recovery lupa'),
 pg('The three levels', 'Everyday use', 'The prompt shows where you are. Nothing can be changed by accident after signing in.', '> unlock',
  ['table', ['Level', 'How to get there', 'What you can do'], [
    ['[view]', 'Sign in', 'Look at everything your role allows, and run tests.'],
    ['[admin]', 'unlock', 'Also actions, such as run renew or run restart.'],
    ['[edit]', 'edit, from admin', 'Also change settings, in a draft.']]],
  ['term', '''fw01 [view] > unlock
Unlock password:
fw01 [admin] > edit
fw01 [edit] >'''],
  ['p', 'The unlock password is not your account’s password. It is one password for everyone who may change settings. The first administrator who types unlock chooses it.'],
  ['table', ['What happens', 'When'], [
    ['Unlocking is blocked for 5 minutes', 'After three wrong unlock passwords.'],
    ['Back to view', 'After 10 minutes without typing.'],
    ['Signed out', 'After 30 minutes without typing, at view.']]],
  ['p', 'done leaves edit, lock goes back to view, and exit signs out.'], keys='unlock password edit admin view prompt'),
 pg('Make a change', 'Everyday use', 'Changes go into a draft. The firewall goes on as it is until you apply.', '> apply',
  ['steps', [
    ['Unlock and open the draft', '', '> unlock\n> edit'],
    ['Type the change', 'Start with add, change, remove, move or turn.', '> add rule lan block to 10.9.9.9'],
    ['Look at it', '+ is new, - is gone, ~ is changed.', '> review'],
    ['Apply', 'Add a note to find it again in the history.', '> apply note "Block the old server"'],
    ['Keep it, if it is on trial', 'A change that could cut you off goes back by itself after a minute, unless you type keep.', '> keep']]],
  ['p', 'discard drops everything in the draft. The web interface uses the same draft, so it also drops what someone else put there.'], keys='draft review apply keep discard trial'),
 pg('Help and shortcuts', 'Everyday use', 'You do not need to remember the commands. The firewall explains each one.', '> help add rule',
  ['table', ['Type', 'What you get'], [
    ['?', 'What can come next, while you type.'],
    ['Tab', 'Completes the word, or lists what fits.'],
    ['Up and down', 'Your earlier lines.'],
    ['help', 'How the command line works.'],
    ['help add rule', 'One command, with examples.'],
    ['help dhcp', 'Every command that has to do with a word.'],
    ['Ctrl-C', 'Stops a running command, such as ping.'],
    ['Ctrl-L', 'Clears the screen.']]],
  ['p', 'A word may be shortened while it is clear: sh inter is show interfaces.'], keys='tab completion keyboard question mark'),
 pg('Filter what you see', 'Everyday use', 'Every show command takes these words at its end.', '> show devices find "printer"',
  ['table', ['Ending', 'What it does'], [
    ['find "wan"', 'Only the lines that hold the text.'],
    ['count', 'How many there are.'],
    ['as json', 'The answer as JSON, to copy into another program.']]],
  ['term', '> show leases count\n> show rules find "wan"\n> show interfaces as json'],
  ['p', 'Long answers stop after 20 lines. Space shows the next 20, Enter one more, a shows all, and q stops.'],
  ['note', 'For a program that reads or changes the firewall by itself, use the API.'], keys='json script find count pager output'),
]
def check(paths):
    """Stops the build when a page shows a command the firewall does not have."""
    import re
    tree = set(paths) | {'help','exit','done'}
    for p in GUIDE:
        texts = [p['bar']]
        for b in p['b']:
            if b[0] == 'term': texts.append(b[1])
            if b[0] == 'steps': texts += [s[2] for s in b[1] if len(s) > 2]
        for l in '\n'.join(texts).split('\n'):
            m = re.match(r'(?:fw01 \[\w+\] )?> (\S.*)', l)
            if not m: continue
            w = m.group(1).split()
            if w[0] in ('admin', 'password-reset'): continue   # typed as the account at the console
            assert any(' '.join(w[:i]) in tree for i in range(1, len(w) + 1)), l
