"""Security: the protection level, attacks, intrusion detection and application control. Every fact is from the code: internal/config/protection.go and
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

# internal/config/ips.go and rulesets.go, internal/ruleset, internal/threatlog, internal/api/threats_detections.go.
INTRUSION = ch('Find and stop intrusions', 'Rules that know the traffic of malware, break-ins and scans, and what to do with what they find.',
    ['h', 'Turn it on'],
    ['steps', [
        ['Open the Settings tab', 'Security > Intrusion detection > Settings. Every WAN is read by default; untick it to choose interfaces yourself.'],
        ['Choose the mode', 'Detect reads a copy of the traffic and only alerts. Prevent has the traffic pass through the engine, so a rule set to Block stops it.'],
        ['Turn on a rule set', 'On the Rule sets tab, the firewall\'s own set is there already. Choose its policy.'],
        ['Save, then Apply changes', 'Start with Detect for a few days, look at what is found, then change to Prevent.']]],
    ['note', 'In Prevent, connections of the interfaces it reads do not take the fast path, so they are slower. The engine sees traffic that passes through the firewall; This firewall\'s traffic on the Settings tab adds the firewall\'s own.'],
    ['h', 'Read what was found'],
    ['p', 'The Detections tab has one row for each rule that found something, the newest first, below a chart of what was blocked and what was only alerted about. Choose Custom dates for days of your own. Open a row to see who set the rule off, what it was after, and the rule itself.'],
    ['table', ['Action', 'What the rule does now'], [
        ['Block', 'It stops the traffic and writes an alert. In Detect it only alerts.'],
        ['Alert', 'It writes an alert and lets the traffic pass.'],
        ['Off', 'It was on when it found this, and is off now.']]],
    ['p', 'Explain asks the AI assistant what the rule looks for. Block next to a source keeps that address out altogether.'],
    ['h', 'When it is a false alarm'],
    ['steps', [
        ['Open the row and press Silence', 'Silence the rule for one source or one target. For everyone is there too, and is rarely right.'],
        ['Or change This rule', 'Off or Alert holds for every device, whatever the policy of the set says.'],
        ['Save, then Apply changes', 'The engine reads its rules again without a restart.']]],
    ['note', 'A silenced rule raises no alert, but a rule set to Block still blocks. To let the traffic pass, set the rule to Alert or Off.'],
    ['p', 'Fewer alerts of one rule, on the Exceptions tab, keeps a rule that fires very often from filling the list: at most so many alerts in a time, counted for each source or each target.'],
    ['h', 'Rule sets and policies'],
    ['table', ['Policy', 'What it is for'], [
        ['Connectivity', 'Only the surest rules, so that nothing useful is stopped.'],
        ['Balanced', 'The usual choice, and right for a firewall with a few gigabytes of memory.'],
        ['Security', 'More categories block. Expect some false alarms.'],
        ['Custom', 'What it becomes when you change a category yourself.']]],
    ['p', 'The firewall\'s own set is on its disk: nothing is fetched for it, newer rules come with System > Updates > Update the lists, and it works in offline mode. A set of another publisher is fetched from its address, as often as you choose. When the publisher does not answer, the last good rules stay in use. Renewals shows what each one brought.'],
    ['p', 'When two sets have a rule of the same number, the set listed first keeps it. A few rules only help another rule: they remember something and raise no alert.'],
    ['p', 'Every rule takes memory. The Memory panel tells how much the rules on the page would need and how much this firewall has.'],
    ['h', 'Rules'],
    ['p', 'On the Rules tab, find any rule by its number or by words. Changed by hand lists those you changed, with who did it and when; Put back gives a rule to its set again.'],
    ['p', 'My own rules makes a rule from a few fields: from, to, protocol, port, and the text or name to look for. Write the rule by hand is for everything else:'],
    ['table', ['Part', 'What to write'], [
        ['Action', 'alert, drop (stops, only in Prevent), reject (stops and tells both ends) or pass (no other rule looks).'],
        ['Protocol, source, target', 'Such as tcp $HOME_NET any -> $EXTERNAL_NET 23. <> in place of -> means both ways.'],
        ['Options', 'In brackets, each ended by a semicolon. msg says what it finds, sid is its number, from 1000000 to 1999999, and rev its revision.']]],
    ['p', 'Check and add reads the rule first and says what is wrong with it. The engine reads it when you apply.'],
    ['h', 'Watch the engine'],
    ['p', 'The Engine tab shows the traffic it read in the last hour, minute by minute, how busy each thread is, and its log. Packets not read means that the engine did not keep up: choose the Light profile, a lighter policy, or fewer interfaces. When it is down, on the Settings tab, says whether traffic then passes unread or stops.'])

APPLICATIONS = ch('Control applications', 'Allow, log or block applications by what their traffic says, for everybody or for some.',
    ['h', 'How an application is recognised'],
    ['p', 'The firewall reads the name a device asks for when a connection opens: the server name of TLS and QUIC, or the host of plain HTTP. Protocols such as SSH, RDP and BitTorrent are known by their first packets. Nothing is decrypted, and neither the intrusion engine nor the web proxy is needed.'],
    ['p', 'Domains that several services share are left out of the catalogue, so that blocking one application does not break another. The row of an application says so where it matters.'],
    ['h', 'Block or log'],
    ['steps', [
        ['Open Security > Application control', 'The Applications tab has a row for each category. Press a row to see its applications.'],
        ['Choose an action', 'For the whole category in its row, or for one application inside it. An action for the category replaces the choices of its applications.'],
        ['Save, then Apply changes', 'New connections follow at once. A blocked connection is ended when its name is read.']]],
    ['table', ['Action', 'What happens'], [
        ['Allow', 'The traffic passes and is counted. No line is written.'],
        ['Log', 'The traffic passes, and each use is on the Uses tab.'],
        ['Block', 'The connection is ended, and each use is on the Uses tab.']]],
    ['note', 'Log an application for a few days before you block it: the Uses tab then shows who would notice.'],
    ['h', 'Make an exception'],
    ['p', 'An exception gives an application or a category another action for some devices, groups of devices, networks, aliases or addresses. It can keep to the hours of a schedule and end by itself.'],
    ['steps', [
        ['Start where you see the need', 'Allow or Block beside a device in an open application, the same buttons in the details of a use, or Add on the Exceptions tab.'],
        ['Say for whom, when, and until when', 'Leave For at Everybody for an exception that holds for all.'],
        ['Check the order', 'Exceptions are read from the top and the first that fits decides. Move up and Move down change the order.']]],
    ['p', 'Check a name tells which application a name belongs to, and what happens to it for the device, group or network you choose.'],
    ['h', 'Add an application of your own'],
    ['p', 'On the My applications tab, give it a name and up to 20 domains; names below a domain count too. Not in the catalogue, under the tables, lists names that carried traffic and belong to no application: Add starts one from there.'],
    ['h', 'What is counted'],
    ['p', 'For each day the firewall keeps the traffic with the internet of each application and device, the names asked for, and the uses that were blocked or logged. The lists hold whole days; the chart follows the period exactly. To count uses only, untick Count traffic on the Settings tab.'],
    ['p', 'Uses writes one line for each device and application in 10 seconds, however many connections were opened.'],
    ['h', 'Settings'],
    ['table', ['Setting', 'What it does'], [
        ['Networks it applies to', 'Every network, or only those you tick, with single addresses and aliases added to them.'],
        ['New applications', 'The action of an application that an update adds to the catalogue, and of each category without an action of its own.'],
        ['QUIC (HTTP/3)', 'Read the name and decide is enough for most networks. Block makes browsers use TLS over TCP instead.'],
        ['Never controlled', 'Devices and networks that are left alone, whatever the exceptions say.']]],
    ['h', 'When it does not block'],
    ['table', ['What you see', 'Why'], [
        ['State says Not working', 'The reason is at the top of the page.'],
        ['The name is not in the open', 'Encrypted Client Hello, a VPN or a relay hides it. Block the category VPN and proxies as well.'],
        ['A security profile leaves the traffic alone', 'A profile that skips the intrusion engine skips application control too.'],
        ['A page still opens', 'It was open already, or it comes from a shared domain. Check a name tells which.']]])

# internal/config/threats_intel.go and intel_more.go, internal/intel, internal/modules/intel, internal/api/threats_intel.go.
THREATINTEL = ch('Block known bad addresses', 'Feeds list addresses of attackers, botnet servers and hijacked networks. The firewall blocks connections with them.',
    ['h', 'Turn on a feed'],
    ['steps', [
        ['Open Security > Threat intelligence', 'The feeds are at the left of the Addresses tab. The firewall\'s own list is on its disk; nothing is fetched for it.'],
        ['Choose a feed and tick Use', 'What it holds is written beside the tick. Choose its direction, and what happens to the connection.'],
        ['Save, then Apply changes', 'A feed of another publisher is fetched from that publisher now, and then as often as the settings say.']]],
    ['table', ['Direction', 'What is blocked'], [
        ['Inbound', 'Everything that comes from a listed address, answers included.'],
        ['Outbound', 'Your devices, and the firewall itself, reaching for a listed address. Right for lists of botnet servers.'],
        ['Both ways', 'Both.']]],
    ['p', 'Reject tells a device inside at once that the connection is refused. What comes from outside is always dropped without an answer.'],
    ['p', 'Feeds are read before the firewall rules, and need neither the intrusion engine nor the web proxy. When feeds are on, every way to a listed address is closed, whatever a rule allows.'],
    ['h', 'Read what was blocked'],
    ['p', 'The two charts show inbound and outbound apart. Inbound blocks are the ordinary noise of the internet: scans that never stop. An outbound block means that a device of yours reached for a listed address, and that deserves a look.'],
    ['p', 'The table under the charts lists the addresses, those blocked most first. Press one for its details: its country, the feeds that list it, the services asked for, and the devices behind it. The lists hold whole days; the charts follow the period exactly.'],
    ['p', 'The Blocks tab has every block, one line for each address and service in 10 seconds. When very many come at once, the rest are only counted, and the foot of the table says how many.'],
    ['h', 'When a device reached out'],
    ['steps', [
        ['Open the address', 'Press the device under Devices that reached for it to see what else it did.'],
        ['Check the device', 'Look for software nobody installed, and run its antivirus. A device that tries the same address again and again is the likeliest to be infected.'],
        ['Or the site is harmless', 'Many sites can share one address. Look the address up, and make an exception when you are sure.']]],
    ['h', 'Never block an address'],
    ['p', 'Press Never block it in the details, or Add on the Exceptions tab. An exception is an address, a network or an alias, and can end by itself. It holds for every feed and both directions; the rules and the other protections still look at the traffic.'],
    ['p', 'The networks, addresses and gateways of the firewall itself are never blocked, whatever a feed lists. They are under Always protected.'],
    ['p', 'Look up an address says whether an address is blocked now, by which feed, and why not when it is not. Nothing is asked outside the firewall.'],
    ['h', 'Add a feed of your own'],
    ['p', 'Add a feed takes the web address of a text file with one address, network or range on each line. Try it fetches the file once and says how it was read and how many entries would be loaded.'],
    ['p', 'Addresses that are never on the internet, private ranges, and networks too wide to block are left out.'],
    ['h', 'Settings'],
    ['table', ['Setting', 'What it does'], [
        ['Update every', 'The time all feeds have. A feed can have its own.'],
        ['When a feed fails', 'The last list stays in use. Or stop using it after 7 days without a good fetch.'],
        ['Limits', 'The most entries of one feed and of all together. Every entry takes memory.'],
        ['Open connections', 'End them when an address comes to a list, or let them finish.'],
        ['Records', 'Which way is listed one by one, and how long blocks and counts are kept. Both ways are always counted.'],
        ['Messages', 'Tell you when a device reaches for a listed address, when a feed fails three times, or when it suddenly doubles or halves.']]],
    ['note', 'In offline mode no feed is fetched. The lists that are here stay in use, and the firewall\'s own list comes with System > Updates.'])

# internal/config/threats_blocked.go, internal/blocked, internal/api/threats_blocked.go and threats_blocked_let.go.
BLOCKED = ch('See what was blocked, and let it through', 'Every protection blocks for its own reason. One page says what was blocked, which device it was, and which protection did it.',
    ['h', 'Read the page'],
    ['p', 'Security > Blocked threats has one row for each protection. Press a row for what it blocked, those blocked most first, and press one of these for its details: the reason, the service asked for, and the devices.'],
    ['table', ['Kind', 'What it is'], [
        ['Threat', 'Attacks and harmful things, stopped by threat intelligence, intrusion detection, DNS protection, the antivirus and the like.'],
        ['Policy', 'What your own choices refuse: firewall rules, GeoIP, application control, the web filter and DNS categories.']]],
    ['p', 'Inbound is what was tried from outside, and most of it is the ordinary noise of the internet. Outbound is what a device of yours asked for. An outbound threat deserves a look: something on that device may have asked for it.'],
    ['p', 'The charts follow the period exactly. The lists hold whole days.'],
    ['h', 'Find out why something does not open'],
    ['steps', [
        ['Press Why is it blocked?', 'It is above the table.'],
        ['Choose the device and enter the site or address', 'The firewall goes through the name, the rules and the protections in order, as it does for a real connection.'],
        ['Read the answer', 'It names the protection that stops it and the reason, and what was blocked for that device in the last 7 days.']]],
    ['h', 'Let it through'],
    ['p', 'Press Let it through in the answer or in the details of something blocked. Say for whom and until when, then Apply changes. The exception is kept by the protection that blocked it, so its own page shows it too.'],
    ['p', 'Some protections make exceptions for every device only, and some have none that end by themselves. The window offers what the protection can do.'],
    ['p', 'The Let through tab lists the exceptions of every protection. Block again takes one away.'],
    ['note', 'Letting something through one protection does not open it in the others. Ask Why is it blocked? again when it still does not open.'],
    ['h', 'Settings'],
    ['table', ['Setting', 'What it does'], [
        ['Records', 'For how many days each block and the counts are kept, and the most lines of all. The oldest go first.'],
        ['What is written', 'Threats always are. What firewall rules, GeoIP, and applications, sites and names refuse can be left out.'],
        ['Leave out', 'Advertising and tracking names, and single tries from the internet that reach no service.'],
        ['Let through', 'What the window starts with, and whether a note must be written.'],
        ['Messages', 'Tell you when a device inside is stopped as a threat, when a device is blocked more than usual, or when something let through ends. A summary can come each day or each week.']]],
    ['p', 'These settings change what is written, never what is blocked.'])
