[![checksumchecker](https://snapcraft.io/checksumchecker/badge.svg)](https://snapcraft.io/checksumchecker) [![🧪 Snap Builds](https://github.com/kz6fittycent/checksum_checker/actions/workflows/snap-builds.yml/badge.svg)](https://github.com/kz6fittycent/checksum_checker/actions/workflows/snap-builds.yml)

# Checksum Checker

A simple desktop app for Linux that generates file checksums and checks a file against a checksum you already have (for example, the SHA-256 listed next to a download).

![Verifying a file](store/screenshots/2-verify-ok.png)

## Features

- **Generate** a checksum for any file.
- **Verify** a file against an expected checksum, with a clear green match or red mismatch (showing both values).
- 18 algorithms: SHA-256, SHA-512, SHA-1, SHA-224, SHA-384, SHA-512/224, SHA-512/256, SHA3-224/256/384/512, SHAKE-128/256, BLAKE2b, BLAKE2s, MD5, MD5-SHA1 and SM3.
- Pick a file with the file browser or paste a path.
- Follows your desktop's light or dark style, and switches along with it.

## Install

### Snap (recommended)

```bash
sudo snap install checksumchecker
```

To check files on USB drives or other mounted disks, also run:

```bash
sudo snap connect checksumchecker:removable-media
```

New builds go to the `candidate` channel first and reach `stable` once tested. To help test them: `sudo snap refresh checksumchecker --channel candidate`.

### .deb (Ubuntu and Debian)

1. Download the `.deb` from the [latest release](https://github.com/kz6fittycent/checksum_checker/releases/latest).
2. Install it (apt pulls in PyQt6 for you):

   ```bash
   sudo apt install ./checksumchecker_*_all.deb
   ```

   Each stable snap release gets a matching `.deb` on the releases page. It needs a distro with `python3-pyqt6` (Ubuntu 24.04 or newer, Debian 12 or newer).

3. Start "Checksum Checker" from your app menu, or run `checksum_checker`.

### From source

```bash
git clone https://github.com/kz6fittycent/checksum_checker.git
cd checksum_checker/scripts
pip install -r requirements.txt
python3 checksum_checker
```

## Usage

1. Choose a file with **Browse**, or type its path.
2. Pick an algorithm.
3. Click **Generate Checksum** to compute it, or paste the checksum you expect and click **Verify Checksum**.
4. **Check Another File** clears the form.

| Generate | Mismatch |
| --- | --- |
| ![Generate](store/screenshots/1-generate.png) | ![Mismatch](store/screenshots/3-verify-fail.png) |

## Issues

Bugs and ideas: [GitHub issues](https://github.com/kz6fittycent/checksum_checker/issues).

## Credits

This started as an experiment with [Grok 3](https://grok.com/) that went quite well. Grok also helped with the `.deb`.

## License

[MIT](LICENSE)
