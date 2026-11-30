'''
We are supposed to calculate total latency, cycles and CPI in the end for backup of dirty lines
'''
from common.Utility import convertStringClockFreqToInt

#calculating total latency for backup of dirty lines
#@param stat_file- path of stats.txt
def totalBackupLatency(stat_file):
    totalLatency=0
    with open(stat_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
            	continue
            line= line.split()
            if(len(line))<2:
            	print("length less than 2")
            	continue
            if line[0]=="system.cpu.dcache.dirtyBlocks":
            	'''
            	dirty write back latency to nvm per block is taken as 200ns
            	'''
            	totalLatency+=(int)line[1]*200
        return totalLatency

#important note: Latency is assumed to be in nano seconds
def convertLatencyToCycles(clockFreq,latency):
	#clock should be a string
	if type(clock) not str:
		raise TypeError("clock should be of str type")
	#clock is converted to int
	clockCycle=convertStringClockFreqToInt(clock)
	
	
       
    
