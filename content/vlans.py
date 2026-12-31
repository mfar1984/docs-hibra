"""VLANs, and VLANs in VLANs (QinQ). Every fact is from the code: internal/config/vlans.go,
internal/config/vlansize.go, internal/modules/vlan, internal/diag/linesize.go and the page
Network > VLANs."""
from activation import ch

VLANS = ch('Split a cable with VLANs', 'Several networks or lines on one cable, and QinQ for a provider that asks for two tags.',
    ['p', 'A VLAN puts a number, the tag, on every packet. One cable then carries several networks that do not mix. The switch at the other end must know the same number.'],
    ['h', 'Add a VLAN'],
    ['steps', [
        ['Open Network > VLANs and press Add VLAN', 'Choose the card, or the link aggregation, and enter the number from 1 to 4094.'],
        ['Give it a use', 'Under Network > Interfaces, add an interface on the new VLAN: a network of yours with a fixed address, or a WAN with DHCP or a fixed address. For PPPoE, choose the VLAN as the port of the connection.'],
        ['Press Apply', 'Then press Keep when everything still works.']]],
    ['term', '> add vlan 20 on enp2s0 name "Guests"\n> show vlans\n> apply'],
    ['h', 'Two tags: QinQ'],
    ['p', 'Some providers hand over a line with two tags, an outer one for the way through their network and an inner one for the service. Ask them for both numbers, and for the type of the outer tag: 802.1ad (0x88a8), or 802.1Q (0x8100) for both. The inner tag is always 802.1Q.'],
    ['steps', [
        ['Add the outer VLAN', 'On the card, with the type your provider names.'],
        ['Add the inner VLAN in it', 'The page shows them as a tree: card, outer VLAN, inner VLAN.'],
        ['Use the inner VLAN', 'As a WAN with PPPoE, DHCP or a fixed address, or as a network of your own.']]],
    ['term', '> add vlan 200 on enp3s0 type 802.1ad\n> add vlan 35 in 200 on enp3s0\n> show vlans\n> apply'],
    ['p', 'The same number cannot be used twice on one card, nor twice in one outer VLAN. In two different outer VLANs it can. An outer VLAN goes last: while something is in it or uses it, the firewall refuses and names what does.'],
    ['h', 'Packet sizes'],
    ['p', 'The second tag needs 4 bytes more on the cable. The firewall works the sizes out by itself and sets the card and the outer VLAN. Open a VLAN to see them.'],
    ['table', ['The card carries', 'Outer VLAN', 'Inner VLAN', 'PPPoE on it'], [
        ['1504 or more', '1504', '1500', '1492'],
        ['1500 at most', '1500', '1496', '1488, and the VLAN shows a warning']]],
    ['p', 'With the smaller sizes everything works, and the firewall tells both ends of a connection to send less at a time. A switch or a provider on the way can still carry less than your card. Test the line finds out: it sends packets that may not be cut, and names the size to use.'],
    ['term', '> run line-test wan2'],
    ['h', 'When a change goes wrong'],
    ['p', 'A change of a WAN, or of the VLAN it runs on, is on trial for at least 3 minutes, because a PPPoE line can take that long to connect again. When nobody presses Keep, the old settings come back by themselves. Other changes keep the time set under System > General.'],
    ['term', '> show trial\n> keep\n> go-back'],
    ['p', 'Keep asks once more while a WAN is not connected. All three work on the console too, so a screen and a keyboard are enough when the page cannot be reached.'],
    ['h', 'Good to know'],
    ['p', 'An outer VLAN with others in it runs on a network card or a link aggregation, not on a bridge. An inner VLAN can be a member of a bridge. Three tags are not supported, nor VLANs over Wi-Fi.'],
    ['p', 'PPPoE in two tags costs the processor more than in one: what comes from the internet does not take the fast path.'],
    ['p', 'A version of HibraOS without QinQ stops the inner VLANs when it is installed, and refuses changes while they are set up. System > Updates says so before. Remove them first when you go back.'])
