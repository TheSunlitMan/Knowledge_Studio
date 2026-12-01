import json
import time
import urllib.parse
import urllib.request
from pathlib import Path
from zipfile import ZipFile

import geopandas as gpd
import pandas as pd

BASE = (
    "https://tigerweb.geo.census.gov/arcgis/rest/services/"
    "TIGERweb/tigerWMS_Census2020/MapServer/6/query"
)

CACHE = Path.home() / ".cache/knowledge-studio/california2020"
CACHE.mkdir(parents=True, exist_ok=True)

BATCH_SIZE = 200
EXPECTED_COUNT = 9129
EXPECTED_POPULATION = 39_538_223


def query(**params):
    url = BASE + "?" + urllib.parse.urlencode(params)

    for attempt in range(5):
        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0"}
            )

            with urllib.request.urlopen(
                request, timeout=180
            ) as response:
                data = json.load(response)

            if "error" in data:
                raise RuntimeError(data["error"])

            return data

        except Exception as exc:
            print(f"Attempt {attempt + 1}/5: {exc}", flush=True)

            if attempt == 4:
                raise

            time.sleep(5 * (attempt + 1))


# Получаем идентификаторы всех участков
ids = sorted(query(
    where="STATE='06'",
    returnIdsOnly="true",
    f="json"
)["objectIds"])

assert len(ids) == EXPECTED_COUNT, len(ids)
assert len(set(ids)) == len(ids)

print(f"Found {len(ids)} census tracts", flush=True)

features = []

# Загружаем геометрию и население порциями
for start in range(0, len(ids), BATCH_SIZE):
    batch_ids = ids[start:start + BATCH_SIZE]

    batch_file = CACHE / f"batch_{start:05d}.geojson"

    if batch_file.exists():
        data = json.loads(batch_file.read_text())
        print(f"Cached: {batch_file.name}", flush=True)
    else:
        data = query(
            objectIds=",".join(map(str, batch_ids)),
            outFields="GEOID,POP100,AREALAND,CENTLAT,CENTLON",
            returnGeometry="true",
            outSR=4326,
            f="geojson"
        )

    if len(data.get("features", [])) != len(batch_ids):
        raise RuntimeError(f"Incomplete batch: {start}")

    if data.get("exceededTransferLimit"):
        raise RuntimeError(f"Transfer limit: {start}")

    batch_file.write_text(json.dumps(data))

    features.extend(data["features"])

    print(
        f"Downloaded: {len(features)}/{len(ids)} "
        f"({100 * len(features) / len(ids):.1f}%)",
        flush=True
    )

# Создаём географический DataFrame
gdf = gpd.GeoDataFrame.from_features(
    features,
    crs="EPSG:4326"
)

gdf["GEOID"] = gdf["GEOID"].astype(str)
gdf["POP100"] = pd.to_numeric(gdf["POP100"])
gdf["AREALAND"] = pd.to_numeric(gdf["AREALAND"])

assert len(gdf) == EXPECTED_COUNT
assert gdf["GEOID"].is_unique
assert gdf["GEOID"].str.startswith("06").all()
assert not gdf.geometry.is_empty.any()
assert not gdf.geometry.isna().any()
assert gdf["POP100"].notna().all()
assert gdf["POP100"].ge(0).all()
assert gdf["AREALAND"].notna().all()
assert gdf["AREALAND"].ge(0).all()

population = int(gdf["POP100"].sum())

print(f"Total population: {population:,}")

assert population == EXPECTED_POPULATION, (
    f"Population mismatch: {population:,}"
)

# Исправляем невалидную геометрию при необходимости
if not gdf.is_valid.all():
    gdf.geometry = gdf.geometry.make_valid()

assert gdf.is_valid.all()

# Сохраняем полный GeoJSON
gdf.to_file(
    CACHE / "california_2020.geojson",
    driver="GeoJSON"
)

# CSV для существующего интегратора
population_df = gdf[["GEOID", "POP100"]].rename(
    columns={"POP100": "P1_001N"}
)

population_df.to_csv(
    CACHE / "population.csv",
    index=False
)

# Формируем совместимый TIGER-подобный Shapefile
shape = gdf.rename(columns={"AREALAND": "ALAND"}).copy()

shape["STATEFP"] = shape["GEOID"].str[:2]
shape["COUNTYFP"] = shape["GEOID"].str[2:5]
shape["TRACTCE"] = shape["GEOID"].str[5:]

shape["INTPTLAT"] = shape["CENTLAT"]
shape["INTPTLON"] = shape["CENTLON"]

shape_dir = CACHE / "shapefile"
shape_dir.mkdir(exist_ok=True)

shape_path = shape_dir / "tl_2020_06_tract.shp"

shape.to_file(shape_path, driver="ESRI Shapefile")

zip_path = CACHE / "tract.zip"

with ZipFile(zip_path, "w") as archive:
    for file in shape_dir.glob("tl_2020_06_tract.*"):
        archive.write(file, file.name)

print("\nDATASET READY")
print(f"Tracts: {len(gdf):,}")
print(f"Population: {population:,}")
print(f"Geometry: {zip_path}")
print(f"Population CSV: {CACHE / 'population.csv'}")
