請新增doc-string，並協助code review

# src/interpolator.py
import xarray as xr
import numpy as np

def lnP_interpolation(da, target_p_levels, method):
    """在 ln(P) 座標上進行垂直內插"""
    # 確保來源和目標都有 pressure 座標
    if 'plev' not in da.coords and 'pressure' not in da.coords:
         return da # 沒有垂直座標，直接返回

    source_p = da.coords.get('plev', da.coords.get('pressure'))

    # 建立 ln(P) 座標
    da_logp = da.assign_coords(log_p=np.log(source_p))
    target_logp = np.log(target_p_levels)

    # 執行內插
    # 使用 kwargs 讓 xarray 在找不到座標時不會報錯 (例如單層變數)
    interpolated_da = da_logp.interp(log_p=target_logp, method=method, kwargs={"fill_value": "extrapolate"})

    # 清理座標
    interpolated_da = interpolated_da.rename({'log_p': 'pressure'}).assign_coords(pressure=target_p_levels)
    return interpolated_da

def interpolate_to_target_grid(ds_source, config):
    """將整個資料集內插到目標網格"""

    # 1. 讀取目標網格資訊
    ds_target_grid = xr.open_dataset(config['interpolation']['target_grid_path'])
    target_lat = ds_target_grid['XLAT']
    target_lon = ds_target_grid['XLONG']
    # 假設目標模式的氣壓層級也在此檔案中或在 config 中定義
    # 這裡以 WRF geo_em 檔案為例，它沒有氣壓層，我們需要自己定義
    # target_p_levels = ... (從某處獲取)

    interpolated_vars = {}

    for var_name in ds_source.data_vars:
        da = ds_source[var_name]
        interp_methods = config['interpolation']['methods'].get(var_name, config['interpolation']['methods']['default'])

        # 2. 水平內插
        da_interp_h = da.interp(
            latitude=target_lat,
            longitude=target_lon,
            method=interp_methods['horizontal']
        )

        # 3. 垂直內插
        if interp_methods['vertical'] != 'none' and ('plev' in da.dims or 'pressure' in da.dims):
            # 這裡需要目標壓力層級，假設已定義為 target_p_levels
            final_da = lnP_interpolation(da_interp_h, target_p_levels, interp_methods['vertical'])
        else:
            final_da = da_interp_h

        interpolated_vars[var_name] = final_da

    # 合併所有內插後的變數
    ds_final = xr.Dataset(interpolated_vars)
    return ds_final