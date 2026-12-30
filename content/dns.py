"""The DNS pages: the resolver, encrypted endpoints, Dynamic DNS and local records. Every fact is from
the code: internal/config/resolver.go, dnsprotect.go, endpoints.go, ddns.go and their modules."""
from activation import ch

RESOLVER = ch('Set up the DNS resolver', 'Where the firewall answers DNS, whom it asks, and how it keeps devices on its own resolver.',
    ['h', 'What it does'],
    ['p', 'The resolver answers the DNS queries of your networks on port 53. The filtering profiles, the blocklists and the query log work through it. Turned on, it starts at every boot. Devices use it once DHCP gives them the address of the firewall as their DNS server, or when it is typed in by hand.'],
    ['h', 'Turn it on'],
    ['steps', [
        ['Open DNS > Resolver settings and switch on Enable resolver', 'The switch is at the top of the page.'],
        ['On Interfaces, choose where it listens', 'All internal interfaces covers every internal network with a fixed address, and the VPN tunnels that use the firewall for DNS. Selected interfaces lets you tick them. Networks behind another router that may also ask go under Additional networks.'],
        ['On Upstream servers, choose the resolution', 'Forwarding asks the servers you list. Recursive starts at the root servers and works down, so no single company sees every name.'],
        ['Press Save, then Apply changes', 'State shows Running when it answers.']]],
    ['h', 'Upstream servers'],
    ['p', 'Up to eight servers, all asked with one protocol: DNS over TLS, DNS over HTTPS, or plain UDP and TCP. For the encrypted two, the certificate of the server must carry the TLS host name you give. Egress sends the queries to one server through one gateway. When all servers fail, the firewall returns SERVFAIL, or resolves from the root servers itself.'],
    ['h', 'Conditional forwarding'],
    ['p', 'Queries for a domain and every name below it go to servers of its own, such as the domain controllers of an office or a branch behind a VPN. A network such as 10.1.0.0/16 in place of a domain sends the reverse lookups of its addresses there. These servers are asked with plain DNS. Their answers may hold private addresses.'],
    ['h', 'Security'],
    ['table', ['Protection', 'What it does'], [
        ['DNSSEC validation', 'Checks the signatures of signed domains and refuses a forged answer. The clock of the firewall must be right.'],
        ['DNS rebinding protection', 'Takes private addresses out of answers about public names, so that a web page cannot reach into your network through a browser. Domains that do this on purpose go under Exceptions.'],
        ['Redirect DNS to this resolver', 'A device that asks another server on port 53 is answered by this resolver. Nothing in the device changes.'],
        ['Block DNS over TLS', 'Drops port 853. An app then falls back to the DNS server of the device.'],
        ['Block DNS over HTTPS', 'Drops HTTPS and QUIC to the known public resolvers, and to those you add. A resolver that shares its address with a website, or that is not on the list, is not caught.'],
        ['Strip ECH keys', 'Takes the keys out of DNS answers with which a browser hides the name of a site. The web filter, application control and rules with names can then read it. The connection stays encrypted. It works while something reads names.'],
        ['QNAME minimisation', 'Each server on the way is asked only for the part of the name it needs.'],
        ['Hide identity and version', 'The resolver does not say which software it is.']]],
    ['p', 'Devices under Exceptions are left alone by the redirection, by both blocks and by Strip ECH keys. The queries of the firewall itself are never touched. What a VPN app on a device sends leaves encrypted and is not seen.'],
    ['h', 'Local domain'],
    ['p', 'With Register DHCP clients, a device that calls itself laptop is found at laptop.home.arpa when home.arpa is your domain. Local records and fixed addresses go first, and a name belongs to one device at a time. Unregistered names decides what happens to a name in your domain that nobody has: Return NXDOMAIN keeps the query on the firewall, which is right for a private domain. Choose Forward upstream when the domain also has names on the internet.'],
    ['h', 'Cache and performance'],
    ['table', ['Setting', 'What it does'], [
        ['Message cache and RRset cache', 'Memory for answers and for records. The second is best about twice the first.'],
        ['Minimum and maximum TTL', 'The shortest and longest time an answer is kept, whatever the domain says.'],
        ['Prefetch', 'Renews popular records shortly before they run out.'],
        ['Serve expired', 'Gives the old answer while a new one is fetched, which helps when the line is down.'],
        ['Threads', 'Automatic follows the processor.']]],
    ['p', 'Flush cache forgets every answer at once: use it after a domain moved. Test lookup asks the running resolver for a name, as a device would.'],
    ['h', 'Questions'],
    ['table', ['Question', 'Answer'], [
        ['Where is Rebind and hijack protection?', 'On the Security tab of this page. The old address leads there.'],
        ['Why does an interface say Not listening?', 'It has no fixed address, it is off, or the change is not applied yet.'],
        ['Does the firewall use the resolver for its own lookups?', 'That is a separate choice in System > General > Name resolution. The Local domain tab shows it.']]])

ENDPOINTS = ch('Filter devices away from home with encrypted DNS', 'Phones and laptops outside use the resolver of the firewall over DNS over HTTPS or DNS over TLS.',
    ['h', 'What it is for'],
    ['p', 'A phone on mobile data does not use your resolver, so nothing is filtered for it. With an encrypted endpoint it sends its DNS queries to this firewall over an encrypted connection, and gets the filtering profile you choose.'],
    ['h', 'Before you begin'],
    ['p', 'You need a name that leads to the public address of the firewall, such as dns.example.com, and a certificate the devices trust. The resolver must be on.'],
    ['h', 'Set it up'],
    ['steps', [
        ['Open DNS > Encrypted endpoints, Listeners', 'Type the server name. The ports are 8853 for DNS over HTTPS and 853 for DNS over TLS. Android uses only 853.'],
        ['On Certificate, choose the source', 'With Let\u2019s Encrypt, make a certificate in Services > Certificates for the server name and, for DNS over TLS, for *. in front of it. One signed by this firewall is accepted only by devices that trust its authority.'],
        ['On Clients, press Add', 'Give the client a name and a filtering profile.'],
        ['Switch on Enable endpoints, press Save, then Apply changes', 'The ports are opened by themselves on the interfaces under Listeners, and closed again when you switch it off.'],
        ['Choose the client and copy its address to the device', 'Or press Show QR code and read it with the camera of the device. On Android it goes into Private DNS. Browsers take the DNS over HTTPS URL.']]],
    ['h', 'The token'],
    ['p', 'The address of each client holds a token. Anyone who has it can use the resolver as that client, so remove the client or press New token if it leaks; the old one stops working after Apply changes. A wrong token gets no answer. Tokens are hidden in the change list and in the audit log.'],
    ['p', 'The queries of a client are in the query log like those of any device, and the last ones are below the list of clients.'])

DYNDNS = ch('Keep a host name on a changing address', 'Dynamic DNS tells your DNS provider when the address of the firewall changes.',
    ['h', 'Add a host name'],
    ['steps', [
        ['Open DNS > Dynamic DNS and press Add', 'Choose your provider, or an account you made before.'],
        ['Type the token or password of the provider', 'With many providers, Connect checks the sign-in and lists your names. It changes nothing.'],
        ['Choose or type the names', 'With some providers the firewall can create a new one.'],
        ['Choose where the address comes from', 'WAN in use follows failover from one line to another. An interface of your choice always gives its own address.'],
        ['Press Add and save, then Apply changes', 'The first update goes out within seconds.']]],
    ['h', 'Interface address or external check'],
    ['p', 'Interface address reads the address from the interface. When the firewall stands behind another router, that address is a private one. Choose External check then: a service on the internet says which address it sees. It is off until you choose a service on the Settings tab, because that service learns the address of the firewall.'],
    ['h', 'When updates are sent'],
    ['table', ['Setting', 'What it does'], [
        ['Check interval', 'How long an answer of the external check is kept. A change on the interface is noticed within seconds.'],
        ['Verify published record', 'How often the record is read at the provider, and put right if someone changed it.'],
        ['Refresh unchanged record', 'With providers that cannot be read, the same address is sent again after this long, so that the name does not expire.'],
        ['Wait after a change', 'A new address must stay this long before it is published.'],
        ['Private addresses', 'Publish them only for names used inside your own networks.']]],
    ['p', 'Where the provider allows reading, the firewall reads the record first and writes only when it differs. A name with two records of one type is left alone.'],
    ['h', 'When an update fails'],
    ['p', 'The firewall tries again after 1, 2, 5, 10 and 30 minutes, then every hour. When the provider refuses the sign-in or does not know the name, it stops until you change the settings or press Update now. The status, the answer of the provider and the history are beside and below the host name, and Event log holds them all.'],
    ['p', 'In a high availability pair the active firewall sends the updates and the other one stands by.'],
    ['h', 'Passwords and tokens'],
    ['p', 'They are kept on the firewall and never shown again. When you change the server of an account, type them again: a saved one is never sent to another server. Deleting an account does not cancel its token at the provider, so cancel it there. Deleting a host name leaves its record at the provider as it is.'])

RECORDS = ch('Give devices names of your own', 'Local records answer names such as nas.home.arpa on your network.',
    ['h', 'Add a record'],
    ['steps', [
        ['Open DNS > Local records and press Add', 'Type a host name, such as nas.'],
        ['Type the address', 'The type follows it: A for IPv4, AAAA for IPv6. Choose CNAME to point to another name.'],
        ['Press OK, Save, then Apply changes', 'Press a row and Edit to change it, or press the row twice.']]],
    ['h', 'How names are read'],
    ['table', ['Host name', 'What it answers'], [
        ['nas', 'nas and the domain of the firewall, such as nas.home.arpa. The domain is set in System > General.'],
        ['printer.office.example.net', 'The name as it is. It wins over what the internet says for that name.'],
        ['*.apps', 'apps and every name below it. A name below it with a record of its own keeps its own answer.'],
        ['*', 'Every name in your domain. Devices are then found by name only when they have a record.']]],
    ['p', 'A name may have several addresses: add a record for each. A CNAME answers what the other name has, so an address is changed in one place; such a name takes no other record. Each address also answers the other way round, address to name, with the first record that has it.'],
    ['h', 'Names without a record'],
    ['p', 'DHCP names lists the devices that are found by the name they gave the DHCP server or by their fixed address. Firewall names lists the names of the firewall itself.'])
