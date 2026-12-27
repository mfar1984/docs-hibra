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
