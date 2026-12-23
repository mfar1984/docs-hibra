"""How to keep the logs for years. Every fact is from the code: internal/outstore,
internal/logarchive, internal/syslogfwd and their pages."""
from activation import ch

ARCHIVE = ch('Keep your logs', 'For years, on a storage of your own, locked so that only you can read them.',
    ['p', 'Two things do this: an outside storage, which is part of HibraOS, and the plugin Log archive. The plugin can be tried for 30 days; after that your partner turns it on.'],
    ['h', 'Connect a storage'],
    ['steps', [
        ['Open System > Outside storage', 'Choose a server of yours over SFTP, cloud storage in the S3 style, or a WebDAV folder.'],
        ['Fill in the place and the account', 'For SFTP the page shows a line to add once to the file .ssh/authorized_keys of the account. A password works too.'],
        ['Press Try it', 'The firewall writes a file there, reads it back and deletes it. A new SFTP server first shows its key: compare it with what the server’s administrator sees.'],
        ['Press Use this storage, then apply', 'The firewall uses it once the change is applied.']]],
    ['h', 'Install the plugin'],
    ['steps', [
        ['Open System > Plugins', 'Press Install beside Log archive. It needs 640 MB of free memory and 4 GB of free disk.'],
        ['Open Plugins > Log archive', 'Choose a passphrase of at least 12 characters.'],
        ['Write the passphrase down', 'Keep it somewhere other than the firewall. If the firewall and the passphrase are both lost, nobody can open the archives.']]],
    ['p', 'From then on, each day’s logs are compressed, locked, signed and sent after the day is over. Once a day the firewall looks whether everything it sent is still there.'],
    ['h', 'Look something up'],
    ['p', 'On the page, fill in the sentence: the words, the logs, the day and the time. A day that is not on the firewall is fetched first and stays for 7 days. Only an account that may change accounts can read the lines, because they show what every person opened.'],
    ['term', '> show archive\n> run archive back 2026-12-14\n> show archive-lines 2026-12-14 log dns from 09:00 to 17:30 text files.example.net'],
    ['h', 'What the colours say'],
    ['table', ['A day is', 'What it means'], [
        ['Green', 'It is in your storage.'],
        ['Amber', 'It waits on the firewall. Sending is tried again every 15 minutes.'],
        ['Red', 'Your storage no longer has it, or has something else than what was sent.'],
        ['Grey', 'It was deleted on the firewall before it could be sent, because too much was waiting.']]],
    ['h', 'Send the logs to a SIEM as well'],
    ['p', 'Services > Syslog forwarding sends lines as they are written, in CEF if you choose it. Microsoft Sentinel takes CEF through a Linux machine with Microsoft’s agent. The DNS log and the web log can be sent too; choose them under Logs to send.'])
