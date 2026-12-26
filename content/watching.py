"""How to see what happens now and who uses the line. Every fact is from the code: the pages
Dashboard > Live activity and Traffic monitor, internal/livetraffic and internal/api/live_traffic.go."""
from activation import ch

WATCHING = ch('See what is happening now', 'Two pages of the Dashboard menu: what the firewall decides, and who uses the line.',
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
    ['h', 'The same from the command line'],
    ['term', '> show traffic\n> show traffic applications last day\n> show traffic destinations device "Reception PC"\n> show traffic connections application Mail'])
