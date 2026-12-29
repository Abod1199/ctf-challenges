# Write-up: Can You Get It?

## 1. Check what the file really is

The name ends in `.png`, but an extension is only a label. The first bytes of a file identify its format: a PNG starts with `89 50 4E 47`, while a JPEG starts with `FF D8 FF`.

```bash
file panda.png
# panda.png: JPEG image data ...
```

This matters because it decides which tools apply. PNG tools such as `zsteg` do not work on a JPEG, but `steghide` supports JPEG.

## 2. Extract the hidden file

JPEG stores an image as frequency values called DCT coefficients. `steghide` hides data by making small changes to those values, so the picture looks the same to the eye. It encrypts the hidden data with a passphrase, but an empty passphrase is allowed, so that is always worth trying first.

```bash
steghide extract -sf panda.png -p ""
cat secret.txt
```

## Flag

`flag{hidden_in_metadata}`

The wording of the flag is a small red herring: the data is in the image content itself, so `exiftool` and other metadata tools will not show it.
