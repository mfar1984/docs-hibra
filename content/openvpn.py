"""How to let people in with OpenVPN. Every fact is from the code: internal/modules/openvpn,
internal/ovpnpki, internal/api/openvpn_more.go and the page VPN > OpenVPN."""
from activation import ch

OPENVPN = ch('Connect people with OpenVPN', 'A laptop, a phone or a small office reaches your network from anywhere, with the free OpenVPN app.',
    ['p', 'Use OpenVPN where WireGuard cannot go: a hotel or office network that lets only TCP port 443 through, or a client that speaks OpenVPN alone.'],
    ['h', 'Make the server'],
    ['steps', [
        ['Open VPN > OpenVPN', 'The list of servers is empty on a new firewall. Press Set up step by step.'],
        ['Say who signs in', 'The firewall’s own accounts, a directory (LDAP or Active Directory), or RADIUS. A new directory can be tried before you go on.'],
        ['Go through the other steps', 'Certificates, the port, the tunnel’s network and what people reach are filled in for you. Only the name is yours to give.'],
        ['Leave the two rules on', 'One opens the port, the other lets people reach the networks you chose.'],
        ['Look over, press Finish, then apply', 'The server shows Waits for Apply until then, and Runs afterwards.']]],
    ['p', 'Add, beside it, opens one form with every setting. Nothing there has to be filled in but the name.'],
    ['term', '> add openvpn-server staff reach\n> review\n> apply'],
    ['h', 'Give each person a file'],
    ['steps', [
        ['Open the tab Client files', 'Choose the server when there is more than one.'],
        ['Press Add a person', 'With a device’s name when they have several: each device then has a file of its own.'],
        ['Press Computer', 'Save the file and bring it to the computer, where the OpenVPN app imports it.'],
        ['For a phone, press Phone', 'Scan the square code. The link behind it works once, for 15 minutes.']]],
    ['p', 'A file is as private as a password: whoever has it can connect. Under What the files hold you can lock the key inside with a password, which the firewall does not keep.'],
    ['term', '> add vpn-user aina devices laptop,phone\n> run openvpn-file aina device laptop password\n> run openvpn-file aina device phone link'],
    ['h', 'When a device is lost'],
    ['p', 'On the tab Client files, press the bin at the end of its row, then Take back. The certificate stops working at once, also in a copy of the file, and whoever uses it is disconnected. The person’s other devices go on.'],
    ['term', '> run openvpn-take-back aina device phone'],
    ['h', 'Join another site'],
    ['p', 'When both firewalls are yours, VPN > Site links does it with one code. For another make of firewall, use the tab Connections to other sites: choose the file they sent, or fill the form in by hand, and enter the networks on their side.'],
    ['h', 'What a server’s state says'],
    ['table', ['State', 'What it means'], [
        ['Runs', 'People can connect.'],
        ['Off', 'You turned it off. Its settings, certificates and files stay.'],
        ['Waits for Apply', 'It is saved, and starts when you apply.'],
        ['Runs, changes wait for Apply', 'It still runs the way it was before your change.'],
        ['Does not run', 'It was started and ended again. Press Log to see why.']]],
    ['h', 'It does not connect'],
    ['table', ['Look at', 'Why'], [
        ['The state of the server', 'It has to say Runs.'],
        ['The address in the file', 'It must lead to your WAN. A line without a public address of its own cannot be reached from outside.'],
        ['The port', 'Another router in front of the firewall has to pass it on.'],
        ['The certificate', 'Client files shows until when it lasts, and when it was taken back.'],
        ['The log', 'Status, then Log beside the server. In the command line: show log vpn.']]],
    ['p', 'Connected, but nothing opens? Look at the server’s tab in Firewall > Rules, and at the networks people are sent through the tunnel. When some sites hang, set the largest TCP segment to 1360.'],
    ['term', '> change openvpn-server staff mss 1360'])
