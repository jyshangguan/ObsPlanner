# ObsPlanner

ObsPlanner is a small Streamlit application for planning astronomical
observations. Search for a target with NED or SIMBAD, or enter coordinates, choose an
observatory and date, and inspect the target's altitude, airmass, and useful
observing windows.

The bundled catalog includes Paranal, La Silla, Palomar, Las Campanas, and
other major observing sites around the world.

## Download

The source version is **ObsPlanner 0.2.5**, which fixes NED name resolution
by using its ObjectLookup API, and retains Enter-to-search and improved
update checking.

[Download the latest published ObsPlanner release for macOS (Apple Silicon, ZIP)](https://github.com/jyshangguan/ObsPlanner/releases/latest)

The macOS application is self-contained: Conda, Python, and the source
repository are not required. Extract the ZIP, move `ObsPlanner.app` to
`Applications`, and open it. This build requires an Apple Silicon Mac and
macOS 12 or newer.

The initial release is not notarized. If macOS blocks the first launch,
Control-click `ObsPlanner.app`, choose **Open**, and confirm that you want to
run it.

## Features

- Target-name resolution with NED (default) or SIMBAD; press Enter or click the
  search button to look up coordinates
- SIMBAD automatic fallback to the Harvard
  CfA mirror (https://simbad.cfa.harvard.edu/) when the primary CDS
  server is unreachable or too slow
- Sexagesimal or decimal manual coordinates
- Persistent target list with individual entry, CSV import, tags, and removal
- Combined multi-target plot with per-target colors and tag-based color grouping
- Time-selectable local sky plot with color-matched markers and labels for every target
- Separate-panel mode using the full single-target presentation
- Fifteen built-in observatory locations with local time-zone support
- Live Palomar and UTC clocks plus up to three selectable remote-observer clocks
- Adjustable maximum-airmass and Moon-separation constraints
- Five-minute sampling of the astronomical night
- Rise, transit, set, altitude, airmass, and observing-window summaries
- Target, Moon, and Sun curves on the same airmass axis, plus civil, nautical,
  astronomical twilight, and night shading
- Moon altitude shown as a light-yellow dashed curve and Sun altitude as a
  thick red dashed curve; both can be selected like target curves
- Observing date and midpoint Moon illuminated fraction in the plot title
- Observatory in the plot title and target name in the curve legend
- Settings toggle for showing or hiding the Moon and Sun curves
- Sun-altitude legend entry only when the daytime span is also shown,
  since night-only windows never bring the Sun into the airmass range
- Solid target curve where the Moon-separation constraint passes and dashed
  target curve where it fails
- Compact observing details inside the plot and line legend outside its right
  axis, keeping the chart visible without page scrolling
- Selectable local-time, UTC, or apparent local sidereal time (LST) plot axis
- In-app self-update: check GitHub releases from Settings and upgrade the
  macOS app in place, with digest-verified downloads and a rollback backup

## Install

ObsPlanner requires Python 3.11 or newer.

The development environment is named `observations`:

```bash
conda create -n observations python=3.12 pip
conda activate observations
python -m pip install -e ".[test]"
```

Or use a standard virtual environment:

```bash
git clone <repository-url>
cd ObsPlanner
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[test]"
```

Alternatively, install the runtime packages with:

```bash
python -m pip install -r requirements.txt
```

## Run

From the repository root:

```bash
streamlit run app.py
```

The app opens in a browser. Try resolving `NGC 3783`, or select manual
coordinates and enter:

```text
RA:  11:39:01
Dec: -37:44:20
```

Right ascension is interpreted as hours in sexagesimal mode; declination is in
degrees. Decimal mode interprets both fields as degrees.

Select **NED** (default, for extragalactic objects) or **SIMBAD** (including
stars), enter a target name, and press Enter or click the search button.
NED searches use its dedicated ObjectLookup JSON API, supporting compact
names such as `NGC3783` as well as `NGC 3783`.
The search fills the coordinates; click **Add target** to include it in the
observing list. Manual coordinate entry remains available without a search.

SIMBAD name resolution queries the primary server in Strasbourg first. If it
is unreachable (or answers too slowly), ObsPlanner automatically retries
against the Harvard CfA mirror at https://simbad.cfa.harvard.edu/ and keeps
using whichever mirror answered. Mirror switching needs
`astroquery >= 0.4.8`.

### CSV target catalogs

Upload a CSV containing the required `name`, `ra`, and `dec` columns. Optional
`tag`, `exptime`, and `note` columns add observing metadata during import:

```csv
name,ra,dec,tag,exptime,note
NGC 3783,11:39:01,-37:44:20,AGN,2 x 600s,Primary target
PDS 456,262.0825,-14.9322,AGN,1200s,Backup
```

RA values containing colons or hour-angle letters are interpreted as
sexagesimal hours. Numeric RA values are interpreted as decimal degrees.
Target names must be unique.

Hover over a target name in the sidebar to see its tag. Target names are shown
in their plot color. Click the menu button beside **Current targets** to open
the full-page target settings, where names, coordinates, tags, exposure times,
notes, and colors can be edited. Tagged targets share one color automatically;
untagged targets retain independent colors. The **Display** section can hide
selected tag groups from the calculations and plots without removing their
targets; all groups are shown by default. In
**Separate panels** mode, every target is rendered with the complete
single-target chart.

## macOS desktop development

ObsPlanner includes a cross-platform desktop launcher that runs Streamlit on a
private loopback port and displays it in a native pywebview window.

Install the desktop dependencies in the development environment:

```bash
conda activate observations
python -m pip install -e ".[test,desktop]"
```

Run the native development window:

```bash
obsplanner-desktop
```

For a server-lifecycle smoke test without opening a window:

```bash
obsplanner-desktop --server-only
```

The URL printed by the server-only command is bound to `127.0.0.1` and changes
on every launch. Closing the native window terminates the embedded Streamlit
server.

### Build the macOS app

On an Apple Silicon Mac:

```bash
conda activate observations
./packaging/macos/build_macos.sh
```

The application bundle is written to:

```text
dist/ObsPlanner.app
```

It can be launched from Finder or with:

```bash
open dist/ObsPlanner.app
```

To apply an ad-hoc signature for local testing:

```bash
OBSPLANNER_ADHOC_SIGN=1 ./packaging/macos/build_macos.sh
```

The v0.2.3 ZIP release uses the locally signed build and is not Apple-notarized.
A future warning-free public distribution should use a Developer ID
Application certificate, Apple notarization, and a stapled ticket. Signing
credentials must remain in the developer keychain or CI secrets and must not
be committed.

Desktop logs are written under the platform's normal user log directory. On
macOS this is:

```text
~/Library/Logs/ObsPlanner/
```

The launcher and path logic are shared across platforms. Linux and Windows will
use platform-specific packaging configurations in later releases.

### Self-update

The macOS app can upgrade itself from the project's GitHub releases. Open
**Settings → Check for updates**; when a newer release exists, the app shows
its notes and downloads the release ZIP with a SHA-256 digest check, then
restarts into the new version. The previous bundle is kept beside the app as
`ObsPlanner.app.old-*` for one launch, so a failed swap rolls back to the
running version. Self-update requires the app to run from an `.app` bundle
and is hidden in source checkouts.

To publish a release, create its checksum manifest alongside the built ZIP:

```bash
python packaging/macos/create_update_manifest.py dist/ObsPlanner-X.Y.Z-macOS-arm64.zip
```

Push the tag `vX.Y.Z`, attach both the ZIP and `obsplanner-update.json`,
and publish it as the latest release. The updater checks the public manifest
first to avoid GitHub's REST API rate limits; older releases without a manifest
are checked via the API, with a manual download link on failure.
The download cache lives in the user's cache directory
(`~/Library/Caches/ObsPlanner/updates` on macOS).

## Time and constraints

The selected date denotes the observing night beginning on that local calendar
date. Astronomy calculations use UTC internally, while results are displayed
in the selected observatory's local IANA time zone and in UTC.

A time is marked observable when all of the following are true:

- the Sun is below −18 degrees;
- the target is above the horizon;
- target airmass is below the selected maximum; and
- target–Moon separation is above the selected minimum.

Window boundaries have five-minute precision. At high-latitude sites and dates
where astronomical twilight is undefined, ObsPlanner falls back to 18:00–06:00
local time and still applies the Sun-altitude constraint.

## Test

```bash
pytest
```

External NED or SIMBAD access is not required by the tests.

## Notes

ObsPlanner is an observation-planning aid. Verify visibility, weather,
instrument limits, and facility-specific requirements with the observatory
before executing an observation.

See [PROJECT_SPEC.md](PROJECT_SPEC.md) for the intended scope and future
extensions.
