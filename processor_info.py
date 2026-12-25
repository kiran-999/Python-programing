import psutil    
import platform

print("processor:", platform.processor())
print("architecture:", platform.machine())
print("physical cores:",psutil.cpu_count(logical=False))
print("logical cores:",psutil.cpu_count(logical=True))

Ram=psutil.virtual_memory()
print("total ram: ",Ram.total/(1024**3),"GB" )

hdd= psutil.disk_usage("/")
print("total disk size: ", hdd.total/(1024 ** 3), "gb")
print("free disk size: ", hdd.free/(1024 ** 3), "gb")
print("used disk size: ", hdd.used/(1024 ** 3), "gb")