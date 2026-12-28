"""Security: the protection level and attacks. Every fact is from the code: internal/config/protection.go and
protection_settings.go, internal/api/protection.go; internal/attacks, internal/secevents, internal/api/threats_attacks.go
and secevents.go, internal/spoof."""
from activation import ch

LEVEL = ch('Choose a protection level', 'One choice turns on the protections for a home, a school, an office or a government body.',
    ['h', 'Compare the levels'],
    ['p', 'Security > Protection level has a row for each protection, with what each level sets, what is set now and what it blocked today. Press the name of a level at the top of its column to compare with that one. Nothing changes by looking.'],
    ['h', 'Use a level'],
    ['steps', [
        ['Press Use', 'A window lists every setting that would change, with what it is now and what it becomes.'],
        ['Untick what should stay as it is', 'A level only turns on: a stronger setting of yours is never made weaker.'],
        ['Press Use again, then Apply changes', 'Nothing works differently before you apply. The firewall then fetches the lists and rules it needs, and renews them by itself.']]],
    ['p', 'The Government level asks a second sign-in step of every account only when the administrator who chooses it has one, so that nobody is locked out.'],
    ['h', 'When something was changed since'],
    ['p', 'State shows Changed for a protection that is no longer as the level sets it. Open the row: Set puts one setting back, and leaves the others and the level alone. Put back does it for all of them. You can also leave them as they are.'],
    ['h', 'What the page shows'],
    ['table', ['Part', 'What it tells'], [
        ['Blocked over time', 'What all protections blocked and let through. Traffic floods are left out, because one flood counts more than everything else together. Choose Custom dates for days of your own.'],
        ['Lists and rules', 'How many entries each has and when it was renewed. Not here yet means that it was never fetched.'],
        ['Networks', 'Names, kept: devices get a filtering profile and cannot use another DNS server. Names: they get a profile, and could go round it. Firewall only: they do not ask this firewall for names.'],
        ['History', 'Who chose a level or changed one of its settings, from the audit log. Compare shows each setting before and after.']]])

ATTACKS = ch('See and stop attacks', 'Who attacks, what was stopped, and what to do about the rest.',
    ['h', 'Read the list of attacks'],
    ['p', 'Security > Attacks gathers what one address does, of one kind, into one attack. It reads every protection each 5 seconds. What your own rules refuse, such as a blocked site or application, is no attack: it is on the Events tab.'],
    ['table', ['State', 'What it means'], [
        ['Under way', 'It goes on, and some of it was let through or only seen.'],
        ['Blocked', 'It goes on, and everything that was reported was stopped, or its address is blocked.'],
        ['Over', 'Nothing came for 2 minutes. The attacker may come back, also from another address.']]],
    ['p', 'Open a row to see the attempts since it began, what was found and how much of each was let through, what it was after, and what to do. A step that changes a setting waits for Apply; a block works at once.'],
    ['p', 'Press a time on the chart to see only the attacks that went on then. Press the chip above the list to see the whole period again. The last 500 attacks are kept.'],
    ['h', 'Block an address'],
    ['p', 'Block drops everything from and to an address for a time, at once and also after a restart. The firewall refuses to block itself, its gateways, and the address you are signed in from. Blocked addresses lists who is blocked and for how long; Block for good makes a firewall rule.'],
    ['h', 'Blocking by itself'],
    ['p', 'On the Settings tab, choose for each kind of attack whether to show a popup, to send a message, and to block the source, and from which severity. It works within seconds of the first report.'],
    ['table', ['Case', 'What happens'], [
        ['A server that answers your own devices', 'It is never blocked. Only an address that opened the connection is.'],
        ['A port scan or a decoy port', 'Its sender can be made up, so only what the address opens is stopped.'],
        ['An address you unblocked', 'It is not blocked again for the same attack.'],
        ['Your own devices', 'They are blocked only when you say so. Not blocked automatically today names each one that was left alone, with the reason.']]],
    ['h', 'Find one event'],
    ['p', 'The Events tab is one list of what every protection did, a line for each. The same thing within a minute is one line with the number of times. Press a line for its details; press an address to see only that one. Advertising and trackers are left out, because every page asks for them.'],
    ['p', 'The last 20,000 lines are searched at once, and 60 days are kept. To keep them longer, send them to a log server of your own: Services > Syslog forwarding, Security events.'],
    ['h', 'Silence a false alarm'],
    ['p', 'Silence rule makes the intrusion engine say nothing more of one rule, for one source, one target or everyone. The list is in Security > Suppressions. For a published site, use the exceptions of the WAF.'],
    ['h', 'False addresses'],
    ['p', 'A device that claims the address of the firewall, or again and again that of another device, is shown as Address spoofing, and blocked by its hardware address when you choose so. Devices on one switch or Wi-Fi reach each other without the firewall: turn on ARP inspection on the switch, and client isolation on guest Wi-Fi.'])
