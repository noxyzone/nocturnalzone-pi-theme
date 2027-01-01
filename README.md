# NocturnalZone — Pi Color Theme

A dark theme for [Pi](https://pi.dev/) based on the NocturnalZone brand palette.

## Installation

### Manual

Copy the theme into your Pi agent themes directory:

```bash
mkdir -p ~/.pi/agent/themes
cp nocturnalzone-dark-v3.json ~/.pi/agent/themes/
```

Then select it in `~/.pi/agent/settings.json`:

```json
{
  "theme": "nocturnalzone-dark-v3"
}
```

Start Pi again to load the theme.

## Uninstalling

Set `theme` in `~/.pi/agent/settings.json` back to a built-in theme, then delete `~/.pi/agent/themes/nocturnalzone-dark-v3.json`. Pi falls back to its default theme when the setting is removed.

## Supported Versions

Pi 1.12.0. The file follows the theme schema at `https://pi.dev/schemas/theme.schema.json` and uses `vars`, `colors` and `export`.

## Palette

| Role            | Variable    | Hex       |
| --------------- | ----------- | --------- |
| Background      | `bg`        | `#000000` |
| Panel           | `panel`     | `#18181d` |
| Outer           | `outer`     | `#0e0e12` |
| Text            | `fg`        | `#b0b4be` |
| Soft Text       | `soft`      | `#a9a9b3` |
| Dim Text        | `dim`       | `#919198` |
| Edge            | `edge`      | `#3a3a3c` |
| Focus           | `focus`     | `#79c0dc` |
| Success         | `success`   | `#3fb085` |
| Error           | `error`     | `#ff7a9e` |
| Warning         | `warning`   | `#d6c95f` |
| Accent          | `magenta`   | `#c47fd4` |
| Selection       | `selection` | `#2c2c2e` |
| User Message BG | `user_blue` | `#003d66` |
| Bash Mode       | `bash_cyan` | `#5bd2e0` |

The full set of variables, including the thinking levels and syntax colors, is in `nocturnalzone-dark-v3.json`.

## Test

The theme is copied from the NocturnalZone dotfiles, which remain the source of truth. To check that the color values still match:

```bash
python3 tests/colors_match_dotfiles.py
```

The script reads the dotfiles checkout from `$NOCTURNALZONE_DOTFILES` (default `~/nocturnalzone/dotfiles`) and compares every value in `vars` and `export` with this file. Exit 0 means they match; exit 2 means the dotfiles checkout was not found.

## License

[MIT](LICENSE)
