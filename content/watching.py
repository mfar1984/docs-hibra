"""How to see what happens now and who uses the line. Every fact is from the code: the pages
Dashboard > Live activity and Traffic monitor, internal/livetraffic and internal/api/live_traffic.go;
Devices > All devices, internal/devices and internal/api/device_about.go;
Devices > Bandwidth usage, internal/bwacct and internal/api/bandwidth.go."""
from activation import ch

WATCHING = ch('See what is happening now', 'What the firewall decides, who uses the line now, which devices are there, and how much each one used.',
    ['h', 'What the firewall decides: Live activity'],
    ['p', 'Dashboard > Live activity is one table of every decision as it happens, newest first. The strip at the top counts what was allowed, blocked and reported in the last five minutes. Press a count to see those lines only.'],
    ['table', ['Seen by', 'What it shows', 'It needs'], [
        ['DNS', 'Every name a device asks for, and what blocked it.', 'The query log, in DNS > Query log.'],
        ['Firewall', 'Packets that a rule passes or stops.', 'Logging, turned on in that rule.'],
        ['Application', 'Applications that were stopped or watched.', 'Application control.'],
        ['Intrusion', 'Alerts of the intrusion engine.', 'Intrusion prevention.'],
        ['Flood', 'What DDoS protection drops.', 'DDoS protection.'],
        ['Attack', 'Port scans, wrong passwords, decoy ports, false addresses and attacks on your sites.', 'The protection that finds it.']]],
    ['p', 'A source that is off has a dashed edge and says so. Press it to go where it is turned on.'],
    ['steps', [
        ['Press any value to see only that', 'A device, a site, an application, a service or a reason. Several can be on at once; Show everything takes them away.'],
        ['Press the rest of a line to open its details', 'You see everything known about it, and what the same device did in the last five minutes: where it goes most and what was stopped. From there you can block or allow it, see only this device, or trace it.'],
        ['Choose the columns under View', 'Your browser remembers them. Join repeats puts equal lines together with a count.'],
        ['Press Pause to read in peace', 'New lines are kept and shown when you go on.'],
        ['Press Save as CSV', 'The file has the lines you see now, with your filters.']]],
    ['p', 'The page holds the newest 3,000 lines while it is open and stores nothing. To look further back, use the query log, the firewall log or Hibra Trace.'],
    ['h', 'Who uses the line: Traffic monitor'],
    ['p', 'Dashboard > Traffic monitor shows how full your internet lines are, and which devices, applications and sites fill them. Choose one line or all of them, and the last 5 minutes, hour, 24 hours or 7 days.'],
    ['steps', [
        ['Look at the two rates', 'The bar under each is its share of the line’s speed. It appears once Network > Traffic shaping knows the speed.'],
        ['Split the graph by device or by application', 'Download is above the line and upload below it. Point at the graph for the figures of that moment.'],
        ['Press a device, an application or a destination', 'The whole page then shows it alone, the graph and the connections too.'],
        ['Find the connection', 'Search by device, site, address or port, and press a heading to put the largest first.'],
        ['Press Limit or End', 'Limit gives the device a speed of its own, once you apply. End closes that connection; the device may open it again.']]],
    ['p', 'Sites and applications are named from the name a connection asks for. When there is none, the application is named by its port. If the query log hides who asked, sites stay addresses here too.'],
    ['p', 'The firewall keeps this history for 7 days, so the page is full when you open it. The first days after an update it fills up.'],
    ['h', 'Which devices are there: Devices'],
    ['p', 'Devices > All devices lists every device on the networks behind the firewall, one row for each hardware address with its IPv4 and IPv6 addresses. The firewall finds them by itself, from DHCP, static leases and the devices that talk to it or through it.'],
    ['p', 'Press a figure at the top to see only those devices: online, new in the last 24 hours, not approved, or blocked.'],
    ['steps', [
        ['Press a device to open it', 'You see what it used today by the hour, the hours it was online in the last seven days, how many names it asked for, and what it did last.'],
        ['Say what it is', 'Give it a name, a kind, a note and its groups, choose its filtering profile, and press Save.'],
        ['Decide what it may do', 'Block it, set a data limit, or press Always the same address to give it a static lease.'],
        ['Change several at once', 'Tick them and choose Approve, Add to a group, Give a profile or Block in the bar that appears.'],
        ['Press Apply changes', 'Until then nothing you changed is in force, and the device is marked Not applied.']]],
    ['p', 'Find out the kinds looks which ports the online devices answer on and suggests what each one is, such as a printer or a camera. A suggestion counts only after you press Use this, and that also approves the device.'],
    ['table', ['Question', 'Answer'], [
        ['What does Not approved mean?', 'Nobody has dealt with the device yet. Approve it, or give it a name, a kind, a note or a static lease.'],
        ['Is a device that is not approved stopped?', 'No, it can use the network until you block it. Only a network whose DHCP server serves known devices alone gives it no address until you approve it and apply.'],
        ['What does Block do?', 'The device reaches nothing through the firewall: no internet and no other network. It can still reach devices on its own network, because that traffic does not pass the firewall.'],
        ['Why did a phone come back as a new device?', 'Phones can use a private hardware address that changes. Turn that off for your network in the phone’s Wi-Fi settings.'],
        ['When is a device forgotten?', 'After 30 days away, or the number of days you choose under Settings. A device with a name, a note, an approval or a static lease stays.'],
        ['Why are some hours dashed?', 'The firewall was not looking then, because it was off or had not started to keep those hours.']]],
    ['h', 'How much each device used: Bandwidth usage'],
    ['p', 'Devices > Bandwidth usage adds up what each device received and sent, for the last 62 days. A device is one row by its hardware address, with its IPv4 and IPv6 addresses together. A new address does not make a new row.'],
    ['steps', [
        ['Choose the days', 'Today, 7 days, 30 days, this month, or Custom for any dates that are kept. A single day is shown by the hour.'],
        ['Find a device', 'Search by name, hardware address, IPv4 or IPv6, or choose a network. The figures and the graph at the top follow what you choose.'],
        ['Press a device to open it', 'The graph can be split into received and sent, applications, or IPv4 and IPv6. Below it are the hours it is used, and beside it what it used and how much each of its addresses carried.'],
        ['Press Set a limit', 'The device then has a data limit of its own a day, week or month, once you apply. It follows the device when its address changes.'],
        ['Press Save as CSV', 'The file has the devices you see now, for the days you chose.']]],
    ['h', 'How the numbers are made'],
    ['table', ['Question', 'Answer'], [
        ['What is counted?', 'Traffic between a device and the internet. What stays between your own networks is not counted.'],
        ['How often?', 'Once a minute, from the connections that are open. A short connection that opens and closes between two counts can be missed, so the figures can be a little below your provider’s.'],
        ['What is it compared with?', 'The same number of days before. Today is compared with yesterday up to the same time.'],
        ['What are the addresses no device is known for?', 'Clients of a VPN, devices behind another router, and devices that left before the firewall learned whose address it was.'],
        ['What about the days before the update?', 'Their totals stay. Hours, applications and the amount for each address are kept from the update on.'],
        ['Why does one phone show twice?', 'Phones can use a private hardware address, which may change. Turn that off for your network in the phone’s Wi-Fi settings to keep it as one device.']]],
    ['h', 'The same from the command line'],
    ['term', '> show traffic\n> show traffic applications last day\n> show traffic destinations device "Reception PC"\n> show traffic connections application Mail\n> show devices\n> show device "Reception PC"\n> change device 192.168.1.23 name "Reception PC"\n> show usage today\n> show usage from 2026-12-01 to 2026-12-14\n> show usage days 30 device "Reception PC"'])
