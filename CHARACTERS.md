# Characters

The easiest way: **tell Claude who you want** ("make a gym coach with a beard and a red shirt"). It runs everything
below for you. This page is for when you're curious, or want to use your own Roblox clothes.

**33 characters come ready to use.** See them all in `assets/cast_lineup.jpg`, or list them:

```
python make_video.py cast
```

Their clothes are our own designs, drawn by code: change colours and patterns in `tools/house_style.py`, then run
`python tools/house_style.py <name>` (this works without Roblox installed). Hair and hat shapes are still Roblox
catalog items, in our own colours.

## Way 1: Mix and match (easiest, no account, works offline)

Take a character and swap their shirt, pants, hair or skin with pieces from other characters:

```
python new_character.py coach --like hank --shirt-from principal_stone --hair-from old_walt --skin brown --height 1.15
```

| option | what it does |
|---|---|
| `--like toby` | start from Toby |
| `--shirt-from sunny` | wear Sunny's shirt |
| `--pants-from hank` | wear Hank's pants |
| `--hair-from poppy` | Poppy's hair (and hats) |
| `--bald` | no hair or hat |
| `--skin tan` | light, fair, tan, brown, dark, yellow (classic Roblox), green, blue, or a colour like `#E0AC86` |
| `--height 1.15` | 1.0 = kid, 1.1-1.2 = grown-up |
| `--role "the coach"` | a note about who they are |

Then see them: `python tools/cast_picture.py coach` (saves `cast_lineup.png`).

> Making characters needs **Roblox installed** on your computer (free from roblox.com/download), because the body
> shapes come from it. Making videos with the existing characters doesn't need it.

## Way 2: Your own clothing picture

If you have a Roblox shirt or pants template image (a .png, 585x559 pixels; you can draw your own):

```
python new_character.py sam --like toby --shirt my_shirt.png --pants my_pants.png
```

## Way 3: Use any Roblox item (needs a free Roblox API key)

Roblox only lets programs download clothing with a key. An **API key** is Roblox's official, safe way: it is NOT
your password, it can only do what you allow, and you can delete it any time.

> **Never give anyone your password or your browser "cookie" (.ROBLOSECURITY).** Anyone who asks for those, or a
> tool that needs them, can steal your account. This project never asks for them.

**Make the key (about 3 minutes):**

1. Go to **https://create.roblox.com/dashboard/credentials** and sign in to Roblox.
2. Click **Create API Key**.
3. Name it `town-story-engine`.
4. Under **Access Permissions**, open **Select API System**, pick **legacy-asset**, click **Add API System**, then
   in **Select Operations** tick **manage**.
5. Under **Security**, in **Accepted IP Addresses**, add `0.0.0.0/0` (means "from any computer"; or your own IP
   if you know it).
6. Pick an expiration date if you like, then click **Save & Generate Key**.
7. Click **Copy Key to Clipboard**. (You only see it once.)
8. Open the file **`keys.env`** in this folder (with Notepad), paste it after `ROBLOX_API_KEY=` so the line looks
   like `ROBLOX_API_KEY=abc123...`, and save. **Don't paste it into a chat.**

It must be a key on **your own** account (keys made for a group don't work for this).

**Use it:** the catalog id is the number in an item's web address: roblox.com/catalog/**6456894334**/Cool-Shirt

```
python new_character.py sam --like toby --shirt 6456894334 --pants 6460587931 --hair 119537025570923
python new_character.py sam --copy-user SomeRobloxName      # copies what that account is wearing
```

**If it says "refused the API key":** check step 4 (legacy-asset, manage) and step 5 (IP addresses), and that the
key hasn't expired. Delete the key at the same page any time to turn it off.

## Where characters live

- `avatars_classic/<name>.json`: the recipe (skin colours, shirt, pants, accessories).
- `assets/avatars_classic/<name>/`: the built character the renderer uses.
- `assets/cache/`: downloaded Roblox files (everything the bundled characters need is already here).
