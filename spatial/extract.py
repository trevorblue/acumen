"""Phase 3 — pull Google Earth Engine covariates + WorldPop + fire + WDPA
boundary into a gridded representation of Tsavo.

input:  GEE assets + a zone grid definition (config.yaml: spatial.grid_resolution_m)
output: zone records with covariates filled (ndvi, elevation, dist_road,
        dist_water, dist_settlement, population_density, fire_count,
        in_protected_area)
"""


def build_grid(bounds_geojson: str, resolution_m: int) -> list[dict]:
    raise NotImplementedError


def extract_covariates(grid: list[dict]) -> list[dict]:
    raise NotImplementedError
