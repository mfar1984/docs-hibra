"""The Firewall pages: rules. Every fact is from the code: internal/config/rules.go, zones.go and
internal/modules/firewall."""
from activation import ch

RULES = ch('Write firewall rules', 'Decide what may pass, on one page with a tab for each network.',
    ['h', 'How a rule works'],
    ['p', 'A rule stands on the tab of the network its traffic comes in from. A rule on LAN decides what the devices of LAN may reach. The first rule that matches decides, from the top down, and nothing below it is looked at. What no rule passes is blocked.'],
    ['p', 'Replies need no rule: when a connection was allowed to open, its answers come back by themselves. A rule on WAN is only for connections that begin outside.'],
    ['h', 'The tabs'],
    ['table', ['Tab', 'What it holds'], [
        ['Floating', 'Rules for several networks at once, or for all of them. They are looked at before every other tab.'],
        ['Interfaces', 'One tab for each interface, in the order and with the names of Network > Interfaces. A VLAN, a bridge or a link aggregation has a tab once it is assigned there.'],
        ['VPN and tunnels', 'Each VPN and tunnel that is on, and those that are off but still hold rules.'],
        ['Zones', 'Rules for a group of interfaces, made in Firewall > Zones.'],
        ['More', 'The tabs that do not fit in the row, with a search.'],
        ['System rules', 'What the firewall always does before your rules, and the page each is set on.'],
        ['Rule tester', 'Which rule would decide a packet you describe. Nothing is sent.']]],
    ['p', 'The order is Floating, then the zone of the interface, then the interface itself.'],
    ['h', 'Add a rule'],
    ['steps', [
        ['Open Firewall > Rules and choose the tab of the network the traffic comes from', 'For what the devices of LAN may open, that is LAN.'],
        ['Press Add', 'On General, choose Pass, Block or Reject. Block drops the packet without an answer. Reject tells the sender at once, so that an application in your network does not wait.'],
        ['On Source and destination, say who and where to', 'An address, a network, an alias, a person or a group of devices.'],
        ['On Service and application, choose the protocol and port, or the applications', 'Leave both at Any for all traffic.'],
        ['Press OK, then Save, then Apply changes', 'The new rules are tried first: when you do not confirm in time, the earlier ones come back.']]],
    ['p', 'Schedule and limits holds a schedule, a date on which the rule ends, and limits of speed and connections. Routing and advanced holds the gateway and the marks.'],
    ['h', 'Work with many rules'],
    ['p', 'Tick rules to enable, disable, delete or copy them to another tab together. Drag a rule by its handle, or use Up and Down. A coloured heading groups the rules below it and has no effect on the traffic. A double click opens a rule. A yellow dot marks a rule that is not saved or not applied yet.'],
    ['h', 'Is the rule used?'],
    ['p', 'Packets counts what the rule decided since the counters began, Last match says when it last did, and Connections shows how many it let in that are open now. A click on that number opens them. The filter Never matched lists the rules nothing has used, which may be old or stand below a rule that takes their traffic.'],
    ['h', 'New networks'],
    ['p', 'A new interface of the kind LAN starts with the rule Default allow LAN to any, so its devices reach the internet and also your other networks. To keep a guest network apart, put a block rule to the other networks above it. An interface of the kind WAN starts with no rule, so nothing from outside comes in. Removing an interface removes its rules with it.'],
    ['h', 'Questions'],
    ['table', ['Question', 'Answer'], [
        ['The rule has no effect', 'Ask the Rule tester. Most often a rule above it decides first, a floating rule included, or the rule stands on the tab where the traffic leaves instead of where it comes in.'],
        ['My block rule does not stop a page that is open', 'A rule decides when a connection opens. Close the open ones in Firewall > Connection states.'],
        ['There is no tab for my VPN', 'Turn the VPN on. An unused VPN that is off has no tab.'],
        ['Who made the rule?', 'Open it: General shows who made and last changed it, and when.']]])

ALIASES = ch('Use aliases', 'One name for several addresses or ports, used in many rules.',
    ['h', 'What an alias is'],
    ['p', 'An alias is a name for a group, such as Servers for five addresses. A rule names the alias, and when the group changes you change it in one place. Every rule that uses it follows at the next apply.'],
    ['h', 'The kinds'],
    ['table', ['Kind', 'What it holds'], [
        ['Hosts', 'Addresses, ranges such as 192.168.1.10-192.168.1.20, and names.'],
        ['Networks', 'Networks such as 10.0.0.0/8, everything Hosts takes, lists from the web and the ready-made lists.'],
        ['Ports', 'Ports and ranges such as 8000-8100, and lists of ports from the web.'],
        ['Timed', 'Addresses that each stay for a time and then leave by themselves. A rule with Remember the address or a port knock puts them in, and so can you.']]],
    ['h', 'Make an alias'],
    ['steps', [
        ['Open Firewall > Aliases and press Add', 'Give it a name and choose the kind.'],
        ['Press Add above the entries and type one', 'Type shows what it was read as. Give it a note if you like. Enter begins the next one. Several lines pasted together become a row each.'],
        ['Or press Edit as text', 'One entry on each line. After a space and # comes a note.'],
        ['Press OK, then Save, then Apply changes', 'Now choose the alias in Firewall > Rules or Firewall > NAT.']]],
    ['p', 'Import on the page makes a new alias from a file with one entry on each line. Import inside the window adds the lines to the alias that is open.'],
    ['h', 'Entries that change by themselves'],
    ['table', ['Entry', 'What it stands for'], [
        ['mail.example.net', 'The addresses the name has now. It is looked up every minute, and an address stays for 15 minutes after the name last answered with it.'],
        ['*.example.net', 'The addresses of that name and every name under it, as devices ask for them. Only plain DNS that passes the firewall is seen. Sites that share an address come along, so the sites of a rule are more exact for allowing or blocking a web site.'],
        ['https://example.net/list.txt', 'The list behind the address, fetched every day or as often as you choose. When it cannot be fetched, the last one stays in force.'],
        ['Ready-made lists', 'The private networks, the networks reserved on the internet, and the networks of your VPNs.'],
        ['Another alias', 'Everything in it. Aliases cannot list each other in a circle.']]],
    ['p', 'These need no apply when they change. Update now looks them all up again at once.'],
    ['h', 'Read the table'],
    ['p', 'Holds now is the number of addresses, networks or ports the alias stands for at this moment. An amber number means that a name or a list had no answer. A press on a row opens its entries and what uses it, and each use is a link to its page.'],
    ['h', 'Find an address'],
    ['p', 'The tab Find takes an address or a port and lists every applied alias that holds it, the entry that brings it in, and what uses the alias.'],
    ['h', 'Questions'],
    ['table', ['Question', 'Answer'], [
        ['Delete cannot be pressed', 'Something uses the alias. Open the row, follow the links under Used by and take the alias out there first.'],
        ['The kind cannot be changed', 'An alias in use cannot change between addresses, ports and timed.'],
        ['Does renaming break a rule?', 'No. Rules point at the ID of the alias, which never changes.'],
        ['The alias is not offered somewhere', 'Static routes, limiters, application control and the ports of a port forward take only fixed entries.'],
        ['A rule for everything but an alias matches nothing', 'It waits until all of the alias is known, so that nothing passes by mistake.']]])
