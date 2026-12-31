# Contributing to awesome-physical-ai

Thanks for helping keep this guide accurate and vendor-neutral. Pick the route that suits you:

1. Fill in a form. No setup and no git: [wrong fact](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=correction.yml), [paper or code link](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=paper.yml), [speed measurement](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=benchmark.yml), [resource](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=resource.yml).
2. Edit one line in the browser. Open the file on GitHub, click the pencil and propose the change.
3. Send a full pull request. The steps are under [Submit](#submit).

Not sure what to work on? Pick one of the [good first issues](https://github.com/Premchand006/awesome-physical-ai/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

You never have to run the scripts. If a check fails because a generated page is out of date, the maintainer will rebuild it. Expect a first reply within 7 days. If you work for a company or wrote the paper you are adding, say so; it does not count against you.

## Which file to edit
| To change | Edit | Do not edit |
|---|---|---|
| A hardware spec or price | `data/hardware.yaml`, and the company's page in `companies/` | The generated table in `hardware-comparison/README.md`, `docs/picker/hardware.json` |
| A paper | `data/papers.yaml` | `papers/README.md` |
| A policy speed result | `vla-and-world-models/on-device-benchmarks.md` | |
| A tool, course or community | `awesome-resources/README.md` | |
| Anything else | The page itself | `llms-full.txt` |

## What this repo is
A curated reference made of company and product profiles, architecture explainers, comparison tables, VLA and world-model coverage, applications, and an awesome list. It says plainly which figures are verified and which are vendor claims.

## Useful contributions
- Add or correct a company or product spec, with an official source and date.
- Improve a comparison table: fix alignment, add a missing part, correct a number.
- Add verified 2025-2026 news (funding, launches, acquisitions). A primary source and date are required.
- Flag a rename, deprecation or status change.
- Add a useful resource to the awesome list.
- Add a paper, or a missing code link or venue for one already listed.
- Report how fast a robot policy runs on your board, with the command and the raw log. We mark these as community-reported.

## Quality bar
1. Cite a primary source with a date: a vendor newsroom, official docs, an SEC filing or press release, or a named reputable outlet. No unsourced specs.
2. Label vendor claims. Any TOPS or efficiency figure from a vendor is marked as vendor-claimed. Only call a number independent if a named third party measured it.
3. State the precision for TOPS (INT4, INT8, FP4). Figures at different precisions are not comparable.
4. Stay vendor-neutral. Note trade-offs, not just strengths.
5. Link to the specific page, with no trailing slash. Awesome-list items use `- [Name](url) - Capitalized description.`

## Adding a paper
Papers live in `data/papers.yaml`, and `papers/README.md` is generated from it. A paper should have at least one of these: acceptance at a peer-reviewed venue, an award, strong citations for its age, or a scenario the list covers poorly. Write one plain line on what it adds, using only claims the paper makes. Link official code only. Then run `python scripts/generate_papers.py`.

## Submit
1. Fork, create a branch (`add/<short-name>`), and keep the PR focused.
2. Run the checks locally if you like. This is optional:
   ```bash
   npx awesome-lint awesome-resources/README.md
   lychee --offline . || lychee .
   python scripts/generate_tables.py    # after editing data/hardware.yaml
   python scripts/generate_papers.py    # after editing data/papers.yaml
   ```
3. If you can, use a [Conventional Commits](https://www.conventionalcommits.org/) message, e.g. `docs: update Hailo-10H pricing`.
4. Open a PR. CI runs `awesome-lint` and a link checker.

## License of contributions
Prose and tables are CC BY 4.0; code is MIT. By contributing you agree to these terms. See [LICENSE](LICENSE) and the [Code of Conduct](CODE_OF_CONDUCT.md).
