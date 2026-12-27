"""How to choose what devices may open. Every fact is from the code: Profiles > Profiles,
internal/config/profiles.go, profile_time.go, internal/modules/filter and internal/api/profiles.go."""
from activation import ch

PROFILES = ch('Choose what devices may open', 'Block kinds of sites for some people and devices, at the hours you choose, and see what was blocked.',
    ['h', 'What a profile is'],
    ['p', 'A profile says which kinds of sites are blocked, such as gambling or advertising, who that is for, and when. Before a device opens a site it asks for the address of its name. The firewall answers those questions, and tells the device that a blocked name does not exist, or shows the block page.'],
    ['p', 'Profiles > Profiles lists them. Press a profile to open it. Every change you make there is saved at once, and works after you press Apply changes.'],
    ['h', 'Make a profile'],
    ['steps', [
        ['Press Add profile', 'Start from Basic protection, Family or No ads, from what another profile blocks, or from nothing. Give it a name, such as Kids.'],
        ['Under Who gets it, press Change', 'Tick groups of devices, networks and devices, or type an address, a network such as 192.168.1.64/26, or the name of a person who signs in to a VPN, the captive portal or the PPPoE server.'],
        ['Press the categories to block or allow them', 'A category marked No list yet blocks nothing until a list fills it, in DNS > Blocklist sources.'],
        ['Press Apply changes in the bar at the top', 'The devices follow the profile from then on.']]],
    ['p', 'At the top of the page you choose what everyone else gets: a profile, or no filtering. Never filtered names those who are left alone whatever else holds for them.'],
    ['h', 'The hours it holds'],
    ['steps', [
        ['Under When, choose a schedule', 'The schedules are those of Firewall > Schedules. A profile can hold during one, or always except during it.'],
        ['Under Rest of the time, choose another profile', 'Its rules then hold outside the hours, such as Kids during school and Family after it. With No filtering, nothing is blocked outside the hours.']]],
    ['p', 'The bar shows the hours of today, with a mark at the time it is now. The times are those of the time zone of the firewall. A change of hours is followed within about twenty seconds; the resolver starts again and forgets the answers it kept, so the first lookups after it take a moment longer.'],
    ['h', 'Safe results'],
    ['p', 'With Search engines on, Google, Bing and DuckDuckGo leave out adult results. YouTube can be Moderate or Strict. The firewall does this by answering the name of the site with the address its maker keeps for safe results, for the devices of that profile only.'],
    ['table', ['Site', 'Names that are covered'], [
        ['Google', 'www.google.com and its main country domains'],
        ['Bing', 'www.bing.com'],
        ['DuckDuckGo', 'duckduckgo.com and www.duckduckgo.com'],
        ['YouTube', 'www.youtube.com, m.youtube.com, www.youtube-nocookie.com and the two names its apps use']]],
    ['p', 'Other search engines have no such address. Block them as a site of the profile if you need to. What counts as safe is decided by the search engine, and is not perfect.'],
    ['h', 'Sites of one profile only'],
    ['p', 'Type a name such as example.com and choose Block or Allow. It covers the name and everything below it, and wins over the categories. Profiles > Custom rules holds the sites of every profile, and can also answer a name with an address of your own.'],
    ['h', 'Questions'],
    ['table', ['Question', 'Answer'], [
        ['Which profile does a device get?', 'The most exact one. A person who signed in comes first, then the device or its address, then its group, then the smallest network it is in, then what everyone else gets.'],
        ['What does Not reached mean?', 'The entry cannot be followed now, such as a network that may not ask the resolver, or a device whose fixed address is switched off. Hold the pointer on it to read why.'],
        ['Why does a device still open a blocked site?', 'It may ask another resolver, or still remember the address for a few minutes. DNS > Rebind and hijack protection makes every device use the firewall.'],
        ['What happens when a profile is switched off?', 'Its devices are not filtered. They do not get what everyone else gets.'],
        ['Where do the figures of Blocked today come from?', 'From the query log, since midnight. They need the log to be on, in DNS > Query log. Show all opens the log with that profile chosen.'],
        ['What happens on one name for one device?', 'Profiles > Custom rules > Check a name tells it in words: which profile the device gets now, and which rule or category decides.'],
        ['Can a device be let through for a while?', 'Yes, with a code. See Profiles > Bypass codes.']]],
    ['h', 'The same from the command line'],
    ['term', '> show profiles\n> add profile kids block adult,gambling safe-search on youtube strict\n> add profile family block malware,phishing\n> change profile kids only-during school otherwise family\n> change profile kids unblock gambling\n> add profile-use group:children profile kids\n> show profile-uses\n> apply'])
