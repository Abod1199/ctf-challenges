# Weak Handshake: hints

Open one hint at a time.

<details><summary>Hint 1</summary>

Open capture.pcap in Wireshark. There are three TCP conversations. One is web traffic (a red herring). Follow the TCP streams on port 7443.

</details>

<details><summary>Hint 2</summary>

There are TWO handshakes to the vault. In the first, the server REJECTS the group and asks for a "LEGACY" one. Which session actually carries the encrypted DATA? Use that group's p, g, A, B.

</details>

<details><summary>Hint 3</summary>

Diffie-Hellman is only as strong as the structure of p-1, not just the size of p. Factor p-1 for the legacy group. What do you notice about the factors?

</details>

<details><summary>Hint 4</summary>

When p-1 has only small prime factors it is "smooth", and the discrete log becomes easy (Pohlig-Hellman). sympy's discrete_log will solve it directly. Then derive the key (SHA-256 of the shared secret) and decrypt the AES.

</details>
