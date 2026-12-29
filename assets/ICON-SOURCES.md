# Profile icons

The technology grid and navigation icons are local SVGs. Brand marks belong to their respective owners. The grid uses [Devicon](https://github.com/devicons/devicon), [SVG Logos](https://github.com/gilbarbara/logos) (CC0) and [Octicons](https://github.com/primer/octicons), distributed through Iconify.

To rebuild the static graphics after changing the groups in `scripts/render-stack.py`, run these commands from the repository root. The daily metrics update does not need the icon packages.

```sh
icons=$(mktemp -d)
npm pack --ignore-scripts --pack-destination "$icons" @iconify-json/devicon@1.2.95 @iconify-json/logos@1.2.21 @iconify-json/octicon@1.2.42
python3 -B scripts/render-stack.py "$icons"
python3 -B scripts/render-projects.py
```

## Technology icons on project cards

The cards embed files from [tech-icons](tech-icons/). The first script exports marks from the pinned Iconify packages. The second script uses the local files to build both sizes of each card offline. The visible labels and README alternative text retain all technology names.

The following icons come directly from the projects.

| Technology | Artwork |
| --- | --- |
| Google ADK | [ADK documentation logo](https://github.com/google/adk-docs/blob/main/docs/assets/adk-logo.svg) |
| Elysia | [Elysia documentation logo](https://github.com/elysiajs/documentation/blob/main/docs/public/assets/elysia.svg) |
| HTTPX | [HTTPX butterfly](https://github.com/encode/httpx/blob/master/docs/img/logo.jpg) |
| Trafilatura | Bird from the [Trafilatura logo](https://github.com/adbar/trafilatura/blob/master/docs/trafilatura-logo.png) |
| hls.js | [hls.js wordmark](https://github.com/video-dev/hls.js/blob/master/docs/logo.svg) |
| QML | [Qt Creator QML file icon](https://github.com/qt-creator/qt-creator/blob/master/src/app/winicons/qml32.png) |

Qt 6 and Qt Quick share the Qt mark. YouTube API and GitHub API use the respective platform marks. Monochrome icons change color for contrast in dark mode.

## Featured projects

- CVSTHRA Gateway uses the [logo from its web interface](https://github.com/CVSCharan/cvsthra-gateway/blob/main/web/src/components/OrpLogo.tsx).
- OpsCopilot uses an original [speech bubble and approval check](project-logos/opscopilot.svg) designed for this profile.
- Activity Tracker uses the [desktop app icon](https://github.com/CVSCharan/activity-tracker-desktop-cpp/blob/85db294759f4ac976578edf0bc07577391729461/resources/icons/app_icon.svg), stored locally in `project-logos/activity-tracker.svg`.

Run `python3 -B scripts/render-projects.py` to rebuild profile links, section navigation, demo buttons and project cards for mobile, tablet and desktop. The profile and demo buttons share the same globe icon. LinkedIn uses Devicon, and the email and repository icons use Octicons.

## More projects

The cards embed local copies of the artwork in [project-logos](project-logos/).

| Project | Logo source |
| --- | --- |
| URL Shortener | [Navigation icon](https://github.com/CVSCharan/py-url-shortener-monolith/blob/38417b0f17b6553a3b09553895249e5de19c8332/templates/base.html#L80-L103) with the original link path and app colors |
| AI Trader | [Web app logo](https://github.com/CVSCharan/ai-trading-monolith/blob/11f2afa8dc6283648329cf74dcc8b62de54b8302/apps/web/public/logo.svg) |
| Lead Forge Web | [App icon](https://github.com/CVSCharan/lead-forge-web/blob/2c6d8aad3e4302f0e5dabb50adebae9ed6b702577dc27c9c241a04bb66bc68eb/src/app/icon.svg) |
| Lead Forge Engine | [Original profile icon](project-logos/lead-forge-engine.svg) using the Lead Forge palette and a stack of layers |
| SignalScout | [Original profile icon](project-logos/signal-scout.svg) showing a radar sweep |
| DevPulse | [Original profile icon](project-logos/devpulse.svg) showing a pulse between two commits |
| SpecForge | [Original profile icon](project-logos/specforge.svg) showing a review check inside code brackets |
| StreamForge | SVG rendering of the [navigation monogram](https://github.com/CVSCharan/ott-monolith/blob/b59e99b1ccf3419c1b1a11288c33111a20bb7890/src/components/navbar/Navbar.tsx#L53-L66) using the [app colors and corner radius](https://github.com/CVSCharan/ott-monolith/blob/b59e99b1ccf3419c1b1a11288c33111a20bb7890/src/app/globals.css) |
| Swamy’s Hot Foods | [PWA logo](https://github.com/CVSCharan/swamyshotfoods-pwa/blob/446675f78e11667b756b98bbc5fa52fb80c2eab6/public/logo.png) |
| Portfolio V5 | Original 256 px PNG embedded in the [site favicon](https://github.com/CVSCharan/portfolio-v5/blob/99ae9364eab8a49f6bd2e91a7e89330c8387041a/app/favicon.ico) |

## Devicon

```text
The MIT License (MIT)

Copyright (c) 2015 konpa

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS
FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```

## Octicons

```text
MIT License

Copyright (c) 2026 GitHub Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
