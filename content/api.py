"""The API's pages. The paths, the rights and the example answers come from the firewall's code
into api.json (build.py --export); the words around them are here."""
import json, os, re
ROUTES = [r for r in json.load(open(os.path.join(os.path.dirname(__file__), 'api.json'), encoding='utf-8')) if r['path'].startswith('/api/v1/') and not r['path'].startswith('/api/v1/console/')]  # the console's own are not for programs

# The parts, in reading order: the second word of a path, its name and what is there.
PARTS = [
 ('config', 'Pending changes', 'See the draft, apply it, keep it or throw it away.'),
 ('system', 'System', 'Name, time, updates, licence, backups, power, notifications and other firewalls.'),
 ('network', 'Network', 'Interfaces, VLANs, lines, routes, gateways and traffic shaping.'),
 ('firewall', 'Firewall', 'Rules, address translation, aliases, zones, schedules and virtual addresses.'),
 ('threats', 'Security', 'Intrusion prevention, web filter, antivirus, attacks and floods, and every security event.'),
 ('vpn', 'VPN', 'WireGuard, OpenVPN, IPsec and Tailscale.'),
 ('services', 'Services', 'DHCP, the reverse proxy, the web proxy, certificates, the guest portal and more.'),
 ('dns', 'DNS', 'The resolver, records, blocklists and dynamic names.'),
 ('devices', 'Devices', 'What is on the network, and its groups.'),
 ('profiles', 'Profiles', 'What each person or device may open.'),
 ('ha', 'High availability', 'The pair, its state and what it keeps the same.'),
 ('access', 'Accounts and roles', 'Who may sign in, with which rights, and every access token.'),
 ('diagnostics', 'Diagnostics', 'Tests, captures, logs and tables.'),
 ('modules', 'Plugins', 'Cloud applications, Vulnerabilities, Attack simulation, Cloud posture and Microsoft Sentinel, once installed.'),
 ('overview', 'Overview', 'The figures of the dashboard.'),
 ('reports', 'Reports', 'Reports and what is sent by itself.'),
 ('weblog', 'Web log', 'Sites visited.'),
 ('boards', 'Monitor boards', 'The boards for a screen on the wall.'),
 ('screen', 'Wall screens', 'What a TV asks for itself: to be let in with a code, and the boards it shows.'),
 ('audit', 'Audit log', 'Who changed what, and when.'),
 ('assistant', 'AI assistant', 'Ask it, and what it proposes.'),
 ('fleet', 'Other firewalls', 'What one firewall asks another: its state, and the shared policy.'),
 ('trace', 'Hibra Trace', 'Follow one device or site through every step of the firewall.'),
 ('portal-api', 'Guest portal', 'Guest accounts and sessions for your own programs, with a key of the portal.'),
 ('auth', 'Signing in', 'What the web interface uses. Of these an access token may read only the status.'),
]
OWN = {'id', 'name', 'mac', 'username'}

def part(r): return r['path'].split('/')[3]
def group(r):
    """The page a path belongs to: its next word, or two where one word holds many pages."""
    w = [x for x in r['path'].split('/')[4:] if x]
    if not w or '{' in w[0]: return ''
    return '/'.join(w[:2]) if w[0] in ('general', 'ddos') and len(w) > 1 and '{' not in w[1] else w[0]

WORDS = {'ddos': 'DDoS', 'dns': 'DNS', 'dhcp': 'DHCP', 'nat': 'NAT', 'vpn': 'VPN', 'pppoe': 'PPPoE', 'vlans': 'VLANs', 'ipsec': 'IPsec', 'openvpn': 'OpenVPN', 'wireguard': 'WireGuard', 'ssh': 'SSH', 'ntp': 'NTP', 'snmp': 'SNMP', 'igmp': 'IGMP', 'mdns': 'mDNS', 'upnp': 'UPnP',
         'geoip': 'GeoIP', 'ddns': 'Dynamic DNS', 'wol': 'Wake on LAN', 'ai': 'AI', 'api': 'API', 'ipv6': 'IPv6', 'wan': 'WAN', 'multiwan': 'Multi-WAN', 'multi-wan': 'Multi-WAN', 'netflow': 'NetFlow', 'ips': 'intrusion engine', 'cli': 'command line', 'waf': 'WAF', 'nat64': 'NAT64', 'lldp': 'LLDP', 'csr': 'certificate request', 'crl': 'revocation list', 'acme': "Let's Encrypt", 'tls': 'TLS', 'ha': 'HA', 'usb': 'USB', 'ech': 'ECH', 'mac': 'hardware address', 'bgp': 'BGP', 'ospf': 'OSPF', 'sdwan': 'SD-WAN', 'webflood': 'web floods', 'webguard': 'web guard', 'webfilter': 'web filter', 'revproxy': 'reverse proxy', 'reverse-proxy': 'reverse proxy', 'proxy': 'web proxy', 'arp': 'ARP', 'ndp': 'NDP', 'sip': 'SIP', 'syn': 'half-open connections', 'stats': 'figures', 'apps': 'applications', 'intel': 'threat feeds', 'rulesets': 'rule sets', 'unban': 'let in again', 'signin': 'sign-in'}
def words(s): return ' '.join(WORDS.get(x, x.replace('-', ' ')) for x in s.split('/') if x)
def title(s): t = words(s.removeprefix('general/')); return t[:1].upper() + t[1:]

DO = {'apply': 'Put the draft into effect', 'confirm': 'Keep the change that is on trial', 'discard': 'Throw the draft away', 'check': 'Check it now', 'run': 'Run it now', 'test': 'Try it', 'stop': 'Stop it', 'start': 'Start it', 'refresh': 'Fetch it again now',
      'clear': 'Clear it', 'preview': 'See what it would change, without changing it', 'lookup': 'Look one up', 'order': 'Change the order', 'move': 'Move it', 'toggle': 'Turn it on or off', 'unban': 'Let an address in again', 'ban': 'Block an address', 'send': 'Send it now', 'restart': 'Restart it', 'download': 'Download it as a file', 'import': 'Bring one in', 'export': 'Take it out as a file', 'update': 'Update it'}
SEE = {'status': 'Its state now', 'history': 'What happened earlier', 'events': 'Its events', 'log': 'Its log', 'sessions': 'Who is connected now', 'leases': 'The addresses given out', 'clients': 'Who uses it now', 'stats': 'Its figures', 'graph': 'Its figures over time', 'pending': 'What waits in the draft, and what applying it would do', 'options': 'What can be chosen'}
def says(r, at):
    """What a path does, from its method, what else is at the same path, and its last word."""
    w = [x for x in r['path'].split('/')[4:] if x]; m = r['method']; last = w[-1] if w else ''
    if '{' in last:
        return {'GET': 'Read one', 'PUT': 'Change one', 'DELETE': 'Remove one', 'POST': 'Act on one'}[m]
    if m == 'PUT': return 'Change the settings' if 'GET' in at else 'Save'
    if m == 'DELETE': return 'Remove it'
    if m == 'GET':
        if last in SEE: return SEE[last]
        if last in DO: return DO[last]
        if 'PUT' in at: return 'Read the settings'
        if 'POST' in at: return 'Read the list'
        return 'Read ' + words(last) if last else 'Read it'
    if 'GET' in at and last not in DO: return 'Add one'
    of = next((x for x in reversed(w[:-1]) if '{' in x), '')
    return DO.get(last, title(last)) + (', for one' if of else '')

def pg(*blocks): return list(blocks)
TEXT = {
 'Start here': pg(
  ['p', 'Everything the web interface does goes through this API, so a program can do it too. It speaks JSON over HTTPS, at /api/v1 on the same address as the web interface.'],
  ['h', 'Make a token'],
  ['steps', [
   ['Open System > API', 'Sign in with the account the program should act as. An account made for it alone, with a role that allows only what it needs, is best.'],
   ['Choose New token', 'Give it a name, such as the program’s. Read only is enough for reading; As my account may also change things.'],
   ['Set its last day and its networks', 'Both may be left out. A token with networks works only from those addresses.'],
   ['Copy the token', 'It starts with fwt_ and is shown once. The firewall keeps only its hash.']]],
  ['h', 'The first request'],
  ['p', 'Send the token in the Authorization header:'],
  ['term', '$ curl -H "Authorization: Bearer $TOKEN" https://192.168.1.1/api/v1/auth/status'],
  ['p', 'The answer says which account the token acts as and what it may do. When the firewall still has its own certificate, curl refuses it: give curl the certificate with --cacert, or a certificate from Let’s Encrypt to the firewall. Use -k only on a network you trust.'],
  ['h', 'Rights and limits'],
  ['table', ['What', 'How it works'], [
   ['Rights', 'A token may do what its account’s role allows at that moment, never more. Read only tokens may send GET requests and nothing else.'],
   ['From where', 'Only from addresses that may open the web interface (System > General > Access), and from the token’s own networks when it has some.'],
   ['Wrong tokens', 'They count as failed sign-ins, and the address has to wait after too many.'],
   ['How many', '20 tokens for one account.'],
   ['Not with a token', 'Signing in, and what an account does to itself: its password, two-step sign-in, sessions and tokens.']]],
  ['note', 'System > API > Reference in your own firewall lists its endpoints in the version it runs, and the API / CLI button at the top of many pages shows the request behind what you see.']),
 'How it answers': pg(
  ['p', 'Every answer is JSON, except files you download. Times are written as 2026-01-31T08:30:00Z. A request with a body must say Content-Type: application/json. A field the firewall does not know is refused, so a typing mistake never passes unseen.'],
  ['h', 'Settings: running and draft'],
  ['p', 'Reading settings gives them twice: running is what works now, draft is what will work after the next apply. To change them, read them, change what you want in draft, and send that back with PUT.'],
  ['term', '''$ curl -H "Authorization: Bearer $TOKEN" https://192.168.1.1/api/v1/system/general
{
 "draft":   { "hostname": "firewall", "domain": "home.arpa", "timezone": "Etc/UTC", "ntpServers": ["pool.ntp.org"] },
 "running": { "hostname": "firewall", "domain": "home.arpa", "timezone": "Etc/UTC", "ntpServers": ["pool.ntp.org"] }
}'''],
  ['h', 'A change, from start to end'],
  ['steps', [
   ['Save it in the draft', 'Nothing changes on the network yet.', '''$ curl -X PUT -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \\
    -d '{"hostname":"fw01","domain":"home.arpa","timezone":"Etc/UTC","ntpServers":["pool.ntp.org"]}' \\
    https://192.168.1.1/api/v1/system/general'''],
   ['Look at what waits', 'The list of changes, what applying them will do, and whether they will be on trial.', '$ curl -H "Authorization: Bearer $TOKEN" https://192.168.1.1/api/v1/config/pending'],
   ['Apply it', 'The note is optional, unless System > General > Changes asks for one.', '''$ curl -X POST -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \\
    -d '{"note":"New name"}' https://192.168.1.1/api/v1/config/apply'''],
   ['Keep it, when it is on trial', 'A change that could cut you off works on trial: the answer has confirm, and the firewall goes back by itself unless you keep it in time. Send the version of the answer.', '''$ curl -X POST -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \\
    -d '{"version":12}' https://192.168.1.1/api/v1/config/confirm''']]],
  ['note', 'There is one draft for everyone. Applying it applies what others left in it too, so look at what waits first. To throw it away, POST to /api/v1/config/discard.'],
  ['p', 'Some requests work at once, without a draft: tests, blocking an address, accounts and tokens, updates and power.'],
  ['h', 'Errors'],
  ['p', 'An error has a code for your program and a message for a person. The code does not change; the message may.'],
  ['term', '''{
 "error": {
  "code": "invalid",
  "message": "Some settings are not valid.",
  "fields": [ { "field": "hostname", "message": "Enter a hostname." } ]
 }
}'''],
  ['table', ['Status', 'Codes', 'What it means'], [
   ['400', 'bad_json, bad_address, bad_limit', 'The request is not written as it should be.'],
   ['401', 'token_invalid, token_expired', 'The token is wrong, revoked, or past its last day.'],
   ['403', 'token_read_only, token_wrong_network, token_not_allowed, not_permitted', 'The token or its account may not do this.'],
   ['403', 'two_step_required, password_change_required', 'The account has something to finish in the web interface first.'],
   ['404', 'not_found', 'There is no such endpoint, or no such thing on this firewall.'],
   ['405', 'method_not_allowed', 'The endpoint is there, but not for this method. The Allow header has those it takes.'],
   ['409', 'nothing_pending, awaiting_confirm, not_awaiting, busy', 'Not now: look at the message for what comes first.'],
   ['413', 'too_large', 'The request body is too large.'],
   ['415', 'json_required', 'The Content-Type header is missing.'],
   ['422', 'invalid', 'A setting is not valid. fields says which, and why.'],
   ['429', 'signin_blocked, busy', 'Too many failed sign-ins, or too many tests at once. Retry-After says how many seconds to wait, when it is known.'],
   ['500', 'internal', 'A fault in the firewall. Its log has the details.'],
   ['502, 503', 'tool_failed, fetch_failed, unavailable', 'Something the firewall needs for this does not answer.']]]),
 'Changes between versions': pg(
  ['p', 'The API has the version in its address: /api/v1. New versions of HibraOS add paths and fields, so write your program so that it ignores fields it does not know.'],
  ['h', 'Look before you update'],
  ['steps', [
   ['Read the release notes', 'System > Updates shows them for the version that waits.'],
   ['Compare the endpoints', 'GET /api/v1/system/api/routes lists every endpoint of the version that runs. Keep the list, and compare it after the update.', '$ curl -H "Authorization: Bearer $TOKEN" https://192.168.1.1/api/v1/system/api/routes'],
   ['Send back only what you read', 'A PUT replaces the whole section. Read it just before you change it, so new fields keep their values.']]],
  ['note', 'These pages describe the newest version.']),
}
