"""The AI assistant. Every fact is from the code: internal/assist, internal/api/assistant.go,
internal/config/ai.go and the page System > AI assistant."""
from activation import ch

ASSISTANT = ch('Ask the AI assistant', 'Ask about your firewall in plain words, show it a picture or a log, and let it prepare changes that you apply.',
    ['p', 'The assistant is off until you turn it on. It uses an AI service of your choice, with a key of your own, and nothing is sent unless someone asks.'],
    ['h', 'Set up a service'],
    ['steps', [
        ['Open System > AI assistant and go to Settings', 'Three services are listed: OpenAI, Claude and a server of your own. Press one to open it.'],
        ['Enter the API key', 'You make it at the service. It is paid for there, apart from a ChatGPT or Claude subscription. The firewall never shows it again.'],
        ['Choose a model', 'The table shows what each one is good for and what a million tokens cost. Another model takes any name, with prices you enter.'],
        ['Press Check the key', 'It asks the service whether the key and the model are right, and costs nothing.'],
        ['Press Use this, turn Assistant on, then Save and apply', 'Each service keeps its own key, so you can change over at any time.']]],
    ['table', ['Service', 'Good to know'], [
        ['OpenAI', 'It is asked not to store the conversation. It may still keep it for a time to look for misuse: see its terms.'],
        ['Claude', 'Opus and Fable answer only when 30 days of data retention is on in your account at Anthropic. With Haiku a very long conversation, above 100,000 tokens, costs five times as much; the firewall counts that.'],
        ['A server of your own', 'Any server that speaks the OpenAI form, such as Ollama, LM Studio or vLLM. Nothing leaves your network. The model must be able to use tools, and to see pictures if you attach any.']]],
    ['h', 'Ask'],
    ['p', 'Write as you would to a colleague, in your own language. Enter sends the question, Shift and Enter begins a new line. Under each answer stand what it looked at and what it cost.'],
    ['p', 'The list under the box chooses which service answers. Another service begins a new conversation.'],
    ['h', 'Show it a picture, a log or a zip'],
    ['p', 'Paste a picture with Ctrl+V, drop files on the page, or press Attach. Ask what an error on a screenshot means, or what stands out in a log.'],
    ['table', ['What', 'How it is used'], [
        ['Pictures', 'PNG, JPEG, GIF or WebP. A picture is sent as it is: names and addresses in it are not hidden. Up to 10 in a conversation.'],
        ['Texts', 'Logs, settings files, CSV and the like, up to 4 MB of text. The assistant searches them on the firewall and gets only the parts it asks for. Passwords and keys are taken out first.'],
        ['Archives', 'The texts and pictures in a zip are read. What cannot be read is left out, and the firewall says how many.']]],
    ['p', 'A question takes 10 files of up to 20 MB each. They are kept in memory only, and are gone when the conversation ends.'],
    ['h', 'Let it prepare changes'],
    ['steps', [
        ['Say what you want', 'For example: block adult sites for the children’s devices.'],
        ['Read what it prepared', 'The firewall itself lists each setting, as it is now and as it would be.'],
        ['Press Put in the draft', 'Or No, and nothing is kept.'],
        ['Press Apply changes', 'Until then nothing has changed. What it proposes for a site mesh applies at once, and it says so before you press.']]],
    ['p', 'Read what it proposes. A model can be wrong, and logs and names come from outside and may hold text that tries to steer it. That is why it can never apply anything by itself.'],
    ['h', 'What it can and cannot see'],
    ['table', ['Question', 'Answer'], [
        ['What is hidden before it is sent?', 'Private addresses, the firewall’s own addresses, hardware addresses, and the names of devices and accounts. They become stand-ins and are put back in the answer. You can turn this off.'],
        ['What is not hidden?', 'Addresses on the internet, domains in the DNS log, your descriptions of rules, names that are ordinary words, what you type, and what a picture shows.'],
        ['Does it see passwords and keys?', 'Never those in the settings. In attached texts, what looks like a password or key is taken out. Look at a picture yourself before you send it.'],
        ['What is out of its reach?', 'Accounts and access, the web interface, SSH, VPNs and keys, certificates, updates, notifications, high availability and its own settings. Interfaces, gateways and routes it may read and not change.'],
        ['Who can ask?', 'Whoever may change System, because a question costs money. The assistant sees and prepares only what that person may see and change.']]],
    ['h', 'What it costs'],
    ['p', 'Under Cost you set where it stops for the month, over every service. The firewall counts from the prices in the settings, so keep them as your service states them. Spent a day and Used show where the money went.'],
    ['p', 'Each question is in the audit log, with who asked, what was attached and what it cost. A conversation is forgotten after 12 hours.'],
    ['p', 'Offline mode, under System > General > Privacy, stops the assistant too, unless it uses a server on your own network.'],
    ['h', 'In the command line'],
    ['p', 'Type ai and your question. ai accept takes what it proposed last, ai new begins again, and ai with claude lets another service answer in this session. Files are attached in the web interface.'])
