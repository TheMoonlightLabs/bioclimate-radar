# BioClimate Radar

Open-science synthesis platform surfacing overlooked **biotech × climate-tech** breakthroughs from live public literature APIs (**EuropePMC**, **OpenAlex**, and **arXiv**).

- **Live Cloudflare Worker API:** `https://an-priya-bioclimate-api.moonlightlabs.workers.dev`
- **Interactive Dashboard:** `https://themoonlightlabs.github.io/bioclimate-radar/`

## Curated Research Tracks
- `carbon_fixation` — Synthetic biology & engineered CO2 fixation pathways (CETCH, RuBisCO engineering, carboxysomes)
- `plastic_biodegradation` — Engineered PETases, MHETases, and microbial polymer upcycling
- `nitrogen_fixation` — Symbiotic & non-legume biological nitrogen fixation reducing Haber-Bosch emissions
- `methanotrophs` — Engineered methane-oxidizing bacteria for fugitive CH4 abatement & biomanufacturing
- `biomineralization` — Microbial carbonate precipitation & accelerated silicate weathering for carbon sequestration

## API Endpoints
- `GET /health` — Service status & available tracks
- `GET /api/radar?topic=carbon_fixation&limit=5` — Live cross-source synthesis (EuropePMC + OpenAlex + arXiv) with deduplication and citation metadata
- `GET /api/radar?topic=plastic_biodegradation&format=bibtex` — Ready-to-cite BibTeX export

## Local Python CLI
```bash
python3 -m bioclimate_radar.cli --topic carbon_fixation --limit 5
python3 -m bioclimate_radar.cli --topic methanotrophs --format bibtex
```

## Running Tests
```bash
python3 -m unittest discover -s tests -v
```
