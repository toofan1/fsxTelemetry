# FSX Telemetry

### Need to use 32-bit python for FSX SimConnect
```
$ uv venv --python cpython-3.11-windows-i686
$ uv pip install -r requirements.txt
```

### Activate this venv and check to make sure you're 32-bit:
```
$ python -c "import platform; print(platform.architecture())"
('32bit', 'WindowsPE')
```

### SimConnect package installs 64bit dll, need 32bit dll located in folder, "SimConnect32bit"
```
$ cp SimConnect32bit/SimConnect.dll .venv/Lib/site-packages/SimConnect/SimConnect.dll
$ cp SimConnect32bit/SimConnect.py .venv/Lib/site-packages/SimConnect/SimConnect.py
```

### Quick check for Sim connection
Install SimConnect SDK, launch FSX and start a flight

```
Python 3.11.16 (main, Sep  1 2026, 14:14:59) [MSC v.1944 32 bit (Intel)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> from SimConnect import SimConnect, AircraftRequests
>>> sm = SimConnect()
>>> aq = AircraftRequests(sm, _time=0)
>>> aq.FuelData.get('ESTIMATED_FUEL_FLOW')
210.20999999999998
>>>
```

### Install as a kernel for use in jupyter notebook
Python 32-bit is needed for FSX SimConnect logging only.
Save the log as a csv and then use latest 64-bit python for generating report using Cartopy, Pandas, etc.

```
$ python -m ipykernel install --user --name my-32bit-env --display-name "Python 3.11 (32-bit)"
```

### Setup a environment for generating flight report


