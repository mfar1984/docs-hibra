"""Every document of docs.hibra.org in reading order, with its chapters. The chapters of the
administrator guide are the firewall's own menu, read from its code into menu.json."""
import json, os
SEC = json.load(open(os.path.join(os.path.dirname(__file__), 'menu.json'), encoding='utf-8'))
def S(*ids): return [x for i in ids for x in SEC[i]]
def ch(n, lead, *s): return dict(n=n, l=lead, s=list(s))
def doc(n, note, url, *c): return dict(n=n, t=note, u=url, c=list(c))
from activation import ACTIVATION
from archive import ARCHIVE
from dhcp import DHCP
from services import CERTIFICATES, EXPORT, MAILFILTER, MULTICAST, NTP, PORTAL, REVPROXY, UPNP, WAF, WAKE, WATCHED, WEBPROXY
from wireguard import WIREGUARD
from openvpn import OPENVPN
from ipsec import IPSEC
from remote import REMOTE
from joining import LINKS, MESH, TAILNET, VPNSTATUS
from vlans import VLANS
from watching import WATCHING
from assistant import ASSISTANT
from dns import DYNDNS, ENDPOINTS, RECORDS, RESOLVER
from firewall import ALIASES, GEOIP, KNOCKING, NAT, ONLINE, RULES, SCHEDULES, SECPROFILES, STATES, USERS, VIPS, ZONES
from security import APPLICATIONS, ATTACKS, INTRUSION, LEVEL, THREATINTEL, BLOCKED, MALWARE, WEBFILTER, ANTIVIRUS, FILES, INSPECTION, HONEYPOT, DDOS
from profiles import ACCESS, ADVERTS, CATEGORIES, PROFILES, QUERYLOG, SITES
DOCS = [
 ['Start here', [
  doc('Getting started', 'From the box to the first device online', 'getting-started',
   ch('Before you begin', 'What to have ready on the table.', 'What a unit needs', 'Ports and cables', 'What to ask your internet provider'),
   ch('Make the USB installer', 'Download HibraOS and put it on a USB stick.', 'Download the installer', 'Check the download (SHA-256)', 'Write it to a USB stick'),
   ch('Install HibraOS', 'Start the unit from the stick. The chosen disk is erased.', 'Start from the USB stick', 'Choose the disk', 'Remove the stick and restart'),
   ch('First start', 'The firewall sets its ports by itself. You answer five short questions.', 'Put the cables in', 'Open 192.168.100.254', 'Make your account, with the setup code on the screen', 'Internet, network and kind of place', 'Register it'),
   ch('Sign in for the first time', 'Open the web interface from a computer on your network.', 'Open the address', 'The certificate warning, and why it shows'),
   ch('Check that it works', 'Five minutes before you leave it running.', 'Devices get an address', 'The internet works', 'Make the first backup', 'Turn on two-step sign-in')),
  doc('Activation', 'Register, get the key, add a licence', 'activation', *ACTIVATION)]],
 ['Guides', [
  doc('Administrator guide', 'Every page of the web interface', 'admin',
   ch('Dashboard', 'What is happening now.', *S('DASH')), ch('Devices', 'Who and what is on your network.', *S('DEV')),
   ch('Profiles', 'What each person or device may open.', *S('PRO')), ch('DNS', 'Names, and what is blocked by name.', *S('DNS')),
   ch('Firewall', 'What may pass, and what may not.', *S('FW')), ch('Threat protection', 'Attacks, malware and unwanted applications.', *S('THR')),
   ch('DDoS protection', 'When too much arrives at once.', *S('DDOS')), ch('VPN', 'Into your network from anywhere.', *S('VPN')),
   ch('Services', 'What the firewall does for your network.', *S('SVC')), ch('Network', 'Ports, lines and routes.', *S('NET')),
   ch('High availability', 'Two firewalls that stand in for each other.', *S('HA')), ch('Status', 'Watching it run: monitoring, logs and reports.', *[x for i in ('MON', 'LOG', 'RPT') for x in S(i)]),
   ch('Diagnostics', 'Finding out what is wrong.', *S('DIAG')), ch('System', 'The firewall itself.', *S('SYS'))),
  doc('How-to guides', 'One job at a time, step by step', 'how-to',
   ch('Connect the internet', 'Get a line working.', 'PPPoE, with or without a VLAN tag', 'Two lines, with one standing by', '4G or 5G as a backup'),
   VLANS, DHCP, WEBPROXY, CERTIFICATES, REVPROXY, WAF, MAILFILTER, PORTAL, NTP, UPNP, WAKE, MULTICAST, WATCHED, EXPORT, WIREGUARD,
   OPENVPN, IPSEC, LINKS, MESH, REMOTE, TAILNET, VPNSTATUS,
   ch('Open something to the internet', 'Let others in to one place only.', 'Open a port to a server', 'Publish a website with its own certificate'),
   PROFILES, ADVERTS, SITES, CATEGORIES, ACCESS, QUERYLOG, RESOLVER, ENDPOINTS, DYNDNS, RECORDS, RULES, ALIASES, GEOIP, ONLINE, SECPROFILES, NAT, VIPS, USERS, SCHEDULES, KNOCKING, ZONES, STATES, LEVEL, ATTACKS, INTRUSION, APPLICATIONS, THREATINTEL, BLOCKED, MALWARE, WEBFILTER, ANTIVIRUS, FILES, INSPECTION, HONEYPOT, DDOS,
   ch('Control use', 'Who may open what, and how fast.', 'Block an application', 'Limit a device’s speed', 'A sign-in page for guests'),
   ch('Keep it running', 'For the day something breaks.', 'Backups by themselves', 'Set up a pair (HA)', 'Update the firewall'), WATCHING, ASSISTANT, ARCHIVE),
  doc('Troubleshooting and FAQ', 'What you see, and what to do', 'help',
   ch('Cannot get in', 'The web interface or the command line does not open.', 'The page does not open', 'Lost password', 'Too many failed sign-ins', 'The certificate warning'),
   ch('No internet, or slow', 'Find which part is at fault.', 'No internet for everyone', 'No internet for one device', 'It is slow'),
   ch('A site or app does not open', 'Hibra Trace names the step that stops it.', 'Ask Hibra Trace', 'Allow it again'),
   ch('VPN does not connect', 'From outside, or between sites.', 'WireGuard', 'OpenVPN', 'IPsec'),
   ch('Ask for help', 'What support needs from you.', 'Make a support file', 'Contact support'))]],
 ['Reference', [
  doc('CLI', 'Every command, with examples', 'cli'),
  doc('API', 'Read and change the firewall from your programs', 'api',
   ch('Start here', 'From a key to the first answer.', 'Make a key', 'The first request', 'Rights, limits and networks a key may come from'),
   ch('How it answers', 'The same for every part.', 'Answers and dates', 'Errors', 'Changes: draft, then apply'),
   ch('Every endpoint', 'By part of the firewall.'),
   ch('Changes between versions', 'What to look at before you update.', 'Added', 'Changed', 'Removed')),
  doc('Integrations', 'Connect what you already use', 'integrations',
   ch('Logs and monitoring', 'Send what the firewall sees to your own systems.', 'Syslog', 'SNMP', 'NetFlow and IPFIX'),
   ch('Messages', 'Be told when something happens.', 'Email', 'Telegram', 'Slack', 'Pushover', 'Webhook'),
   ch('Sign-in', 'Use the accounts you already have.', 'Active Directory and LDAP', 'RADIUS', 'Google and Microsoft')),
  doc('Plugins', 'Build and sign your own', 'plugins',
   ch('Build a plugin', 'From nothing to a file you can install.', 'What a plugin can do', 'plugin.json', 'Make the file', 'Sign it')),
  doc('Release notes', 'What changed in each version', 'releases',
   ch('HibraOS 1.0', 'The newest version.', 'New', 'Changed', 'Fixed', 'Security'))]],
 ['Product literature', [
  doc('Datasheets', 'Specifications of each model, PDF', 'datasheets', ch('Datasheets', 'One for each model.', 'Ports and hardware', 'Speed, with and without protection', 'Size, power and certificates')),
  doc('Brochures', 'HibraOS in a few pages, PDF', 'brochures', ch('Brochures', 'To hand to someone who decides.', 'HibraOS at a glance', 'For schools', 'For business')),
  doc('Whitepapers', 'How HibraOS works, in depth', 'whitepapers', ch('Whitepapers', 'For those who want to know how.', 'How a packet is judged', 'Why a change cannot lock you out', 'Filtering by DNS', 'Two firewalls as one'))]],
]
PATH = [['Getting started', 'Install it', 'Make the USB stick, install, and answer a few questions.'], ['Activation', 'Activate it', 'Register the firewall with your e-mail address or your phone.'],
        ['How-to guides', 'Set it up', 'Your line, VPN, filtering and backups, one job at a time.'], ['Administrator guide', 'Run it', 'Every page of the web interface, explained.']]
