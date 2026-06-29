# Background Remover

A small local web app — drop in an image and get back a transparent PNG with the
background removed by a local AI model. Runs entirely on your own machine:
**no cloud, no API key, no account.**

![Background Remover](assets/screenshot.png)

## What it does

- Drag & drop (or browse) a JPG / PNG / WEBP image.
- A local **U2Net** model (via [`rembg`](https://github.com/danielgatis/rembg))
  removes the background.
- Shows a before / after preview, then lets you download a transparent PNG.
- **Nothing leaves your computer** — the image is processed by a local Python
  process, never sent to a server or API.

## How to run

After cloning, set up the environment once:

```sh
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt   # Scripts\ on Windows; bin/ elsewhere
```

Then launch:

```sh
.venv\Scripts\streamlit run app.py
# or, on Windows, double-click "Start BG Remover.bat"
```

> The **first** removal downloads the ~170 MB U2Net model once (cached to
> `~/.u2net/`, outside the project — so it's never committed). After that it's fast.

## How it works

A Streamlit UI takes the upload, `rembg.remove()` runs the U2Net model locally to
cut the subject from the background, and the result is saved as a PNG with a
transparent alpha channel.

| File | Role |
|---|---|
| `app.py` | Streamlit UI + the `rembg` call |
| `requirements.txt` | `streamlit`, `rembg[cpu]`, `pillow` |
| `Start BG Remover.bat` | Windows launcher |

## Tech

Python · Streamlit · rembg (U2Net) · Pillow
