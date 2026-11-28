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
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

import cartopy.crs as ccrs
import cartopy.feature as cfeature

import re


# %%
import shutil
shutil.copy('../acquiring/simDataq.csv', 'foo.csv')

# %%
# to create a csv log file, start FSX, then run the following command in the shell:
# $ python -m flightlog --output simDataq.csv --interval 1 --duration 3600


# %%
#df = pd.read_csv('simDataq_20261006Z1144.csv', header=[0,1])

df = pd.read_csv('foo.csv', header=[0,1])

# %%
df.columns

# %%
loc_columns = [columnName for columnName in df.columns if re.match('PLANE', columnName[0])] # or re.search("LATIT", columnName[0])]
df_loc = df[loc_columns]
df_loc

# %%
fuel_columns = [columnName for columnName in df.columns if re.match('FUEL_TOTAL', columnName[0])] # or re.search("LATIT", columnName[0])]
df_fuel = df[fuel_columns]
# df_fuel

# %%
wind_columns = [columnName for columnName in df.columns if re.search('AMBIENT_WIND', columnName[0])] # or re.search("LATIT", columnName[0])]
df_wind = df[wind_columns]
# df_wind

# %%
speed_columns = [columnName for columnName in df.columns if re.search('VELOCITY', columnName[0])] # or re.search("LATIT", columnName[0])]
df_speed = df[speed_columns]
# df_speed

# %%
zulu_columns = [columnName for columnName in df.columns if re.match('ZULU', columnName[0])]
df_zulu = df[zulu_columns]
df_zulu

# %%
df_zulu.columns = ["seconds", "weekday_number", "day", "month", "yearday_number", "year"]

# %%
df_plotting = pd.DataFrame()
df_plotting[('timestamp','datetime')] = pd.to_datetime(df_zulu[["year", "month", "day", "seconds"]])
df_plotting

# %%
df_fuel

# %%
df_combined = pd.concat([df_plotting, df_loc, df_fuel, df_wind, df_speed], axis=1)

# %%
df_combined.columns = pd.MultiIndex.from_tuples(df_combined.columns)


# %%
df_combined = df_combined.loc[:, ~df_combined.columns.duplicated()]

# %%
# address a NaN issue in longitude column
# Extract longitude column
lon = df_combined[('PLANE_LONGITUDE', 'Degrees')]

# Interpolate NaN values linearly
lon_filled = lon.interpolate(method='linear', limit_direction='both')

# Assign back to DataFrame
df_combined[('PLANE_LONGITUDE', 'Degrees')] = lon_filled

# %%
#[i for i in df.columns if re.search('VELOCITY_WORLD', i[0])]
df_combined[[('PLANE_ALTITUDE', 'Feet'), ('PLANE_ALT_ABOVE_GROUND', 'Feet'), ('VELOCITY_WORLD_Y', 'Feet per second')]]


# %%
# List of major cities (name, lat, lon)
cities = [
    ("New York", 40.7128, -74.0060),
    ("Los Angeles", 34.0522, -118.2437),
    ("Chicago", 41.8781, -87.6298),
    ("Dallas", 32.7767, -96.7970),
    ("Denver", 39.7392, -104.9903),
    ("Raleigh", 35.7796, -78.6382),
    ("Atlanta", 33.7490, -84.3880),
    ("Miami", 25.7617, -80.1918),
    ("Seattle", 47.6062, -122.3321),
    ("San Francisco", 37.7749, -122.4194),
    ("Boston", 42.3601, -71.0589),
    ("Houston", 29.7604, -95.3698),
    ("Phoenix", 33.4484, -112.0740),
    ("Philadelphia", 39.9526, -75.1652),
    ("Washington D.C.", 38.9072, -77.0369),
    ("Las Vegas", 36.1699, -115.1398),
    ("Orlando", 28.5383, -81.3792),
    ("Minneapolis", 44.9778, -93.2650),
    ("Detroit", 42.3314, -83.0458),
    ("Portland", 45.5051, -122.6750),
    ("Salt Lake City", 40.7608, -111.8910),
    ("San Diego", 32.7157, -117.1611),
    ("Baltimore", 39.2904, -76.6122),
    ("Charlotte", 35.2271, -80.8431),
    ("Indianapolis", 39.7684, -86.1581),
    ("Nashville", 36.1627, -86.7816),
    ("Kansas City", 39.0997, -94.5786),
    ("Cleveland", 41.4993, -81.6944),
    ("St. Louis", 38.6270, -90.1994),
    ("Milwaukee", 43.0389, -87.9065),
    ("Columbus", 39.9612, -82.9988),
    ("Cincinnati", 39.1031, -84.5120),
    ("Myrtle Beach", 33.6891, -78.8867),
    ("Savannah", 32.0809, -81.0912),
    ("Tampa", 27.9506, -82.4572),
    ("Jacksonville", 30.3322, -81.6557),
    ("New Orleans", 29.9511, -90.0715),
    ("Memphis", 35.1495, -90.0490),
    ("Louisville", 38.2527, -85.7585),
    ("Oklahoma City", 35.4676, -97.5164),
    ("Albuquerque", 35.0844, -106.6504),
    ("Anchorage", 61.2181, -149.9003),
    ("Columbia", 34.0007, -81.0348),
    ("Birmingham", 33.5186, -86.8104),
    ("Reno", 39.5296, -119.8138),
    ("Boise", 43.6150, -116.2023),
    ("Salt Lake City", 40.7608, -111.8910),
    ("Sacramento", 38.5816, -121.4944),
    ("San Jose", 37.3382, -121.8863),
    ("Oakland", 37.8044, -122.2711),
    ("Fresno", 36.7378, -119.7871),
    ("Long Beach", 33.7701, -118.1937),
    ("Anaheim", 33.8366, -117.9143),
    ("Santa Ana", 33.7455, -117.8677),
    ("Irvine", 33.6846, -117.8265),
    ("Wilmington, NC", 34.2257, -77.9447),
    ("Wilmington, DE", 39.7391, -75.5398),
    ("Providence", 41.8236, -71.4222),
    ("Hartford", 41.7658, -72.6734),
    ("Manchester", 42.9956, -71.4548),
    ("Portland, ME", 43.6591, -70.2568),
    ("Burlington", 44.4759, -73.2121),
    ("Montpelier", 44.2601, -72.5754)

    # Add more as needed
]



# %%
# Extract latitude and longitude columns
lat = df_combined[('PLANE_LATITUDE', 'Degrees')]
lon = df_combined[('PLANE_LONGITUDE', 'Degrees')]

# Compute bounds and padding
lat_min, lat_max = lat.min(), lat.max()
lon_min, lon_max = lon.min(), lon.max()

# Center and span
lat_center = (lat_min + lat_max) / 2
lon_center = (lon_min + lon_max) / 2
lat_span = lat_max - lat_min
lon_span = lon_max - lon_min
max_span = max(lat_span, lon_span)
padding = max_span * 0.2  # 20% padding

# Square extent
extent = [
    lon_center - max_span/2 - padding,
    lon_center + max_span/2 + padding,
    lat_center - max_span/2 - padding,
    lat_center + max_span/2 + padding
]

# Create the map
fig0 = plt.figure(figsize=(8, 8))
ax = plt.axes(projection=ccrs.PlateCarree())

# Set extent
ax.set_extent(extent, crs=ccrs.PlateCarree())

# Plot the course
ax.plot(lon, lat, marker='o', color='violet', label='Flight Path')

# Add map features
ax.coastlines()
ax.add_feature(cfeature.STATES, edgecolor='gray')
ax.add_feature(cfeature.RIVERS, edgecolor='blue')

# Label start and end points with timestamps
start_idx = 0
end_idx = len(lat) - 1
start_time = str(df_combined[('timestamp', 'datetime')].iloc[start_idx])
end_time = str(df_combined[('timestamp', 'datetime')].iloc[end_idx])

ax.plot(lon.iloc[start_idx], lat.iloc[start_idx], marker='o', color='green', markersize=8)
ax.text(lon.iloc[start_idx], lat.iloc[start_idx], f"Start\n{start_time}", fontsize=9, color='green', verticalalignment='bottom')

ax.plot(lon.iloc[end_idx], lat.iloc[end_idx], marker='o', color='red', markersize=8)
ax.text(lon.iloc[end_idx], lat.iloc[end_idx], f"End\n{end_time}", fontsize=9, color='red', verticalalignment='top')


ax.gridlines(draw_labels=True)
ax.set_title('Flight Course')

plt.legend()

# Filter cities within extent
for name, lat_c, lon_c in cities:
    if (extent[2] <= lat_c <= extent[3]) and (extent[0] <= lon_c <= extent[1]):
        ax.plot(lon_c, lat_c, marker='o', color='black', markersize=5)
        ax.text(lon_c, lat_c, name, fontsize=8, color='black', verticalalignment='bottom')

#plt.show()

# %%
[columnName for columnName in df.columns if re.search('WEIGHT', columnName[0])]


# %%
# determine departure and arrival airports based on the first and last non-null values in the AI_TRAFFIC_CURRENT_AIRPORT column
#df['AI_TRAFFIC_CURRENT_AIRPORT']
# doesn't work for my setup, they were all NaN

# so, let's use the first and last non-null values in the PLANE_LATITUDE and PLANE_LONGITUDE columns to determine the departure and arrival airports
locAirplane = df[['PLANE_LATITUDE', 'PLANE_LONGITUDE']]
startPt = locAirplane.loc[0]
endPt = locAirplane.loc[len(locAirplane)-1]

a = pd.read_csv('airports.csv')


a['proximity'] = a.apply(lambda row: ((row['Latitude'] - startPt['PLANE_LATITUDE'])**2 + (row['Longitude'] - startPt['PLANE_LONGITUDE'])**2)**0.5, axis=1)
a = a.sort_values(by='proximity')
departure_airport = a.iloc[0]['ICAO']


a['proximity'] = a.apply(lambda row: ((row['Latitude'] - endPt['PLANE_LATITUDE'])**2 + (row['Longitude'] - endPt['PLANE_LONGITUDE'])**2)**0.5, axis=1)
a = a.sort_values(by='proximity')
arrival_airport = a.iloc[0]['ICAO']

# %%
# Extract relevant columns
time = df_combined[('timestamp', 'datetime')]
flight_alt = df_combined[('PLANE_ALTITUDE', 'Feet')]
ground_alt = flight_alt - df_combined[('PLANE_ALT_ABOVE_GROUND', 'Feet')]

ground_speed = df_combined[('GROUND_VELOCITY', 'Knots')].fillna(0)

# Calculate time deltas in seconds
time_deltas = time.diff().dt.total_seconds().fillna(0)

# Convert ground speed from knots to nautical miles per second
ground_speed_nmps = ground_speed / 3600

# Calculate incremental distances and cumulative distance
incremental_distance = ground_speed_nmps * time_deltas
cumulative_distance = np.cumsum(incremental_distance)
cumulative_distance.iloc[end_idx]

# %%
PlaneInfo = {
    "Departure Airport": departure_airport,
    "Arrival Airport": arrival_airport,
    "Distance - approx integrated (nm)": cumulative_distance.iloc[end_idx],
    "Zulu Departure Time": str(df_combined[('timestamp', 'datetime')].iloc[start_idx]),
    "Zulu Arrival Time": str(df_combined[('timestamp', 'datetime')].iloc[end_idx]),
    "Total Flight Duration": str(df_combined[('timestamp', 'datetime')].iloc[end_idx] - df_combined[('timestamp', 'datetime')].iloc[start_idx]),
    "Total Fuel Consumed (lbs)": df_combined[('FUEL_TOTAL_QUANTITY_WEIGHT', 'Pounds')].iloc[start_idx] - df_combined[('FUEL_TOTAL_QUANTITY_WEIGHT', 'Pounds')].iloc[end_idx],
    "Total Fuel Consumed (gal)": df_combined[('FUEL_TOTAL_QUANTITY', 'Gallons')].iloc[start_idx] - df_combined[('FUEL_TOTAL_QUANTITY', 'Gallons')].iloc[end_idx],
    "Average Ground Speed (knots)": df_combined[('GROUND_VELOCITY', 'Knots')].mean(),
    "Max Altitude (ft)": df_combined[('PLANE_ALTITUDE', 'Feet')].max(),
    "Min Altitude (ft)": df_combined[('PLANE_ALTITUDE', 'Feet')].min(),
    "Departure Altitude (ft)": df_combined[('PLANE_ALTITUDE', 'Feet')].iloc[start_idx],
    "Arrival Altitude (ft)": df_combined[('PLANE_ALTITUDE', 'Feet')].iloc[end_idx],
    "FUEL_TOTAL_CAPACITY (gal)": df_combined[('FUEL_TOTAL_CAPACITY', 'Gallons')].iloc[0],
    "FUEL_WEIGHT_PER_GALLON (lbs)": (df_combined[("FUEL_TOTAL_QUANTITY_WEIGHT", "Pounds")]/df_combined[("FUEL_TOTAL_QUANTITY", "Gallons")]).iloc[start_idx],
    "MAX_GROSS_WEIGHT (lbs)": df[('MAX_GROSS_WEIGHT', 'Pounds')].iloc[0], #5524.0
    "EMPTY_WEIGHT (lbs)": df[('EMPTY_WEIGHT', 'Pounds')].iloc[0], #3911.0
    "Departure Weight (lbs)": df[('TOTAL_WEIGHT', 'Pounds')].iloc[start_idx],
    "Departure Fuel Weight (lbs)": df[('FUEL_TOTAL_QUANTITY_WEIGHT', 'Pounds')].iloc[start_idx],
    "Departure Fuel Quantity (gal)": df[('FUEL_TOTAL_QUANTITY', 'Gallons')].iloc[start_idx],
    "Arrival Weight (lbs)": df[('TOTAL_WEIGHT', 'Pounds')].iloc[end_idx],
    "Arrival Fuel Weight (lbs)": df[('FUEL_TOTAL_QUANTITY_WEIGHT', 'Pounds')].iloc[end_idx],
    "Arrival Fuel Quantity (gal)": df[('FUEL_TOTAL_QUANTITY', 'Gallons')].iloc[end_idx],
    "AIRSPEED_BARBER_POLE (kts)": df[('AIRSPEED_BARBER_POLE', 'Knots')].iloc[0] #223.0
}
# PlaneInfo

# %%
# df['ATC_TYPE', 'ATC_MODEL', 'ATC_ID', 'TITLE']
atc_columns = [columnName for columnName in df.columns if re.match('ATC', columnName[0]) or re.search("TITLE", columnName[0])]
atc_columns

# %%

ai_columns = [columnName for columnName in df.columns if re.match('AI_', columnName[0]) or re.search("TITLE", columnName[0])]
ai_columns
df[('AI_TRAFFIC_CURRENT_AIRPORT', 'String')]


# %%
for column in atc_columns:
    PlaneInfo[column[0]] = df[column].iloc[0]
for i in PlaneInfo:
    print(f"{i}: {PlaneInfo[i]}")


# %%
# Extract wind direction and speed columns
wind_dir = df_combined[('AMBIENT_WIND_DIRECTION', 'Degrees')]
wind_speed = df_combined[('AMBIENT_WIND_VELOCITY', 'Knots')]

# Extract plane heading and speed
plane_heading = df_combined[('PLANE_HEADING_DEGREES_TRUE', 'Radians')]*(180/np.pi)  # Convert radians to degrees

# Extract fuel consumed
fuel_onboard = df_combined[('FUEL_TOTAL_QUANTITY_WEIGHT', 'Pounds')] #.diff().fillna(0)
fuel_initial = df_combined[('FUEL_TOTAL_QUANTITY_WEIGHT', 'Pounds')].iloc[0]
fuel_consumed = fuel_initial - fuel_onboard


# Plotting
fig, axs = plt.subplots(5, 1, figsize=(12, 8), sharex=True)

# Distance plot
axs[0].plot(time, cumulative_distance, label='Cumulative Distance (NM)', color='green')
axs[0].set_ylabel('Distance (Nautical Miles)')
axs[0].legend()
axs[0].set_title('Cumulative Distance')
axs[0].grid(True)

# Altitude plot
axs[1].plot(time, flight_alt, label='Flight Altitude (ft)', color='blue')
axs[1].plot(time, ground_alt, label='Ground Altitude (ft)', color='orange')
axs[1].set_ylabel('Altitude (ft)')
axs[1].legend()
axs[1].set_title('Flight and Ground Altitude')
axs[1].grid(True)

# Wind direction plot
axs[2].plot(time, plane_heading, label='plane heading (deg)', color='brown')
axs[2].plot(time, wind_dir, label='Wind Direction (deg)', color='purple')
axs[2].set_ylim(0, 360)  # Set y-axis limits for direction to 0-360 degrees
axs[2].set_yticks(np.arange(0, 361, 90))  # Set y-axis ticks at every 45 degrees
axs[2].set_ylabel('Direction (Degrees)')
axs[2].legend()
axs[2].set_title('Plane and Wind Heading')
axs[2].grid(True)

# Wind speed plot
axs[3].plot(time, ground_speed, label='Plane Ground Speed (knots)', color='red')
axs3b = axs[3].twinx()  # Create a secondary y-axis for plane ground speed
axs3b.plot(time, wind_speed, label='Wind Speed (knots)', color='teal')
axs3b.set_ylim(bottom=0)  # Set minimum y-axis limit for wind speed to 0
axs3b.set_ylim(top=int(max(wind_speed)*1.2)+1)  # Set max y-axis limit for wind speed
axs[3].set_ylabel('Speed (Knots)')
axs[3].set_xlabel('Time')
axs[3].legend(loc='upper left')
axs3b.legend(loc='upper right')
axs[3].set_title('Plane and Wind Speed')
axs[3].grid(True)

# Fuel plot
axs[4].plot(time, fuel_consumed, label='Fuel Consumed (lbs)', color='magenta')
axs4b = axs[4].twinx()  # Create a secondary y-axis for fuel onboard
axs4b.plot(time, fuel_onboard, label='Fuel Onboard (lbs)', color='cyan')
axs4b.set_ylim(bottom=0)  # Set minimum y-axis limit for fuel onboard to 0

axs[4].set_ylabel('Weight (lbs)')
axs[4].set_xlabel('Time')
axs[4].legend(loc='upper left')
axs4b.legend(loc='upper right')
axs[4].set_title('Fuel')
axs[4].grid(True)

plt.tight_layout()
#plt.show()

# %%
'''
import plotly.graph_objs as go
from plotly.subplots import make_subplots

# Prepare data
ground_speed = df_combined[('GROUND_VELOCITY', 'Knots')].fillna(0)
wind_speed = df_combined[('AMBIENT_WIND_VELOCITY', 'Knots')].fillna(0)

# Create interactive figure with secondary y-axis
fig = make_subplots(specs=[[{"secondary_y": True}]])

fig.add_trace(
    go.Scatter(x=time, y=ground_speed, name='Ground Speed (knots)', line=dict(color='blue')),
    secondary_y=False,
)
fig.add_trace(
    go.Scatter(x=time, y=wind_speed, name='Wind Speed (knots)', line=dict(color='orange')),
    secondary_y=True,
)

fig.update_yaxes(title_text="Ground Speed (knots)", color='blue', secondary_y=False)
fig.update_yaxes(title_text="Wind Speed (knots)", color='orange', secondary_y=True, range=[0, wind_speed.max()*1.1])
fig.update_xaxes(title_text="Time")
fig.update_layout(title="Ground Speed and Wind Speed vs Time (Interactive)", legend=dict(x=0, y=1))

fig.show()
'''
print('DONE')

# %%
fig_summary, ax_summary = plt.subplots(figsize=(8.5, 11))
ax_summary.axis('off')
lines = [f"{i}: {PlaneInfo[i]}" for i in PlaneInfo]
summary_text = "\n".join(lines)
ax_summary.text(0,1, summary_text, fontsize=10, verticalalignment='top', horizontalalignment='left', family='monospace')

# %%
with PdfPages('flight_summary.pdf') as pdf:
    pdf.savefig(fig_summary, bbox_inches='tight')
    pdf.savefig(fig0, bbox_inches='tight')
    pdf.savefig(fig, bbox_inches='tight')

# %%
#df.to_csv('simDataq_20261006Z1144.csv', index=False)

# %%
#help(df.to_timestamp)


# %%
