# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.7
#   kernelspec:
#     display_name: Python 3.11 (32-bit) v2
#     language: python
#     name: my-py32_2-env
# ---

# %% [markdown]
# # Dev data acquisition using SimConnect

# %%
import csv
#import pandas as pd

import time
import os
import shutil
from SimConnect import SimConnect, AircraftRequests
#import cartopy
#import re

sm=SimConnect()

aq=AircraftRequests(sm,_time=0)


# %%
def acquireSample(aq):
    values = [];
    
    iSig = 0
    for j in range(20):
        for i in aq.list[j].list:
            if "index" in i:
                i = i[:-5] + "1"
            iSig += 1
            sig = aq.find(i)
            try:
                value = sig.value.decode("utf-8")
            except: 
                value = str(sig.value)
            unit = sig.definitions[0][1].decode("utf-8")
            values.append(value)
    if iSig!=830:
        print(f"warning: acquired {iSig} signals, expected 830")  
    return values


# %%
# create a csv log of simulation
'''
Microsoft Flight Simulator Flight Plan
Raleigh-Durham Intl -> Myrtle Beach Intl
Distance: 132.6 nm
Estimated fuel burn: 23.9 gal / 143.5 lb
Estimated time en route: 0:40 Not For Operational Use Waypoints Route Alt (ft) Hdg Distance GS (kts) Fuel (gal/lb) Time off 
Leg 141.8 0:00 
KRDU Rem Est Est ETE 
132.6 Act Act ATE 
KMYR
(airport) -D-> 25 192 132.6 194 23.9 / 143.5 0:40 
0.0     /     


'''
if __name__=="__main__":
    shutil.copy("simDataqHeader.csv", "simDataq.csv") 

    INTERVAL_SECONDS = 300  # 5 minutes

    print("Sampling started. Press Ctrl+C to stop and save...")

    try:
        while True:
            loop_start = time.monotonic()
            new_row = acquireSample(aq)
            with open('simDataq.csv', mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                
                #writer.writerow(names)
                #writer.writerow(units)
                writer.writerow(new_row)
    
            '''    
            # Capture timestamp and sample each SimVar
            sample = {"Timestamp": datetime.now().isoformat()}
            for var in variables:
                sample[var] = aq.get(var)
                
            records.append(sample)
            print(f"[{sample['Timestamp']}] Alt: {sample['PLANE_ALTITUDE']} ft | IAS: {sample['AIRSPEED_INDICATED']} kts")
            '''
    
            # Sleep for the remainder of the 5-minute interval to prevent time drift
            elapsed = time.monotonic() - loop_start
            sleep_time = max(0, INTERVAL_SECONDS - elapsed)
            time.sleep(sleep_time)
    
    except KeyboardInterrupt:
        print("\nStopping sampler...")
    
    finally:
        # 2. Close the SimConnect connection cleanly
        sm.exit()


# %%
