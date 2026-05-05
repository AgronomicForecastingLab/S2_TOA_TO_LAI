# S2_TOA_TO_LAI

Retrieve per-pixel Leaf Area Index (LAI) at ~10–20 m resolution from Sentinel-2 Top-Of-Atmosphere (TOA) reflectance, by chaining [SIAC](https://github.com/multiply-org/atmospheric_correction/) atmospheric correction with a neural-network LAI inverse emulator.

Originally authored by Feng Yin (Department of Geography, UCL — `ucfafyi@ucl.ac.uk`).

## Languages and key dependencies

- **Language:** Python (Python 3.6+; legacy 2.7 declared in `setup.py`).
- **Core deps** (see `requirements.txt`, `setup.py`, `environment.yml`):
  - `siac` — atmospheric correction
  - `gp_emulator >= 1.6.1`
  - `gdal >= 2.1, < 2.4` (with `osgeo.osr`, `osgeo.ogr`)
  - `numpy >= 1.13`, `scipy >= 1.0`
  - `numba` (used by the NN forward pass)
  - `requests`, `gsutil` (for Google Cloud Sentinel-2 mirror)

## Requirements

1. A NASA Earthdata account ([sign up](https://urs.earthdata.nasa.gov)) — used by SIAC.
2. A Copernicus Open Access Hub account ([sign up](https://scihub.copernicus.eu/dhus/#/self-registration)) — credentials are cached in `S2_TOA_TO_LAI/.scihub_auth` on first use.

## Install

Pick one:

```bash
# Latest from GitHub
pip install https://github.com/AgronomicForecastingLab/S2_TOA_TO_LAI/archive/master.zip

# From PyPI (release builds)
pip install S2-TOA-TO-LAI

# From conda
conda install -c f0xy -c conda-forge s2-toa-to-lai
```

GDAL is the usual sticking point. If a fresh conda env is easier:

```bash
conda uninstall gdal libgdal
conda update --all -c conda-forge
conda install -c conda-forge "gdal>=2.1,<2.4"
```

## Quickstart

```python
from S2_TOA_TO_LAI import TOA2LAI_S2

# By Sentinel-2 MGRS tile id
TOA2LAI_S2(tiles=['50SMG'], start='2018-01-02', end='2018-01-03')

# By lat/lon (lat first, then lon — also accepts a 2D list)
TOA2LAI_S2(latlon='35.4, 56.2', start='2018-01-02', end='2018-01-03')

# By WKT polygon string or vector file path
aoi = ('POLYGON((115.79984234354565 39.41267418434987,'
       '115.81853363330639 39.41267418434987,'
       '115.81853363330639 39.42542974293974,'
       '115.79984234354565 39.42542974293974,'
       '115.79984234354565 39.41267418434987))')
TOA2LAI_S2(aoi=aoi, start='2018-01-02', end='2018-01-03')
```

A more complete script lives in [`examples/quickstart.py`](examples/quickstart.py).

> Tip: passing `cloudCover=<float>` filters scenes server-side, but the Sentinel-2 L1C cloud mask is conservative — you may lose otherwise-usable scenes.

## What's inside

- `S2_TOA_TO_LAI/__init__.py` — re-exports `TOA2LAI_S2`, `AC_LAI`.
- `S2_TOA_TO_LAI/TOA2LAI_S2.py` — top-level pipeline: query → SIAC atmospheric correction → NN LAI prediction → write `lai.tif`.
- `S2_TOA_TO_LAI/query.py` — Copernicus Scihub OData querying plus Google Cloud / Scihub fallback downloading.
- `S2_TOA_TO_LAI/parse_aoi.py` — turn coords / WKT / GeoJSON / GML / WKB / raster / vector inputs into WKT polygons.
- `S2_TOA_TO_LAI/nnModel.py` — Numba-jitted dense+ReLU forward pass used for LAI prediction.
- `S2_TOA_TO_LAI/get_scihub_pass.py` — interactive Scihub credential capture / validation.
- `S2_TOA_TO_LAI/create_logger.py` — package logger setup.
- `S2_TOA_TO_LAI/data/` — packaged NN weights (`nnLai.npz`) and emulator components (`Third_inv_gp.npz`, `Third_comps.npz`).
- `setup.py`, `MANIFEST.in`, `requirements.txt`, `environment.yml` — packaging / env metadata.
- `.travis.yml` — legacy Travis CI config.

## Citation

No `CITATION.cff` is provided. The work builds directly on SIAC; if you use this code, please also cite the SIAC project (see https://github.com/multiply-org/atmospheric_correction/).

## License

GNU Affero General Public License v3.0 — see [`LICENSE.md`](LICENSE.md).
