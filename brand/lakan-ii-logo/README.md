# LAKAN II box logo

Made 19 December 2026 for the LAKAN II box. Not used on the website.

![All four versions](preview.png)

## The idea

- **The snake:** the letters share one stroke, Naga's thick, round-ended line from the naga wordmark. The L's foot keeps
  going as the snake's body, sweeps under the name and thins to a point under the II.
- **The fangs:** the two A's have no crossbar and end in sharp points. Every other stroke end is round.
- **The power:** the mark leans forward 12 degrees, and the II are two solid cyan bars.

## Files

Each version comes as SVG and PDF (vector, letters drawn as shapes, no fonts needed) and a transparent PNG (6960 x 1860 px).

| Version | Use | Colours |
|---|---|---|
| `for-black-box` | The main box front | `#F5F7F8` letters, `#00D9F5` II |
| `for-white-box` | A white box | `#101214` letters, `#00758C` II |
| `one-colour-white` | One-colour print or foil on black | `#FFFFFF` |
| `one-colour-black` | One-colour print | `#101214` |

## Printing

- Send the printer the SVG or the PDF.
- `#00D9F5` is a screen colour. Ask the printer to match it to a print ink and check a printed proof.
- Keep the thin tip of the tail at least about 1 mm wide on the smallest box face.

## Changing it

`make.py` writes the four SVGs (`python3 make.py`). Edit the letter positions or colours there, then export the PDF
and PNG again from the SVG.
