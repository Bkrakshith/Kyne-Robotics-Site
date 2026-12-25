# Kyne Robotics

The website of Kyne Robotics: [kynerobotics.com](https://kynerobotics.com)

Kyne Robotics runs community events for people who build robots: founders, engineers, researchers, students and
enthusiasts. They meet over badminton, padel, a running club and private cinema screenings, in London and
Manchester from 2027. The site explains the events, takes applications to join and signs people up for updates.

## Pages

| Page | File |
|---|---|
| Home | `index.html` |
| Community | `community.html` |
| What we do | `activities.html` |
| Apply to join | `join.html` |
| Contact | `contact.html` |
| Projects | `work.html` |
| Project: Fragrance Castle | `work-fragrance-castle.html` |
| Project: AgiBot G2 pack-off cell | `work-packoff-cell.html` |
| Project: WardZero | `work-wardzero.html` |
| Privacy policy | `privacy.html` |
| Cookie policy | `cookies.html` |
| Your data rights | `your-data.html` |
| Terms of use | `terms.html` |

## Run it locally

The site is plain HTML, CSS and JavaScript, with no build step.

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## How the repository is organised

| Path | Contents |
|---|---|
| `*.html` | One file per page |
| `partials/` | The shared header and footer |
| `assets/css/site.css` | All styles |
| `assets/js/site.js` | Navigation, video playback, the contact form, and the application and updates forms |
| `assets/fonts/` | The typefaces, served from the site itself |
| `assets/img/stickers/` | The stickers |
| `assets/img/community/` | Line drawings of the courts, the running route, the cinema and a network of people |
| `assets/media/` | Images and video clips from the robotics projects |
| `tools/` | Small scripts for maintaining the site |

The header and footer are kept in `partials/` and copied into every page with
`python3 tools/sync_partials.py`. `tools/build_art.py` redraws the line art in `assets/img/community/`,
`tools/build_stickers.py` redraws the stickers and the court lines behind each page heading,
`tools/build_media.sh` rebuilds the web versions of the project media, and `tools/export_copy.py` collects the
text of every page into `docs/COPY.md`.

## Applications and updates

Both forms post to a [Kit](https://kit.com) form. The form ID is in the `data-kit-form` attribute of each form, and
Kit stores each answer in a custom field with the same key as the input's name. Questions that only apply to some
people, such as university or workplace, are shown with `data-show-if`.

## Privacy

The site sets no cookies and has no analytics. Fonts, images and video are served from the site. If you change what
a form collects or where it goes, update `privacy.html` and its date in the same change, along with the
`privacy_notice` value in the forms, which records the version each person saw.

## Credits

The project images and clips are simulation renders: Fragrance Castle (from the project's film renders),
[AgiBot G2 pack-off cell](https://github.com/Bkrakshith/agibot-g2-humanoid-packoff-cell) and
[WardZero](https://github.com/Bkrakshith/wardzero). They show third-party assets, which keep their own licences:

- AgiBot G2 robot model and GenieSimAssets: CC BY-NC-SA 4.0
- AgiBot Genie Sim: MPL 2.0
- Lightwheel SimReady assets: CC BY-NC 4.0
- Shadow Hand E3M5 (MuJoCo Menagerie): Apache 2.0
- Unitree H2 and R1 descriptions: BSD 3-Clause
- Poly Haven and ambientCG textures: CC0
- Fragrance Castle name and logo: property of Fragrance Castle
- NVIDIA Isaac for Healthcare assets: Apache 2.0
- NVIDIA Isaac Sim hospital building: NVIDIA Limited Use Content

Typefaces: Red Hat Display and Red Hat Text, with Bungee for the sticker lettering, all under the SIL Open Font
License. The licence for the Red Hat fonts is in `assets/fonts/OFL.txt`.

## Contact

hello@kynerobotics.com

Copyright © 2026 Kyne Robotics. All rights reserved.
