# Quran Plugin for Omarchy

<p align="center">
  <img src="assets/preview_surahs.png" alt="Quran Plugin UI" width="380" />
</p>

An elegant, feature-rich Quran recitation player and reader companion for the Omarchy Linux desktop environment. Listen to recitations from world-renowned Qaris, track your reading position across Surahs, Ayahs, Juzs, and Pages, bookmark your progress with instant one-click **Pick Up**, and explore rich Quranic resources with Quran.com integration.

---

## Bookmark translations

Picking up a saved ayah opens its study view and plays the recording. The widget asks quran.idiaz.io/mcp for all available translations. Click the translation name to cycle through editions. Your preference is saved locally. Tafseer-e-Namoona English is selected initially when available. The Namoona reader credits Abdullah Yusuf Ali for its primary English verse text. The English commentary by Ayatollah Naser Makarem Shirazi opens separately below the verse. The client supports both the original bilingual MCP response and separate language fields. The Arabic source credit identifies the original text supplied by the server.

## Integrated study in 1.5

Ask and the integrated study views use [quran.idiaz.io/mcp](https://quran.idiaz.io/mcp). The client retrieves the server’s grounding token before requesting translation and commentary. It displays the returned Arabic verbatim with the IndoPak typeface. Tap a study heading to expand it.

| Try | Result |
| --- | --- |
| `Tafsir 2:255` | Separate Al-Kauthar and Tafseer-e-Namoona sources |
| `Urdu 2:45` | Available Jawadi, Anwar-ul-Najaf, Balagh and Namoona translations |
| `Words 2:45` | Grammar, roots and lemmas. Select a word to see related verses. |
| `Word 2 in 2:45` | Word details and concordance links |
| `Page 2:45` | Other verses on the same page |
| `Juz 30` | The opening verse for that division |

Topic results load commentary for the first match. Use any result’s buttons to study another match. Generated summaries use labeled excerpts and can make mistakes. Check the original commentary. During full-surah playback the current ayah is estimated. An individual ayah recording has an exact reference.

## Ask and play

Install Python 3 alongside mpv. In the Surahs tab enter a question, topic, or verse and press **Ask / Play**. For example, try `What does the Quran say about patience?` or `2:255`. The widget shows source passages and their English translations from [Quran MCP](https://quran.idiaz.io/). The results are retrieved passages. No separate language model is required on Linux. For an optional cited summary, set `QURAN_OLLAMA_MODEL` in the shell environment to an installed local Ollama model name and restart Omarchy Shell. This sends your question and retrieved translations to the local Ollama server on port 11434. Unavailable models or references outside the result set fall back to the original passages. The standalone quranctl CLI retains its original provider.

* `Play Surah Yaseen` plays the selected full-surah reciter.
* `Play Al Baqarah ayat 255`, `play verse 5 of Yaseen`, and `play 2:255` play an individual Mishary Alafasi recording. Tapping an answer or a saved ayah without a timestamp does the same. Time-based bookmarks still open the original recording.
* Use **Bookmarks → Sync** to pull saved ayahs after browser sign-in. Imported bookmarks are local copies. Editing one does not change your Quran.com account.

Submitted topics go to quran.idiaz.io/mcp. The widget sends verse, word, and navigation lookups to that same MCP server. Individual Alafasi recordings come from verses.quran.com. The widget caches them under `$XDG_CACHE_HOME/szaidi.quran` (default `~/.cache/szaidi.quran`). It downloads the checksum-verified [QuranWBW IndoPak font](https://github.com/quran/quran.com-frontend-next/tree/master/public/fonts/quran/hafs/nastaleeq/indopak) there on first use. Remove that cache when uninstalling if desired. The application does not send Quran.com credentials to MCP.

## Playback controls

Use −15s and +15s to replay or skip a passage in a seekable recording. Below the transport controls, click the speed to cycle through 1×, 1.25×, 1.5× and 0.75×. Click **Sleep** to set 15, 30, 45 or 60 minutes. One more click cancels it. The timer uses elapsed wall time, including pauses, and pauses playback without clearing your position. Both settings last for the current service session. The timer runs even when the popup is closed.

The QML release continues to use the unchanged, checksum-pinned v1.2.0 Go binaries.

## Highlights & New Features

* **Spacious & Modern UI**: Roomy 440px layout designed to integrate seamlessly with Omarchy's system theme and typography.
* **Monochrome Closed Mushaf Icon**: Uniform, clean icon matching the system bar theme.
* **Reader Location Tracker ("Where The Reader Is")**: Live indicator computing current Surah, estimated Ayah, Juz, Hizb, Page number in the Madinah Mushaf, and progress percentage.
* **Reading Bookmarks, Quran.com Cloud Sync & Context Preview**: Save bookmarks with timestamp and ayah position, sync your cloud bookmarks and reading sessions from Quran.com (via OAuth2 PKCE or browser sign-in bridge), and preview Uthmani Arabic script and English translation right on each bookmark card.
* **Ask / Play** searches the Quran MCP for source passages and plays individual ayahs.
* **Verse study** uses the integrated Quran MCP reader.
* **Quick Jump by Juz, Page, or Hizb**: One-click navigation pills and CLI/IPC commands to jump directly to any Juz (1–30), Madinah Mushaf Page (1–604), or Hizb (1–60).
* **Explore** opens MCP study sections inside the widget and keeps external Quran.com reading links separate.
* **Model Context Protocol (MCP) Server**: Built-in Python MCP server (`mcp/server.py`) plus native Go Streamable HTTP client (`cmd/quranctl/mcp.go`) connected to Quran Foundation's `https://mcp.quran.ai`.
* **Instant Streaming & Offline Audio**: Fast byte-range streaming via a hardened loopback Go audio proxy (`quranproxyd`) with deep media validation and background full-mushaf caching.
* **Multilingual, Forgiving Search**: Instant ranked search across 114 Surahs and 240+ reciters. Spelling, diacritics, hyphens and the "Al-" article don't matter: `yaseen`, `ya sin`, `يس`, `36`, `surah 36`, `36:5` and `page 440` all find Ya-Sin; `juz 30` lists every surah in the juz; `the cow`, `kahf` or `rahman` work too. Reciters match on English or Arabic names with words in any order (`alafasy mishary`). Submit a topic with Ask / Play to look up matching passages.

## Command Line

The widget and the service both answer `omarchy-shell` IPC calls:

```sh
omarchy-shell quran-ui open                 # open the player popup
omarchy-shell quran-ui openTab reciter      # surah | reciter | bookmarks | qurancom
omarchy-shell quran-ui search "juz 30"      # open on the surah tab with a query filled in
omarchy-shell quran-ui search "patience"    # returns passages from quran.idiaz.io
omarchy-shell quran status                  # playback state as JSON
omarchy-shell quran playSurah ar.alafasy 36 # play a surah by reciter id and number
```

Inside the popup, `j`/`k` move through the visible list, `Enter` plays the
highlighted surah or selects the reciter, and `Esc` closes it.

## Dependencies

* `mpv` (runtime; the player).
* `mpv-mpris` (recommended for system media control).
* `file` (runtime, used by the media validator; falls back gracefully if
  missing).
* `ffprobe` (optional; deep validation when present).
* Go 1.22+ — **only** if you use `install.sh --build` instead of downloading
  prebuilt binaries.

## Install

```sh
omarchy plugin add https://github.com/szaidi-code/quran-plugin.git --enable
```

On first launch, the plugin automatically runs `install.sh` to install the audio
engine into `~/.local/bin` and start the local streaming daemon. `install.sh`
downloads the archive for a pinned, immutable release tag and verifies it
against SHA-256 digests committed in this repository (`checksums/<tag>.sha256`)
before extracting it; installation fails closed if those digests are missing or
do not match.

You can also run the installer manually at any time:

```sh
./install.sh
```

**Optional**: compile locally instead of downloading:

```sh
./install.sh --build
```

## Uninstall

To completely remove the szaidi.quran engine and its local data:

```sh
./uninstall.sh
```

If you installed the engine with a custom prefix, pass the same prefix when
uninstalling:

```sh
./uninstall.sh --prefix "$HOME/.local/share/bin"
```

The uninstall script removes the installed `quranproxyd` and `quranctl`
binaries along with szaidi.quran's downloaded audio, cache, and settings.

The plugin installs entirely within your own user account; elevated
privileges are never requested or used.

After uninstalling, restart your Omarchy shell or disable/remove the plugin
to unload the running engine.

## Build from source

```sh
make build          # dev build into ./bin (unstripped)
make install        # installs ./bin binaries into ~/.local/bin
make prebuilt       # static, stripped binaries for amd64 + arm64
make dist           # tar.gz + SHA-256 archives per arch (for releases)
make test           # Go unit tests
```

The Go module has **zero external dependencies** (`go.mod` has no `require`
block), so builds work offline.

Release archives are built and attested via GitHub Actions on version tags.
See [`.github/workflows/release.yml`](.github/workflows/release.yml).

### Verifying a download

`install.sh` performs both checks below automatically, refusing to install on
any mismatch. To verify by hand:

```sh
# 1. Digest committed in this tree (the fail-closed gate)
sha256sum -c <(grep linux-amd64.tar.gz checksums/v1.1.2.sha256)

# 2. GitHub build provenance, bound to this repository
gh attestation verify linux-amd64.tar.gz --repo szaidi-code/quran-plugin
```

The digests live in the source tree rather than inside the release archive, so
they are not supplied by the artifact being verified.

## Security

This plugin was written with the security model of the Omarchy shell in mind
(plugins run as unsandboxed code, so they are only as safe as their code):

* The proxy binds **127.0.0.1 only**, and every request requires a per-run
  32-hex token shared via a 0600 handoff file in a 0700 runtime dir.
* Origin URLs are built **only** from the validated reciter catalog and
  validated through a strict allowlist — no arbitrary URLs, no redirects
  followed, DNS is pinned to the allowlisted host.
* The daemon **never writes `quran.json`**; it reads the catalog and signals
  progress over stdout events. There is exactly one writer for your state file.
* Media is validated (size cap, MIME, ffprobe) before a file is accepted as a
  permanent download; downloads stage through unique temp files and atomic
  renames.
* No elevated privileges, no install hooks, no writes outside your own
  state/cache/runtime dirs.
* Release archives are pinned to an immutable tag, downloaded within strict
  producer-side size and timeout bounds, and verified against digests committed
  in this tree before extraction; the installer fails closed when integrity
  metadata is missing, mismatched, or oversized.

## Usage

* Left-click the bar icon to open the popup and select a surah to play.
* Right/middle-click toggles play/pause; scroll wheel moves prev/next surah.

### CLI (`quranctl`)

```sh
quranctl search "patience in hardship"
quranctl ayah 2:255 --with-tafsir
quranctl navigate --juz 30
quranctl navigate --page 293
quranctl navigate --hizb 15
quranctl sync --login-browser
quranctl sync --pull
```

### IPC

The service registers as the `quran` IPC target:

```sh
omarchy-shell quran status
omarchy-shell quran playSurah <reciter> <surah>
omarchy-shell quran search "<query-or-verse-key>"
omarchy-shell quran navigateJuz <1-30>
omarchy-shell quran navigatePage <1-604>
omarchy-shell quran syncBookmarks
omarchy-shell quran download <reciter> [surah]
omarchy-shell quran cacheInfo
omarchy-shell quran clearCache
```

## Special Thanks

Special thanks to **AksharP5/omarchy-radio-atlas** for showing how to approach
Omarchy plugin integration and serving as a useful reference while building
szaidi.quran.

## License

MIT — see [LICENSE](LICENSE).

---

*This repo used to be a self-contained shell plugin; it is now a single
repository hosting both the plugin and its Go audio engine. See
[docs/PLAN.md](docs/PLAN.md) for the design history.*
