# docs.hibra.org

The documentation of HibraOS, as plain pages: no server program and no database.

- `content/` is what the pages say. `cli.json`, `menu.json` and `api.json` come from the firewall's code; do not edit them.
- `static/` is the look, the search and the files copied as they are.
- `build.py` makes `public/`, which is the site.

## After a change to the firewall

Every change to the CLI, the API or the menu, and every new feature, is also made here:

    python build.py --export

It reads the commands and the menu again from `../Firewall`, and stops when a new command has no
topic, a page shows a command that is not there, a menu page is not named, or a link leads nowhere.
Then write what is new in `content/`, build again, commit `public/` with it and push. On the server:

    git pull

The root `.htaccess` there serves `public/`.
