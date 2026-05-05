"""Minimal runnable example for S2_TOA_TO_LAI.

Run with:
    python examples/quickstart.py

You will be prompted for Copernicus Scihub credentials on first run
(stored in ``S2_TOA_TO_LAI/.scihub_auth``). NASA Earthdata credentials
are also required by the underlying SIAC atmospheric correction step.
"""
from S2_TOA_TO_LAI import TOA2LAI_S2


def main():
    aoi = (
        "POLYGON((115.79984234354565 39.41267418434987,"
        "115.81853363330639 39.41267418434987,"
        "115.81853363330639 39.42542974293974,"
        "115.79984234354565 39.42542974293974,"
        "115.79984234354565 39.41267418434987))"
    )
    s2_dirs = TOA2LAI_S2(
        aoi=aoi,
        start="2019-06-01",
        end="2019-06-15",
        cloudCover=20,
        s2FileDir="./s2_data",
    )
    for d in s2_dirs:
        print("Processed:", d)


if __name__ == "__main__":
    main()
