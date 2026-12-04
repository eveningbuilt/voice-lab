# Other people's work in this repository

Voice Lab is released under the MIT licence in `LICENSE`. That licence covers the tool and the styles written for it. Five styles reproduce text that other authors published; each stays under its author's own licence, listed here.

In each of these style files the author's text is unchanged. It sits in pieces labelled as the source text. Two things were added around it: lines of the form `<!-- piece: ... -->` that split the file into pieces, and one short piece labelled "Adapter (added here, not part of the source)" that tells the model to apply the text while writing.

| Style file | Work | Author | Licence | Licence text |
|---|---|---|---|---|
| `styles/10-humanizer.md` | [Humanizer](https://github.com/blader/humanizer), `SKILL.md` | Siqi Chen | MIT | `licenses/humanizer-LICENSE` |
| `styles/11-stop-slop.md` | [stop-slop](https://github.com/hardikpandya/stop-slop): `SKILL.md`, the phrases file and the structures file, joined | Hardik Pandya | MIT | `licenses/stop-slop-LICENSE` |
| `styles/12-no-ai-slop.md` | [no-ai-slop](https://github.com/petergyang/no-ai-slop), `SKILL.md` | Peter Yang | MIT | `licenses/no-ai-slop-LICENSE` |
| `styles/21-caveman.md` | [caveman](https://github.com/JuliusBrussee/caveman), `skills/caveman/SKILL.md` | Julius Brussee | Apache 2.0 | `licenses/caveman-LICENSE`, `licenses/caveman-NOTICE`, `licenses/caveman-LICENSE-MIT` |
| `styles/13-tropes.md` | [AI Writing Tropes to Avoid](https://tropes.fyi), `tropes.md` | [ossama.is](https://ossama.is) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | linked |

For the stop-slop file, two headings were added to mark where the phrases file and the structures file begin.

## Styles that restate an approach

Three styles follow the approach of a published set and are written in new words. They contain none of the original text. Each links to the original in the Styles tab.

- `styles/14-specific-over-general.md`, after Jess Allison's custom instructions for Claude.
- `styles/15-plain-editor.md`, after Danny Smith's AI custom instructions for good writing.
- `styles/22-terse-engineer.md`, after the writing section of Kaan Barmore-Genc's personal CLAUDE.md.

`styles/20-be-brief.md` is the two-word instruction tested in Max Taylor's benchmark, which its entry links to.

## Everything else

The other styles are distilled from books, style guides and published writing, named and linked in each style. They summarise an approach in new words and quote nothing at length. The files under `research/` quote their sources briefly and link to them.
