### Powerpoint Guidelines

Each presentation is contained in a folder with a `src.pptx` in it. When pushing to any branch, github CI builds `<folder name>.pptx`, `.odp` and `.pdf` from it into `dist/` (distribution), which you can download from the workflow run.

In the built files, all slide number text boxes (that are internally named 'SLIDE_NUMBER') are filled in with the correct slide number and total. `src.pptx` itself is never changed.

> **Important:** Copy the `powerpoint/template.pptx`, paste in your presentation directory, and rename to `src.pptx`

> **Important:** When working on your presentation: make sure you are duplicating previous slides to create new slides so that the name of the `SLIDE_NUMBER` components stays the same.

