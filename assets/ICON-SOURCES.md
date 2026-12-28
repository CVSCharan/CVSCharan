# Profile icons

The technology grid and navigation icons are local SVGs. Brand marks belong to their respective owners. The grid uses [Devicon](https://github.com/devicons/devicon), [SVG Logos](https://github.com/gilbarbara/logos) (CC0) and [Octicons](https://github.com/primer/octicons), distributed through Iconify.

To rebuild the static graphics after changing the groups in `scripts/render-stack.py`, run these commands from the repository root. The daily metrics update does not need the icon packages.

```sh
icons=$(mktemp -d)
npm pack --ignore-scripts --pack-destination "$icons" @iconify-json/devicon@1.2.95 @iconify-json/logos@1.2.21 @iconify-json/octicon@1.2.42
python3 -B scripts/render-stack.py "$icons"
```

## Featured projects

- CVSTHRA Gateway uses the [logo from its web interface](https://github.com/CVSCharan/cvsthra-gateway/blob/main/web/src/components/OrpLogo.tsx).
- OpsCopilot uses an original [speech bubble and approval check](project-logos/opscopilot.svg) designed for this profile.
- Activity Tracker uses the [desktop app icon](https://github.com/CVSCharan/activity-tracker-desktop-cpp/blob/85db294759f4ac976578edf0bc07577391729461/resources/icons/app_icon.svg), stored locally in `project-logos/activity-tracker.svg`.

Run `python3 -B scripts/render-projects.py` to rebuild the desktop and mobile cards and their README links.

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
