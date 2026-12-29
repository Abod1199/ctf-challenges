# Moonlight: hints

Open one hint at a time.

<details><summary>Hint 1</summary>

Check the metadata first (exiftool / PIL .info). You will find a flag - but is it the real one? Note the odd "Author" field.

</details>

<details><summary>Hint 2</summary>

The real data is hidden in the pixels, not the metadata. Look at the least significant bit (LSB) of the RED channel. Tools: zsteg, stegsolve, or a short Python script. The first 16 bits store the payload length.

</details>

<details><summary>Hint 3</summary>

What you extract is not text - it is iv + ciphertext (AES-256-CBC). You need a key.

</details>

<details><summary>Hint 4</summary>

The "Author" field reads vaultcorp-????-moonlight. The ???? is the image's own dimensions: WIDTHxHEIGHT (e.g. 320x240). Build the full passphrase, key = SHA-256(passphrase), then AES-256-CBC decrypt with the extracted iv.

</details>
