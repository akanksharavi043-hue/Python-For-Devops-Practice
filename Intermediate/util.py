#to check disk space

#Importing a library into your code
import os 
print(os.system("wmic logicaldisk get size,freespace,caption"))

#Get last boot-up time
print(os.system("wmic os get lastbootuptime"))

#Show total and free memory
print(os.system("wmic os get FreePhysicalMemory,TotalVisibleMemorySize /Value"))

print(os.system("systeminfo"))