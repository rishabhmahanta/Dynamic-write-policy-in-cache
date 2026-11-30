import m5 
from m5.objects import *

system= System()

#clock Info
system.clk_domain= SrcClockDomain()
system.clk_domain.clock='1GHz'
system.clk_domain.voltage_domain= VoltageDomain()

#memInfo
system.mem_mode='timing'
system.mem_ranges=[AddrRange('512MB')]

#cpu info
system.cpu=X86TimingSimpleCPU()

#memoryBus
system.membus= SystemXBar()

#connections of cpu to membus
system.cpu.icache_port = system.membus.cpu_side_ports
system.cpu.dcache_port = system.membus.cpu_side_ports

#CPU IO controller
system.cpu.createInterruptController()

#Connecting the PIO and interrupt ports to the memory bus is an x86-specific requirement. Other ISAs (e.g., ARM) do not require these 3 extra lines.
system.cpu.interrupts[0].pio = system.membus.mem_side_ports
system.cpu.interrupts[0].int_requestor = system.membus.cpu_side_ports
system.cpu.interrupts[0].int_responder = system.membus.mem_side_ports

#we need to connect a special port in the system up to the membus. This port is a functional-only port to allow the system to read and write memory.
system.system_port = system.membus.cpu_side_ports

#memory Controller
system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

#we set the CPU to use the process as it’s workload, and finally create the functional execution contexts in the CPU

binary = '/media/rishabh/New Volume/Personal_data/IITG_PHD/gem5_mamAssignment/tests/test-progs/hello/bin/x86/linux/hello'
# for gem5 V21 and beyond
system.workload = SEWorkload.init_compatible(binary)

process = Process()
process.cmd = [binary]
system.cpu.workload = process
system.cpu.createThreads()

#The final thing we need to do is instantiate the system and begin execution
root = Root(full_system = False, system = system)
m5.instantiate()
print("Beginning simulation!")
exit_event = m5.simulate()
print('Exiting @ tick {} because {}'.format(m5.curTick(), exit_event.getCause()))
