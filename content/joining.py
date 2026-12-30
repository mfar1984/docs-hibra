"""How to join sites with one code, two at a time or many in a mesh, to put the firewall in a tailnet, and to
read VPN > Status. Every fact is from the code: internal/api/sitelink.go, mesh.go, vpnseen.go, tailscale_seen.go,
internal/modules/tailscale, internal/linklog and the pages VPN > Status, Tailscale, Site links and Site mesh."""
from activation import ch

LINKS = ch('Join two sites with one code', 'Make a code at one site, type it at the other. The tunnel, the networks and the rules make themselves.',
    ['p', 'Use VPN > Site links when both firewalls are yours and registered under the same account. For another make of firewall, use VPN > IPsec.'],
    ['h', 'Make the code'],
    ['steps', [
        ['Open VPN > Site links', 'On a firewall with no joined site the page shows both ways: make a code, or join with one. Later they are the buttons Make a code and Join with a code.'],
        ['Name the other site and choose the VPN', 'OpenVPN when the other site sits behind another router or has a changing address. IPsec when both have public addresses.'],
        ['Choose the networks to share', 'Nothing chosen shares every LAN.'],
        ['Check where this firewall is reached', 'Empty is its own address. Write a dynamic DNS name when the address changes.'],
        ['Press Make the code', 'It works once, for one firewall, and only for the hours you chose.'],
        ['Apply', 'With OpenVPN, this side is in the pending changes: apply it before the other site joins.']]],
    ['term', '> run link make Branch kind ipsec\n> apply'],
    ['h', 'Join at the other site'],
    ['p', 'Open VPN > Site links there, type the code and apply. The first firewall finishes its own side by itself within about a minute.'],
    ['term', '> run link join HL-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX\n> apply'],
    ['h', 'Two things to have ready'],
    ['table', ['What', 'Why'], [
        ['Different networks at the two sites', 'When both use 192.168.1.0/24, neither knows which side an address is on. Change one of them first.'],
        ['One site that can be reached from the internet', 'If this one cannot, make the code at the other, or choose IPsec and tick that this firewall dials.']]],
    ['h', 'Look after a joined site'],
    ['p', 'Click a site to open it: the state of its tunnel, since when, from where, its traffic of 24 hours and the networks behind it. Connect, Disconnect and Restart work at once. The tab Connections says when the tunnel came and went, for 90 days.'],
    ['p', 'Forget removes the page’s memory of the link. The tunnel stays: remove it on its own page, VPN > OpenVPN or VPN > IPsec.'],
    ['h', 'What leaves the firewall'],
    ['p', 'The code opens a sealed package that waits at HibraOS until the other site takes it or its time runs out. HibraOS keeps no copy of the code and cannot open the package.'])

MESH = ch('Join many sites in a mesh', 'One code for every site. When a tunnel stops, traffic goes through another site.',
    ['p', 'In a mesh each firewall has a tunnel to every other. Use it from three sites on, or when two sites must reach each other even while the line between them is down.'],
    ['h', 'Make it, then join'],
    ['steps', [
        ['Open VPN > Site mesh at the first site', 'Say what this site is called, where it is reached, and which networks it shares.'],
        ['Name the mesh and press Make the mesh', 'You get one code. It is the same for every site, now and later: keep it as you keep a password.'],
        ['At every other site, type the code', 'It makes a tunnel to every site, the rules and the routes, and applies them at once.'],
        ['Wait a minute', 'The other sites make their side of the tunnel by themselves.']]],
    ['term', '> run mesh make Offices site HQ\n\n> run mesh join HM-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX site Branch'],
    ['h', 'When a tunnel stops'],
    ['p', 'The sites tell each other their networks with OSPF over the tunnels. When the tunnel between two of them stops, their traffic goes through a third, and goes straight again when the tunnel is back. The row says Through and the name of that site, and the tab Connections says when it did.'],
    ['term', '> show mesh\n> show vpn-history of mesh detour range 7d'],
    ['h', 'What to know'],
    ['table', ['Rule', 'Why'], [
        ['Every site needs networks of its own', 'The page names the one that two sites share.'],
        ['Not every site must be reachable', 'One without a public address calls those that have one, and reaches the rest through them.'],
        ['Up to 16 sites, IPv4', 'A firewall is in one mesh.'],
        ['The mesh keeps its own settings', 'Its tunnels in VPN > IPsec, the alias site_mesh and its part of Network > Dynamic routing are put back when they are changed by hand.']]],
    ['h', 'Take a site out'],
    ['p', 'For a firewall that is gone, open its row and press Take out. To leave with this firewall, press Leave the mesh: its tunnels, rules and routes go at once.'])

TAILNET = ch('Put the firewall in a tailnet', 'Tailscale devices reach your networks through the firewall, by its rules.',
    ['h', 'Join'],
    ['steps', [
        ['Open VPN > Tailscale', 'Choose the networks to share, and whether devices may use this internet line as their exit node.'],
        ['Tick the rule if you want it', 'Without a rule, every connection from the tailnet is refused.'],
        ['Press Turn on, then apply', 'The firewall installs Tailscale from the copy it came with. Nothing is downloaded.'],
        ['Press Sign in', 'Open the address in a browser, scan it with a phone, or paste an auth key.'],
        ['Approve what you share', 'Shared networks and the exit node wait until you approve them in the admin console of your tailnet.']]],
    ['term', '> turn on tailscale\n> apply\n> run tailscale sign-in\n> show tailscale-devices'],
    ['h', 'Three things must say yes'],
    ['p', 'A device reaches a shared network when the network is approved in the admin console, the access controls of the tailnet allow it, and a rule on the Tailscale tab of Firewall > Rules lets it in. Needs attention on the page names the one that is missing.'],
    ['h', 'Before the key expires'],
    ['p', 'The key of a device in a tailnet ends after some months, and then nobody reaches it. Turn off key expiry for the firewall in the admin console, or press Sign in again before the day. The page warns you.'],
    ['h', 'How it works'],
    ['table', ['Part', 'What the firewall does'], [
        ['Rules', 'Tailscale’s own firewall rules and DNS are off. The firewall writes every rule, and the tailnet is a zone of Firewall > Rules.'],
        ['Shared networks', 'Two routers may share the same one: one is first, the other takes over. One that waits shows as not in use.'],
        ['Exit node', 'The internet traffic of a device leaves by your WAN. Its DNS goes to the firewall. IPv6 is refused, so devices fall back to IPv4.'],
        ['Addresses', 'LANs that are not shared reach the tailnet as the firewall. With Shared networks see set to the firewall, devices of the tailnet reach a LAN as the firewall too.'],
        ['Several lines', 'Tailscale’s own packets follow the default route, so they move when a WAN fails.'],
        ['Turned off', 'The service stops. The package and the sign-in stay for the next time.'],
        ['A Tailscale set up by hand', 'It keeps running until you press Take over. Its sign-in stays, and Tailscale SSH goes off.']]],
    ['h', 'Tailnet addresses on your WAN'],
    ['p', 'Tailnets use 100.64.0.0/10, and so do many providers for their customers. Packets from that range are dropped on every other interface, except on a WAN that gets its address by DHCP or PPPoE. For web access over Tailscale, list single devices or the IPv6 range in System > General > Access, not all of 100.64.0.0/10.'],
    ['h', 'What goes to Tailscale'],
    ['p', 'The coordination server hands out the keys and the list of devices. Relay servers carry traffic, still encrypted, when no direct path forms. Logs of the client stay off unless you turn them on. Offline mode does not stop Tailscale. A Headscale server of your own takes the place of the coordination server.'])

VPNSTATUS = ch('See every VPN in one place', 'What is connected, who came and went, and why a site is down.',
    ['p', 'VPN > Status has every connection of WireGuard, OpenVPN, the built-in clients, IPsec, the site mesh and Tailscale in one table. What is wrong stands first. Click a kind to see it alone, and a row for its traffic of 24 hours and its details.'],
    ['h', 'What a state says'],
    ['table', ['State', 'What it means'], [
        ['Connected, Up', 'It works now.'],
        ['Down', 'A site that should answer does not.'],
        ['Disconnected', 'Somebody pressed Disconnect. Connect opens it again.'],
        ['Not connected, Never connected', 'A person or a device that is not here now. That is no fault.'],
        ['Through a site', 'The mesh takes a detour while a tunnel is down.']]],
    ['h', 'Was it down last night?'],
    ['p', 'The tab Who came and went keeps every VPN for 90 days: who connected, left, was refused and why, and for how long. Choose a period of your own above the chart, or export the list.'],
    ['term', '> show vpn\n> show vpn-problems\n> show vpn-history of branch range 7d\n> show vpn-history refused range 30d'],
    ['p', 'A break of a few seconds is not written down. A WireGuard device counts as gone 3 minutes after it was last heard, because WireGuard says no goodbye.'],
    ['h', 'Connect and disconnect'],
    ['p', 'The buttons in a row work at once and change no setting. To keep a person out, turn them off on their own page.'])
