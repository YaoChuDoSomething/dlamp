# cds_downloader.py
import os
import yaml
import logging
from pathlib import Path
from datetime import datetime, timedelta
from concurrent.futures import ThreadPoolExecutor, as_completed

import cdsapi
from cdo import Cdo


class CDSDataDownloader:
    def __init__(self, yaml_path: str):
        self.cfg = self._load_config(yaml_path)
        self._parse_time_config()
        self._parse_io_config()
        self._parse_area_config()

        self.pl = self.cfg["download"]["dataset_upper"]
        self.sl = self.cfg["download"]["dataset_surface"]

        self.client = cdsapi.Client()
        self.cdo = Cdo(tempdir="./tmp")
        self.cdo.debug = True

        logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')

    def _load_config(self, yaml_path):
        with open(yaml_path, "r") as f:
            return yaml.safe_load(f)

    def _parse_time_config(self):
        cfg_time = self.cfg["share"]["time_control"]
        self.start_t = datetime.strptime(cfg_time["start"], cfg_time["format"])
        self.end_t = datetime.strptime(cfg_time["end"], cfg_time["format"])
        self.timestep = timedelta(hours=cfg_time["base_step_hours"])
        self.timeline = [self.start_t + i * self.timestep for i in range(((self.end_t - self.start_t) // self.timestep) + 1)]

    def _parse_io_config(self):
        io = self.cfg["share"]["io_control"]
        self.base_dir = io["base_dir"]
        self.grib_dir = Path(self.base_dir) / io["grib_subdir"]
        self.netcdf_dir = Path(self.base_dir) / io["netcdf_subdir"]
        self.prefix = io["prefix"]
        self.timestr_fmt = self.prefix['timestr_fmt']
        self.grib_dir.mkdir(parents=True, exist_ok=True)
        self.netcdf_dir.mkdir(parents=True, exist_ok=True)

    def _parse_area_config(self):
        area = self.cfg["download"]["area"]
        self.area_list = [area['north'], area['west'], area['south'], area['east']]

    def _build_request(self, variables, curr_time, levels=None):
        req = {
            "product_type": "reanalysis",
            "year": [curr_time.strftime('%Y')],
            "month": [curr_time.strftime('%m')],
            "day": [curr_time.strftime('%d')],
            "time": [curr_time.strftime('%H:%M')],
            "variable": variables,
            "format": "grib",
            "area": self.area_list,
        }
        if levels:
            req["pressure_level"] = [str(l) for l in levels]
        return req

    def _download_with_retry(self, dataset, request, target_file, max_retries=3):
        for attempt in range(max_retries):
            try:
                self.client.retrieve(dataset, request).download(str(target_file))
                logging.info(f"Downloaded: {target_file}")
                return
            except Exception as e:
                logging.warning(f"Retry {attempt+1}/{max_retries} for {target_file}: {e}")
        logging.error(f"Failed to download after {max_retries} attempts: {target_file}")

    def _convert_to_netcdf(self, grib_path, nc_path):
        try:
            self.cdo.invertlat(input=str(grib_path), output=str(nc_path), options="-f nc4c -z zip_4 --eccodes")
            logging.info(f"Converted to NetCDF: {nc_path}")
        except Exception as e:
            logging.error(f"CDO convert failed for {grib_path}: {e}")

    def _handle_single_time(self, curr_time):
        timestamp = curr_time.strftime(self.timestr_fmt)

        files = {
            "pl_grb": self.grib_dir / f"{self.prefix['upper']}_{timestamp}.grib",
            "pl_nc": self.netcdf_dir / f"{self.prefix['upper']}_{timestamp}.nc",
            "sl_grb": self.grib_dir / f"{self.prefix['surface']}_{timestamp}.grib",
            "sl_nc": self.netcdf_dir / f"{self.prefix['surface']}_{timestamp}.nc"
        }

        if not files["pl_grb"].exists():
            req = self._build_request(self.pl['variables'], curr_time, self.pl.get('levels'))
            self._download_with_retry(self.pl['title'], req, files["pl_grb"])
        if not files["pl_nc"].exists():
            self._convert_to_netcdf(files["pl_grb"], files["pl_nc"])

        if not files["sl_grb"].exists():
            req = self._build_request(self.sl['variables'], curr_time)
            self._download_with_retry(self.sl['title'], req, files["sl_grb"])
        if not files["sl_nc"].exists():
            self._convert_to_netcdf(files["sl_grb"], files["sl_nc"])

    def run_parallel(self, max_workers=4):
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {executor.submit(self._handle_single_time, t): t for t in self.timeline}
            for future in as_completed(futures):
                t = futures[future]
                try:
                    future.result()
                except Exception as e:
                    logging.error(f"Exception at {t}: {e}")

# example
# from dlamp.loader.cds_downloader import CDSDataDownloader

# if __name__ == "__main__":
#    downloader = CDSDataDownloader("config/download_config.yaml")
#    downloader.run_parallel(max_workers=6)