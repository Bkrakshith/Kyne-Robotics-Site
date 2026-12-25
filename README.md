# Kyne Robotics

The website of Kyne Robotics: [kynerobotics.com](https://kynerobotics.com)

Kyne Robotics runs community events for people who build robots: founders, engineers, researchers, students and
enthusiasts. They meet over badminton, padel, a running club and private cinema screenings, in London and
Manchester from 2027. The site explains the events and runs the waitlist.

## Pages

| Page | File |
|---|---|
| Home | `index.html` |
| Community | `community.html` |
| What we do | `activities.html` |
| Join the waitlist | `join.html` |
| Contact | `contact.html` |
| Projects | `work.html` |
| Project: Fragrance Castle | `work-fragrance-castle.html` |
| Project: AgiBot G2 pack-off cell | `work-packoff-cell.html` |
| Project: WardZero | `work-wardzero.html` |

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
| `assets/js/site.js` | Navigation, video playback, the contact form and the waitlist forms |
| `assets/img/community/` | Line drawings of the courts, the running route, the cinema and a network of people |
| `assets/media/` | Images and video clips from the robotics projects |
| `tools/` | Small scripts for maintaining the site |

The header and footer are kept in `partials/` and copied into every page with
`python3 tools/sync_partials.py`. `tools/build_art.py` redraws the line art in `assets/img/community/`,
`tools/build_media.sh` rebuilds the web versions of the project media, and `tools/export_copy.py` collects the
text of every page into `docs/COPY.md`.

## Waitlist

The waitlist forms post to a [Kit](https://kit.com) form. The form ID is in the `data-kit-form` attribute of
each form, and Kit stores each person's city, role and interests in custom fields with those names.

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

Typefaces: Geist and Geist Mono, under the SIL Open Font License.

## Contact

hello@kynerobotics.com

Copyright © 2026 Kyne Robotics. All rights reserved.
