# Huayuqi · Codex Desktop Pet

A pink-haired pixel companion in a sailor outfit. Huayuqi types while you work, waves, jumps and follows your gaze in compatible desktop clients.

![Huayuqi motion preview](preview.gif)

[Download the desktop ZIP](https://github.com/BerryUIKI/Huayuqi-Pet-Releases/releases/latest/download/huayuqi-desktop.zip) · [Website](https://berryuiki.com/en/creations/pets/huayuqi/) · [Release history](https://github.com/BerryUIKI/Huayuqi-Pet-Releases/releases)

## Install on macOS or Windows

1. Extract the ZIP. Open the extracted folder and locate `pets/huayuqi`.
2. Copy the entire `huayuqi` folder into the directory below. Create the parent directory if needed. If you already have a folder with this name, back it up first.
   - macOS: in Finder, press Command + Shift + G and enter `~/.codex/pets/`.
   - Windows: in File Explorer, enter `%USERPROFILE%\.codex\pets\`.
   - Custom configuration: use the `pets` folder inside your `CODEX_HOME`.
3. In a compatible desktop app, open Settings → Pets, refresh and choose Huayuqi (displayed in Chinese).

Alternatively, from the extracted directory run `python3 install.py` on macOS or `py -3 install.py` on Windows with Python 3 installed. The installer checks both runtime files and refuses to overwrite an existing pet.

To ask Codex for help, open the extracted folder and paste:

> Review install.py, verify the included SHA256SUMS and install this pet locally. Stop if the destination exists. Tell me how to select it.

## Compatibility

This is a Pets V2 desktop package with nine animation rows and sixteen gaze directions. It requires a client that supports local V2 pets. The 1536 × 2288 WebP is not a ChatGPT web upload. See the [official Pets guide](https://learn.chatgpt.com/docs/pets).

If the pet is missing, check that `pets/huayuqi/pet.json` and `pets/huayuqi/spritesheet.webp` are siblings, without an extra nested directory. Restart the desktop app and refresh. To uninstall, select another pet and remove only the installed `huayuqi` directory.

## Licensing

Only [install.py](install.py) is released under the [MIT license](LICENSE). Huayuqi and all artwork are © BerryUIKI, all rights reserved. [Free personal use terms](ARTWORK.md) apply. This independent project is not affiliated with OpenAI.
