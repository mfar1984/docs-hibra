"""How to join sites and let devices in with IPsec. Every fact is from the code:
internal/modules/ipsec, internal/api/ipsec_more.go and the page VPN > IPsec."""
from activation import ch

IPSEC = ch('Join sites and devices with IPsec', 'Works with nearly every firewall made in the last ten years, and with what phones and computers have built in.',
    ['p', 'When both firewalls are yours, VPN > Site links does it with one code. Use VPN > IPsec when the other side has another make of firewall or is a cloud.'],
    ['h', 'Make a tunnel to another site'],
    ['steps', [
        ['Open VPN > IPsec', 'The list of tunnels is empty on a new firewall. Press Set up step by step.'],
        ['Say what is at the other end', 'It decides which values are filled in for you.'],
        ['Give a name and the other side’s address', 'If their address changes, or they sit behind a router, let the other side dial.'],
        ['Press Make one for the shared key', 'The other side needs the same key. Tell it by phone, not in the same mail as the rest.'],
        ['Choose the networks', 'Ours on the left, theirs on the right. A second pair is one press more.'],
        ['Leave the rules on, look over, press Finish, then apply', 'IPsec is let in, and each site reaches the other.']]],
    ['p', 'Add, beside it, opens one form with every setting. Encryption, lifetimes and the rest work as they are; open them only when the other side asks for something else.'],
    ['term', '> add ipsec-tunnel johor remote gw.example.com local net:lan networks 10.21.0.0/24 reach both\n> show ipsec-key johor\n> apply'],
    ['h', 'Tell the other side what to enter'],
    ['p', 'Press the sheet at the end of the tunnel’s row. It has everything the other way round, as it has to stand over there: addresses, names, ciphers, groups, lifetimes and networks. The key is not in it.'],
    ['term', '> show ipsec-sheet johor'],
    ['h', 'More than one pair of networks'],
    ['p', 'Open the row of the tunnel to see its pairs. Each has its own switch, ciphers and lifetimes, and the other side has to list the same ones. When both sites use the same addresses, More beside a pair lets you show yours as another range of the same size.'],
    ['term', '> add ipsec-pair johor ours 192.168.2.0/24 theirs 10.22.0.0/24 seen-as 10.99.2.0/24\n> show ipsec-pairs'],
    ['h', 'It does not come up'],
    ['p', 'The tab Status shows how far each tunnel gets, in four steps. Where it stops it says why, with the button that helps.'],
    ['table', ['It stops at', 'Look at'], [
        ['The other side answers', 'The address, and whether something on the way blocks UDP ports 500 and 4500.'],
        ['Ciphers agreed', 'One line of ciphers has to be the same on both sides, and the IKE version too.'],
        ['Both signed in', 'The shared key, and what each side calls itself. Behind a router that is often the inner address.'],
        ['Networks open', 'What is ours here has to be theirs over there, exactly.']]],
    ['p', 'All four are green, but nothing opens? Type an address under Which way does an address go? to see which tunnel carries it, and look at the tunnel’s tab in Firewall > Rules.'],
    ['term', '> show ipsec-status\n> run ipsec-ping 10.21.0.20\n> show ipsec-log johor'],
    ['h', 'Let phones and computers in'],
    ['steps', [
        ['Open the tab Phones and computers', 'Press Set up step by step.'],
        ['Say what a device shows', 'A certificate needs nothing typed and works everywhere. With RADIUS people use the name and password your sign-in server knows. Name and password keeps them on the firewall, for the VPN alone.'],
        ['Give the address they dial', 'A name that follows your address survives a change of it.'],
        ['Finish, then add the people', 'With a device’s name when they have several.'],
        ['Press Get the file, choose the device, then Save the file or Make a link', 'The link works once.'],
        ['Apply', 'Files made before that work from then on.']]],
    ['p', 'A lost device is taken back with the bin at the end of its row. It is cut off at once, and the person’s other devices go on. Under Addresses by group a group gets a range of its own, so a rule can be for that group. That works with certificates and with RADIUS; with passwords kept on the firewall everybody gets an address from the same network.'],
    ['term', '> change ipsec-clients on yes dial vpn.example.com network 10.30.0.0/24\n> add vpn-user aina devices phone\n> run ipsec-link aina device phone for apple\n> run ipsec-take-back aina device phone'])
