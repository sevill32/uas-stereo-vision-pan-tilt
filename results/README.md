# Hasil Pengujian

Letakkan file hasil di sini:
- `results/response_log.csv` - log mentah dari `src/response_logger.py`
- `results/summary.csv` - ringkasan dari `tests/eval_metrics.py`
- `results/demo_*.mp4` - video demo
- `results/screenshot_*.png` - tangkapan layar

Contoh format summary.csv:
```
mode,jarak_aktual_cm,n,error_jarak_mean,error_jarak_max,pointing_error_mean,pointing_error_max,success_rate,target_lost_rate,response_time_mean_ms,response_time_max_ms
stereo,30,5,1.2,2.5,3.1,4.8,1.0,0.0,145.3,210.0
mono,30,5,4.8,7.2,6.4,9.1,0.8,0.2,138.7,195.5
...
```
