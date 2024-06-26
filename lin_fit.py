# import libraries
import numpy as np
from netCDF4 import Dataset,date2num
import datetime
import pandas as pd
import xarray as xr
import cartopy.crs as ccrs
import netCDF4 as nc
import cartopy.feature as cfeature
import matplotlib.pyplot as plt
from netCDF4 import Dataset,date2num
import datetime
import numpy.ma as ma
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

path = '/home/senigalliesi/work/GRACE/'
file_nc = path+'CSR_GRACE_GRACE-FO_RL0602_Mascons_all-corrections.nc'
# Open NetCDF file using a with statement
with Dataset(file_nc, 'r') as ncin:
    longitude = ncin.variables['lon'][:]
    latitude = ncin.variables['lat'][:]
    CSR_lwe = ncin.variables['lwe_thickness'][:220, :, :]

file_nc = path+'GRC_dataset.nc'
# Open NetCDF file using a with statement
with Dataset(file_nc, 'r') as ncin:
    longitude = ncin.variables['lon'][:]
    latitude = ncin.variables['lat'][:]
    GRC_lwe = ncin.variables['lwe_thickness'][:220, :, :]
    scale_factor = ncin.variables['scale_factor'][:, :]
    GRC_lwe = ncin.variables['uncertainty'][:220, :]

    GRC_lwe = GRC_lwe[:,:,:] * scale_factor

file_nc = path+'GSFC_dataset.nc'
# Open NetCDF file using a with statement
with Dataset(file_nc, 'r') as ncin:
    longitude = ncin.variables['lon'][:]
    latitude = ncin.variables['lat'][:]
    GSFC_lwe = ncin.variables['lwe_thickness'][:220, :, :]    


lwe = (CSR_lwe + GRC_lwe + GSFC_lwe) / 3


a = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17]
b = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
c = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]

genm = [7,18,30,42,54,66,78,90,112,122,131,140,149,158,168,180,192,204]
GEN = np.zeros((18,720,1440))
shape = np.shape(genm)
for i,j in zip(genm,a):
    GEN[j,:,:]=lwe[i,:,:]



febm = [8,19,31,43,55,67,79,91,102,113,123,141,150,169,181,193,205]
FEB = np.zeros((17,720,1440))
shape = np.shape(febm)
for i,j in zip(febm,b):
    FEB[j,:,:]=lwe[i,:,:]


marm = [9,20,32,44,56,68,80,92,103,114,132,142,151,159,170,182,194,206]
MAR = np.zeros((18,720,1440))
shape = np.shape(marm)
for i,j in zip(marm,a):
    MAR[j,:,:]=lwe[i,:,:]


aprm = [0,10,21,33,45,57,69,81,93,104,115,124,133,143,160,171,183,195,207]
APR = np.zeros((19,720,1440))
shape = np.shape(aprm)
for i,j in zip(aprm,c):
    APR[j,:,:]=lwe[i,:,:]


magm = [1,11,22,34,46,58,70,82,94,105,125,134,144,152,161,172,184,196,208]
MAG = np.zeros((19,720,1440))
shape = np.shape(magm)
for i,j in zip(magm,c):
    MAG[j,:,:]=lwe[i,:,:]

gium = [23,35,47,59,71,83,95,116,126,135,153,162,163,173,185,197,209]
GIU = np.zeros((17,720,1440))
shape = np.shape(gium)
for i,j in zip(gium,b):
    GIU[j,:,:]=lwe[i,:,:]

lugm = [12,24,36,48,60,72,84,96,106,117,127,145,154,164,174,186,198,210]
LUG = np.zeros((18,720,1440))
shape = np.shape(lugm)
for i,j in zip(lugm,a):
    LUG[j,:,:]=lwe[i,:,:]

agom = [2,13,25,37,49,61,73,85,97,107,118,136,146,155,175,187,199,211]
AGO = np.zeros((18,720,1440))
shape = np.shape(agom)
for i,j in zip(agom,a):
    AGO[j,:,:]=lwe[i,:,:]

setm = [3,14,26,38,50,62,74,86,98,108,119,137,147,176,188,200,212]
SET = np.zeros((17,720,1440))
shape = np.shape(setm)
for i,j in zip(setm,b):
    SET[j,:,:]=lwe[i,:,:]


ottm = [4,15,27,39,51,63,75,87,99,109,128,138,165,177,189,201,213]
OTT = np.zeros((17,720,1440))
shape = np.shape(ottm)
for i,j in zip(ottm,b):
    OTT[j,:,:]=lwe[i,:,:]

novm = [5,16,28,40,52,64,76,88,100,110,120,129,139,156,166,178,190,202,214]
NOV = np.zeros((19,720,1440))
shape = np.shape(novm)
for i,j in zip(novm,c):
    NOV[j,:,:]=lwe[i,:,:]

dicm = [6,17,29,41,53,65,77,89,101,111,121,130,148,157,167,179,191,203,215]
DIC = np.zeros((19, 720, 1440))
shape = np.shape(dicm)
for i, j in zip(dicm, c):
    DIC[j, :, :] = lwe[i, :, :]

print('month averaging')

GEN_AVG=GEN.mean(0)
FEB_AVG=FEB.mean(0)
MAR_AVG=MAR.mean(0)
APR_AVG=APR.mean(0)
MAG_AVG=MAG.mean(0)
GIU_AVG=GIU.mean(0)
LUG_AVG=LUG.mean(0)
AGO_AVG=AGO.mean(0)
SET_AVG=SET.mean(0)
OTT_AVG=OTT.mean(0)
NOV_AVG=NOV.mean(0)
DIC_AVG=DIC.mean(0)

print('month subtraction')
anomalies = np.zeros((220,720,1440))
for i, j, k, l, n, m, t, r, p, x, z, s in zip(genm, febm, marm, aprm, magm, gium, lugm, agom, setm, ottm, novm, dicm):
    anomalies[i, :, :] = lwe[i, :, :] - GEN_AVG[:, :]
    anomalies[j, :, :] = lwe[j, :, :] - FEB_AVG[:, :]
    anomalies[k, :, :] = lwe[k, :, :] - MAR_AVG[:, :]
    anomalies[l, :, :] = lwe[l, :, :] - APR_AVG[:, :]
    anomalies[n, :, :] = lwe[n, :, :] - MAG_AVG[:, :]
    anomalies[m, :, :] = lwe[m, :, :] - GIU_AVG[:, :]
    anomalies[t, :, :] = lwe[t, :, :] - LUG_AVG[:, :]
    anomalies[r, :, :] = lwe[r, :, :] - AGO_AVG[:, :]
    anomalies[p, :, :] = lwe[p, :, :] - SET_AVG[:, :]
    anomalies[x, :, :] = lwe[x, :, :] - OTT_AVG[:, :]
    anomalies[z, :, :] = lwe[z, :, :] - NOV_AVG[:, :]
    anomalies[s, :, :] = lwe[s, :, :] - DIC_AVG[:, :]





jun_02 = np.zeros((1,720,1440))
jul_02 = np.zeros((1,720,1440))
x = [0,3]
x_june = 1
x_july = 2
for i in range(720):
    for j in range (1440):
        jun_02[0, i, j] = np.interp(x_june, x, anomalies[1:3,i,j])
        jul_02[0, i, j] = np.interp(x_july, x, anomalies[1:3, i, j])

jun_02[0,:,:] = jun_02[0,:,:] + GIU_AVG[:,:]
jul_02[0,:,:] = jul_02[0,:,:] + LUG_AVG[:,:]

jun_03 = np.zeros((1,720,1440))
x = [0,2]
x_june = 1
for i in range(720):
    for j in range (1440):
        jun_03[0,i,j] = np.interp(x_june, x, anomalies[11:13,i,j])

jun_03[0,:,:] = jun_03[0,:,:] + GIU_AVG[:,:]

gen_11 = np.zeros((1,720,1440))
x = [0,2]
x_gen = 1
for i in range(720):
    for j in range (1440):
        gen_11[0,i,j] = np.interp(x_gen, x, anomalies[101:103,i,j])

gen_11[0,:,:] = gen_11[0,:,:] + GEN_AVG[:,:]

june_11 = np.zeros((1,720,1440))
x = [0,2]
x_june = 1
for i in range(720):
    for j in range (1440):
        june_11[0,i,j] = np.interp(x_june, x, anomalies[105:107,i,j])

june_11[0,:,:] = june_11[0,:,:] + GIU_AVG[:,:]


may_12 = np.zeros((1,720,1440))
x = [0,2]
x_may = 1
for i in range(720):
    for j in range (1440):
        may_12[0,i,j] = np.interp(x_may, x, anomalies[115:117,i,j])

may_12[0,:,:] = may_12[0,:,:] + MAG_AVG[:,:]

oct_12 = np.zeros((1,720,1440))
x = [0,2]
x_oct = 1
for i in range(720):
    for j in range (1440):
        oct_12[0,i,j] = np.interp(x_oct, x, anomalies[119:121,i,j])

oct_12[0,:,:] = oct_12[0,:,:] + OTT_AVG[:,:]

mar_13= np.zeros((1,720,1440))
x = [0,2]
x_mar = 1
for i in range(720):
    for j in range (1440):
        mar_13[0,i,j] = np.interp(x_mar, x, anomalies[123:125,i,j])

mar_13[0,:,:] = mar_13[0,:,:] + MAR_AVG[:,:]

ago_13= np.zeros((1,720,1440))
set_13= np.zeros((1,720,1440))
x = [0,3]
x_ago = 1
x_set = 2
for i in range(720):
    for j in range (1440):
        ago_13[0,i,j] = np.interp(x_ago, x, anomalies[127:129,i,j])
        set_13[0, i, j] = np.interp(x_set, x, anomalies[127:129, i, j])

ago_13[0,:,:] = ago_13[0,:,:] + AGO_AVG[:,:]
set_13[0,:,:] = set_13[0,:,:] + SET_AVG[:,:]

feb_14= np.zeros((1,720,1440))
x = [0,2]
x_feb = 1
for i in range(720):
    for j in range (1440):
        feb_14[0,i,j] = np.interp(x_feb, x, anomalies[131:133,i,j])

feb_14[0,:,:] = feb_14[0,:,:] + FEB_AVG[:,:]

lug_14= np.zeros((1,720,1440))
x = [0,2]
x_lug = 1
for i in range(720):
    for j in range (1440):
        lug_14[0,i,j] = np.interp(x_lug, x, anomalies[135:137,i,j])

lug_14[0,:,:] = lug_14[0,:,:] + LUG_AVG[:,:]

dic_14= np.zeros((1,720,1440))
x = [0,2]
x_dic = 1
for i in range(720):
    for j in range (1440):
        dic_14[0,i,j] = np.interp(x_dic, x, anomalies[139:141,i,j])

dic_14[0,:,:] = dic_14[0,:,:] + DIC_AVG[:,:]

jun_15= np.zeros((1,720,1440))
x = [0,2]
x_jun = 1
for i in range(720):
    for j in range (1440):
        jun_15[0,i,j] = np.interp(x_jun, x, anomalies[144:146,i,j])

jun_15[0,:,:] = jun_15[0,:,:] + GIU_AVG[:,:]

oct_15 = np.zeros((1,720,1440))
nov_15 = np.zeros((1,720,1440))
x = [0,3]
x_oct = 1
x_nov = 2
for i in range(720):
    for j in range (1440):
        oct_15 [0,i,j] = np.interp(x_oct, x, anomalies[147:149,i,j])
        nov_15 [0, i, j] = np.interp(x_nov, x, anomalies[147:149, i, j])

oct_15[0,:,:] = oct_15[0,:,:] + OTT_AVG[:,:]
nov_15[0,:,:] = nov_15[0,:,:] + NOV_AVG[:,:]

apr_16= np.zeros((1,720,1440))
x = [0,2]
x_apr = 1
for i in range(720):
    for j in range (1440):
        apr_16[0,i,j] = np.interp(x_apr, x, anomalies[151:153,i,j])

apr_16[0,:,:] = apr_16[0,:,:] + APR_AVG[:,:]

set_16= np.zeros((1,720,1440))
oct_16= np.zeros((1,720,1440))
x = [0,3]
x_set = 1
x_oct = 2
for i in range(720):
    for j in range (1440):
        set_16[0,i,j] = np.interp(x_set, x, anomalies[155:157,i,j])
        oct_16[0, i, j] = np.interp(x_oct, x, anomalies[155:157, i, j])

set_16[0,:,:] = set_16[0,:,:] + SET_AVG[:,:]
oct_16[0,:,:] = oct_16[0,:,:] + OTT_AVG[:,:]

feb_17 = np.zeros((1,720,1440))
x = [0,2]
x_feb = 1
for i in range(720):
    for j in range (1440):
        feb_17[0,i,j] = np.interp(x_feb, x, anomalies[158:160,i,j])

feb_17[0,:,:] = feb_17[0,:,:] + FEB_AVG[:,:]

jul_17= np.zeros((1,720,1440))
aug_17= np.zeros((1,720,1440))
sep_17= np.zeros((1,720,1440))
oct_17= np.zeros((1,720,1440))
nov_17= np.zeros((1,720,1440))
dec_17= np.zeros((1,720,1440))
jen_18= np.zeros((1,720,1440))
feb_18= np.zeros((1,720,1440))
mar_18= np.zeros((1,720,1440))
apr_18= np.zeros((1,720,1440))
may_18= np.zeros((1,720,1440))
x = [0,12]
x_jul = 1
x_aug = 2
x_sep = 3
x_oct = 4
x_nov = 5
x_dic = 6
x_jen = 7
x_feb = 8
x_mar = 9
x_apr = 10
x_may = 11
for i in range(720):
    for j in range (1440):
        jul_17 [0, i, j] = np.interp(x_set, x, anomalies[162:164, i, j])
        aug_17 [0, i, j] = np.interp(x_oct, x, anomalies[162:164, i, j])
        sep_17 [0, i, j] = np.interp(x_set, x, anomalies[162:164, i, j])
        oct_17 [0, i, j] = np.interp(x_oct, x, anomalies[162:164, i, j])
        nov_17 [0, i, j] = np.interp(x_set, x, anomalies[162:164, i, j])
        dec_17 [0, i, j] = np.interp(x_oct, x, anomalies[162:164, i, j])
        jen_18 [0, i, j] = np.interp(x_set, x, anomalies[162:164, i, j])
        feb_18 [0, i, j] = np.interp(x_oct, x, anomalies[162:164, i, j])
        mar_18 [0, i, j] = np.interp(x_set, x, anomalies[162:164, i, j])
        apr_18 [0, i, j] = np.interp(x_oct, x, anomalies[162:164, i, j])
        may_18 [0, i, j] = np.interp(x_set, x, anomalies[162:164, i, j])

jul_17[0,:,:] = jul_17[0,:,:] + GIU_AVG[:,:]
aug_17[0,:,:] = aug_17[0,:,:] + AGO_AVG[:,:]
sep_17[0,:,:] = sep_17[0,:,:] + SET_AVG[:,:]
oct_17[0,:,:] = oct_17[0,:,:] + OTT_AVG[:,:]
nov_17[0,:,:] = nov_17[0,:,:] + NOV_AVG[:,:]
dec_17[0,:,:] = dec_17[0,:,:] + DIC_AVG[:,:]
jen_18[0,:,:] = jen_18[0,:,:] + GEN_AVG[:,:]
feb_18[0,:,:] = feb_18[0,:,:] + FEB_AVG[:,:]
mar_18[0,:,:] = mar_18[0,:,:] + MAR_AVG[:,:]
apr_18[0,:,:] = apr_18[0,:,:] + APR_AVG[:,:]
may_18[0,:,:] = may_18[0,:,:] + MAG_AVG[:,:]


ago_18= np.zeros((1,720,1440))
set_18= np.zeros((1,720,1440))
x = [0,3]
x_ago = 1
x_set = 2
for i in range(720):
    for j in range (1440):
        ago_18[0,i,j] = np.interp(x_ago, x, anomalies[155:157,i,j])
        set_18[0, i, j] = np.interp(x_set, x, anomalies[155:157, i, j])

ago_18[0,:,:] = ago_18[0,:,:] + AGO_AVG[:,:]
set_18[0,:,:] = set_18[0,:,:] + SET_AVG[:,:]

# Define the list of arrays to concatenate
arrays_to_concatenate = [    lwe[:2, :, :],
    jun_02,
    jul_02,
    lwe[2:12, :, :],
    jun_03,
    lwe[12:102, :, :],
    gen_11,
    lwe[102:106, :, :],
    june_11,
    lwe[106:116, :, :],
    may_12,
    lwe[116:120, :, :],
    oct_12,
    lwe[120:124, :, :],
    mar_13,
    lwe[124:128, :, :],
    ago_13,
    set_13,
    lwe[128:132, :, :],
    feb_14,
    lwe[132:136, :, :],
    lug_14,
    lwe[136:140, :, :],
    dic_14,
    lwe[140:145, :, :],
    jun_15,
    lwe[145:148, :, :],
    oct_15,
    nov_15,
    lwe[148:152, :, :],
    apr_16,
    lwe[152:156, :, :],
    set_16,
    oct_16,
    lwe[156:159, :, :],
    feb_17,
    lwe[159:163, :, :],
    jul_17,
    aug_17,
    sep_17,
    oct_17,
    nov_17,
    dec_17,
    jen_18,
    feb_18,
    mar_18,
    apr_18,
    may_18,
    lwe[163:165, :, :],
    ago_18,
    set_18,
    lwe[165:, :, :],
]

# Concatenate the arrays using a loop
lin_fit = arrays_to_concatenate[0]
print(np.shape(lin_fit))
for i in range(1, len(arrays_to_concatenate)):
    lin_fit = np.concatenate((lin_fit, arrays_to_concatenate[i]), axis=0)

#lwe_mean = np.zeros((21,720,1440))

#for i, year in enumerate(range(2002, 2023)):
#    start = (i * 12) + 1
#    end = start + 11
#    lwe_mean[i, :, :] = lin_fit[start:end+1, :, :].mean(0)

lwe_detrend = np.zeros((lin_fit.shape[0],lin_fit.shape[1],lin_fit.shape[2]))

for i in range(lwe_detrend.shape[0]):
	lwe_detrend[i,:,:]= lin_fit[i,:,:]

np.save(path+'ENSEMBLE_global', lwe_detrend)


dataout = np.load('/home/senigalliesi/work/GRACE/ENSEMBLE_global.npy')

#Define the dimensions
time_len = dataout.shape[0]
lat_len = dataout.shape[1]
lon_len = dataout.shape[2]

#Create the NetCDF4 file
dataset = nc.Dataset('ENSEMBLE_global.nc', 'w', format='NETCDF4')

# Create the dimensions
dataset.createDimension('lon', lon_len)
dataset.createDimension('lat', lat_len)
dataset.createDimension('time', time_len)

# Create the variable
lon_var = dataset.createVariable('lon', np.float32, ('lon',))
lat_var = dataset.createVariable('lat', np.float32, ('lat',))
time_var = dataset.createVariable('time', np.float64, ('time',))
var = dataset.createVariable('uncertainty', np.float64, ('time','lat','lon'))

# Assign values to the dimensions
lon_var[:] = np.linspace(0.125,359.875, lon_len)
lat_var[:] = np.linspace(-89.875,89.875, lat_len)

time_var[:] = np.linspace(1,time_len,time_len)
start_date = datetime(2002, 4, 1)
# Calculate the time values
time_values = [(start_date + relativedelta(months=j+1)).timestamp() for j in range(time_len)]
# Assign values to the time variable
time_var[:] = time_values


# Assign values to the V variable
var[:,:,:] = dataout[:,:,:]

lon_var.units = 'degrees_east'
lat_var.units = 'degrees_north'
time_var.units = 'seconds since 1970-01-01 00:00:00'
time_var.calendar = 'standard'
var.units = 'cm'


# Close the NetCDF4 file
dataset.close()
