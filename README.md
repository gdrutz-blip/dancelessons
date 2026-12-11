# Grade 8 Dance lessons

Classroom site: one page per lesson (goal, success criteria, challenge, build) plus a Teacher notes toggle and a Randomizer split-screen toggle, in the same style as the drama lessons site. `overview.html` has the weekly routine, the Class Phrase, sharing formats, the culminating task and the curriculum map.

Pages are generated static HTML in the repo root. Serve with GitHub Pages (Settings > Pages > Deploy from branch > main / root).

## Changing a lesson
Edit `tools/lessons.py`, then run `python3 tools/build.py`. The build writes every page, using `assets/style.css` and `assets/app.js`. The randomizer link is at the top of `tools/build.py`.
