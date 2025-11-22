######## Modulo che consente di sincronizzare un robot simulato o reale ########

#### Librerie ####
from robolink import *    # RoboDK API
from robodk import *      # Robot toolbox
import socket
import struct
import math

#### RTDE ####
import sys
sys.path.append(r'C:\HesuWork\07. TechSupport_Area (SharePoint)\Welding development')
import rtde.rtde as rtde
import rtde.rtde_config as rtde_config

#### API provider ####
RDK = Robolink()

# Retrieve all items and print their names
#### Parametri connessione ####
host = "192.168.230.128"

#### Oggetti della simulazione ####
robot = RDK.Item("UR3e")
gripper = RDK.Item("HWD-003353-8.0",4)
stato_gripper = 0


#### Negoziazione RTDE ####
con = rtde.RTDE(host, 30004)
con.connect()

if not con.send_output_setup(["target_q","output_int_register_0","output_int_register_1"], frequency=30):
    sys.exit()

TestData = con.send_input_setup(["input_int_register_0","input_int_register_1","input_int_register_2"],["INT32","INT32","INT32"])

#### Loop sincronizzazione ####
if not con.send_start():
    sys.exit()

#box0.Copy()
#boxes[0]=RDK.Paste(conveyor)
#boxes[0].setName(boxes_name[0])
#boxes[0].setVisible(True)
box_trig=True
var_trig = 1
var_trig12 = 0
var_trig22 = 0
grade_var=0
Box_var =0
TestData.input_int_register_0 = 0
TestData.input_int_register_1 = 0  
TestData.input_int_register_2 = 0         
con.send(TestData)

try:
    while True:
        state = con.receive()
        if state is not None:
            RDK.Render(False)
            robot.setJoints([x*180/math.pi for x in state.target_q])

            RDK.Render(True)
except KeyboardInterrupt:
    pass
##except:
##    print("Error occurred - closing syncronization")

con.send_pause()
con.disconnect()

