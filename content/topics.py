"""The CLI's topics, and which words of the commands belong to each. build.py stops when a command
has no topic, so a new command of the firewall cannot be forgotten here."""
TOPICS = [
 ('First steps', 'Sign in, unlock, and change settings safely: a draft, a review, then apply.', 'help ai clear unlock lock edit review apply keep discard done exit changes history version'),
 ('Firewall rules', 'What may pass, from where to where, and when.', 'rule rules heading rule-counters apps app schedule schedules online-service online-services'),
 ('Address translation', 'Port forwards, outbound addresses, one-to-one and NAT64.', 'forward outbound one-to-one prefix-map nat64 translation'),
 ('Groups, zones and addresses', 'Names for addresses, ports, devices and interfaces.', 'group groups zone zones virtual-ip virtual-ips refresh-groups'),
 ('Interfaces and links', 'Network cards, VLANs, bridges, Wi-Fi, dial-up and mobile.', 'interface interfaces card cards vlan vlans bridge bridges link-aggregation link-aggregations dial mobile ask-lease release-lease renew release ipv6 ipv6-broker ipv6-brokers ipv6-leases softwire wireless wifi-user wifi-users lldp lldp-neighbours advertisements connect disconnect'),
 ('Routing and multiple lines', 'Gateways, static and dynamic routes, and what happens when a line fails.', 'route routes gateway gateways gateway-group gateway-groups default-gateway multi-wan links sdwan bgp bgp-neighbour bfd ospf ospf-interface route-filter route-filters routing'),
 ('Traffic shaping', 'Limits, queues and priorities.', 'shaping limiter limiters queue queues priority-rule priority-rules data-limit data-limits data-use'),
 ('Threat protection', 'Intrusion prevention, applications, web filter, antivirus and inspection.', 'intrusion app-control threat-intel threat-feed threat-feeds web-filter antivirus inspection inspected-device ruleset rulesets suppression suppressions blocked-threats block file-blocking files allowed-file refused-file malware infected honeypot web-guard waf-events web-flood site-flood attack-sources geoip web-proxy mail'),
 ('Attacks and DDoS', 'Rate limits, floods, siege mode and cutting an attacker off.', 'ddos rate-limits service-limit service-limits syn-flood syn-limit siege attacks attack-history attackers auto-cut-off cut-off ban banned port-knock port-knocks hold'),
 ('DNS and profiles', 'The resolver, records, blocklists and what each device may open.', 'dns resolver dnssec dns-cache dns-record dns-records dns-enforcement dns-log dns-speed forwarder forwarders domain-server domain-servers domain-rule domain-rules blocklist blocklists profile profiles profile-use profile-uses default-profile dynamic-dns dynamic-dns-name mdns'),
 ('DHCP', 'Addresses for devices, leases and reservations.', 'dhcp dhcp-use lease leases reservation reservations'),
 ('Devices and users', 'What is on the network, groups of devices and guests.', 'device devices device-group device-groups device-group-member device-names usage user-group user-groups signed-in sign-out guest-portal guests captive-portal customers'),
 ('VPN', 'WireGuard, OpenVPN, IPsec and Tailscale.', 'vpn wireguard vpn-tunnel vpn-tunnels vpn-device vpn-site vpn-peer vpn-peers vpn-file vpn-user vpn-users vpn-connections vpn-on-active-only openvpn openvpn-server openvpn-servers openvpn-sessions openvpn-disconnect openvpn-file ipsec ipsec-key ipsec-tunnel ipsec-tunnels tailscale'),
 ('High availability', 'Two firewalls that stand in for each other.', 'pair sync-section'),
 ('System and access', 'Name, time, accounts, SSH, certificates, licence and updates.', 'system web-ui web-certificate ssh ssh-key ssh-keys console sign-in sign-in-servers access accounts roles sessions tokens certificates certificate-request licence updates update unlock-password plugins connections'),
 ('Backup, care and power', 'Backups, copies, services, restarts and shutting down.', 'backup backups backup-parts system-copy system-copies back-to-copy self-restart service services start-service stop-service restart support-file support-files support-session factory-reset reboot shutdown repair time-servers disks disk-test disk-tests health-messages health-event health-events watch watched watches'),
 ('Network services', 'Syslog, SNMP, time, UPnP and other services the firewall offers.', 'syslog snmp time-server igmp netflow upnp upnp-ports close-port speed-page notifications automation automations test-packet'),
 ('Tests and monitoring', 'Find out what is wrong: ping, capture, states, logs and Hibra Trace.', 'ping traceroute lookup monitor graph log states neighbours sockets capture captures capture-lines close port-test port-scan speed-test speed-tests internet-speed trace trace-repair'),
]

# What the firewall answers, for the commands where seeing it helps.
OUT = {
 'add rule': 'fw01 [edit] > add rule lan block protocol tcp to 10.9.9.9 port 443 note "No HTTPS there"\n  In the draft: rule lan 2  block tcp from any to 10.9.9.9 port 443  "No HTTPS there"',
 'move rule': 'fw01 [edit] > move rule lan 2 above 1\n  In the draft: the rule is now lan 1.',
 'show rules': 'fw01 [edit] > show rules lan\n  The rules in the draft:\n\n  lan\n  #  ID  On   Action  Protocol  From  To        Port  Log  Note\n  1  r2  yes  block   tcp       any   10.9.9.9  443   no   No HTTPS there\n  2  r1  yes  pass    any       any   any       any   no   Default allow LAN to any',
}
