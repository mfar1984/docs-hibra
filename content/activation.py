"""The Activation document. Every fact is from the code: internal/licence, api/licence.go and
System > Licence in the firewall; Registrations.php and the portal's pages in hibra-backend."""


def ch(n, lead, *b): return dict(n=n, l=lead, s=[x[1] for x in b if x[0] == 'h'], b=list(b))


ACTIVATION = [
    ch('Register your firewall', 'The last question of the first start. It needs nobody’s approval, and no internet when you use your phone.',
       ['p', 'A new firewall runs its 30-day trial from the day its first account was made, with or without internet. Registering it puts it in your account at the HibraOS portal, with a key of its own such as HBR-XXXX-XXXX-XXXX-XXXX. The key stays with the firewall; a licence you buy later is added to it.'],
       ['p', 'The page has two ways side by side. It is the last step of the first start, and under System > Licence.'],
       ['h', 'By e-mail address'],
       ['p', 'When the firewall is on the internet.'],
       ['steps', [
           ['Fill in your e-mail address and organisation', 'The organisation is the company, school or household the firewall is for. If you have a portal account already, use its address: the firewall is added to that account.'],
           ['Press Register', 'The firewall is registered at once, and a letter goes to the address.'],
           ['Open the link in the letter', 'It asks whether the firewall is yours. Say yes, and it is kept in your account. The link works for 14 days.'],
           ['Press Check now under System > Licence', 'The key shows. Without this it shows by itself after the next daily check.']]],
       ['h', 'With your phone'],
       ['p', 'When the firewall has no internet yet, or never will.'],
       ['steps', [
           ['Scan the QR code', 'It is on the page, and on the screen connected to a new firewall.'],
           ['Fill in your e-mail address and organisation on the phone', 'The phone then shows eight letters and digits.'],
           ['Type them on the firewall and press Finish', 'The firewall checks them itself. The letter comes to your e-mail address as above.']]],
       ['p', 'The code only says that the firewall is registered. The key comes when the firewall reaches HibraOS.'],
       ['h', 'From the command line'],
       ['term', '> run licence email anna@example.com organisation "Example School"\n> run licence phone\n> run licence phone K7PD 3XWM\n> show licence'],
       ['p', 'The older way with a six-digit code by e-mail is there too.'],
       ['term', '> run licence register anna@example.com name "Anna Lim" organisation "Example School"\n> run licence code 123456'],
       ['h', 'Open your account at the portal'],
       ['steps', [
           ['Go to portal.hibra.org and choose Set a password', 'An account made from a firewall has no password yet. A code comes by e-mail.'],
           ['Sign in', 'The first time, the portal asks you to set up an authenticator app on your phone. Every sign-in needs a code from it.'],
           ['Open Licences', 'Your key is there, with the firewall that uses it.']]],
       ['h', 'What is sent'],
       ['p', 'What you typed, the firewall’s ID, name and version, and a hash of its hardware. The serial numbers themselves, your traffic and your devices are never sent.']),
    ch('Register in the portal first', 'Get the key before the firewall is installed, then enter it.',
       ['steps', [
           ['Open portal.hibra.org and choose Register', 'Give your name, organisation, sector, country, e-mail address and a password.'],
           ['Type the code from the e-mail', 'The account and its first key are made at once.'],
           ['Set up your authenticator app', 'The portal then opens, with your key on the Overview page.'],
           ['Enter the key on the firewall', 'System > Licence, under I have a key. Press Activate.']]],
       ['term', '> run licence activate HBR-XXXX-XXXX-XXXX-XXXX'],
       ['h', 'More than one firewall'],
       ['p', 'Each firewall needs a key of its own. In the portal, open Licences and press Get a key. You may hold a few keys that no firewall uses yet; the page says how many.']),
    ch('Trial and licence', 'What the key covers, and how a licence is added to it.',
       ['table', ['State', 'What it means'], [
           ['Not activated', 'No key and no trial. The network, the filters and the protections work; new versions of HibraOS wait.'],
           ['Trial', '30 days, once for each firewall. Everything works, new versions as well.'],
           ['Licensed', 'Until the date on the page.'],
           ['Ended', 'The firewall goes on filtering and routing as before. Only new versions wait for a licence.']]],
       ['h', 'Add a licence'],
       ['p', 'A licence comes from your HibraOS partner and looks like a key. Add it in one of two places. Your firewall’s own key does not change.'],
       ['steps', [
           ['On the firewall', 'System > Licence, under Add a licence. It takes effect at once.'],
           ['Or in the portal', 'Licences > Add a licence, and choose the key it is for. The firewall sees it at its daily check, or when you press Check now on it.']]],
       ['p', 'A licence is used once. Adding one before the last has ended loses no days: the new time is added at the end.'],
       ['h', 'The daily check'],
       ['p', 'Once a day the firewall asks HibraOS whether its licence still stands. If it gets no answer, the licence it holds goes on until its end date. To turn the check off, open System > Licence > Privacy.']),
    ch('Your fw.hibraos.com name', 'A name for your firewall, for firewalls with a licence.',
       ['steps', [
           ['Open System > Licence > Privacy', 'Tick Give this firewall a public name and press Save.'],
           ['Read the name on the same page', 'It ends in fw.hibraos.com and points at the public address of your firewall.']]],
       ['term', '> run licence public-name on\n> show licence'],
       ['p', 'The name follows your address at each daily check. With the daily check off it stays on the last address sent.'],
       ['note', 'Anyone can look the name up. It opens nothing by itself: System > General > Admin access decides who may reach the web interface.']),
    ch('If something goes wrong', 'What the page says, and what to do.',
       ['table', ['You see', 'What to do'], [
           ['The e-mail with the code could not be sent', 'Try again later. The firewall works meanwhile.'],
           ['The letter could not be sent', 'Register again later under System > Licence. The firewall works meanwhile.'],
           ['This is not the code for this firewall', 'Scan the QR code on this firewall again, and type what the phone shows after that.'],
           ['The code is wrong or no longer works', 'Check the newest e-mail: each new request makes a new code. After 15 minutes or five tries, start again.'],
           ['This firewall is registered to another account', 'It was registered before, by someone else. HibraOS support can move it.'],
           ['This licence key is not known', 'Check it letter by letter. A key has no letter I or O and no digit 0 or 1.'],
           ['This licence is in use on another firewall', 'A key works on one firewall at a time. Take a key of its own for this one in the portal.'],
           ['The licence server could not be reached', 'Check that the firewall has internet, then try again.'],
           ['Offline mode is on', 'System > General > Privacy. Nothing is sent while it is on.']]],
       ['h', 'After installing afresh'],
       ['p', 'Register again with the same e-mail address, or enter the same key. The same machine gets its own key back, with the time left on it.']),
]
