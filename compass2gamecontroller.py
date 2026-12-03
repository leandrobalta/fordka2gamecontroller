import can
import pywinctl as pwc
import time
from pynput.keyboard import Key, Controller
from dataclasses import dataclass
from threading import Thread

@dataclass
class CarController:
	# Controller state object
	throttle: int = 0
	brake: int = 0
	steering: int = 0

	def AsDictionary(this):
		return {
			"throttle": this.throttle,
			"brake":	this.brake,
			"steering": this.steering
		}

def CANThread(car: CarController):
	# MACOS:                       or 'serial'
	#with can.ThreadSafeBus(channel='fordka', interface='socketcan') as bus:
	with can.interface.Bus(interface='slcan', 
								channel='/dev/cu.usbserial-5B060119651', 
								tty_baudrate=115200, 
								bitrate=500000) as bus:
		for msg in bus:
			msg_handle(car, msg)	

	
def msg_handle(car: CarController, msg):
    if msg.arbitration_id == 0x0de:
        steer_low = msg.data[0]
        steer_high = msg.data[1]
        if steer_low >= 0x1C and steer_high > 0x50:
            car.steering = -1
        elif steer_low <= 0x1b and steer_high < 0xF0:
            car.steering = 1
        else:
            car.steering = 0

    if msg.arbitration_id == 0x0FA:
        pedals = msg.data[0]
        if pedals == 0x48:
            car.brake = 1
        else:
            car.brake = 0
                            
    if msg.arbitration_id == 0x0fb:
        pedals = msg.data[3]
        if (pedals & 0xF) == 4:
            car.throttle = 0
        else:
            car.throttle = 1


keyboard = Controller()
car = CarController()

can_thread = Thread(target=CANThread, args=(car,))
can_thread.daemon = True
can_thread.start()
 
while True:
	time.sleep(1 / 20)
	state=car.AsDictionary()
	if state["throttle"]:
		keyboard.press(Key.up)
	else:
		keyboard.release(Key.up)
	if state["brake"]:
		keyboard.press(Key.down)
	else:
		keyboard.release(Key.down)		
	if state["steering"] == -1:
		keyboard.press(Key.left)
	else:
		keyboard.release(Key.left)
	if state["steering"] == 1:
		keyboard.press(Key.right)
	else:
		keyboard.release(Key.right)
	
	print("throttle: [{}] | brake: [{}] | steering: [{}]".format(state["throttle"], state["brake"], state["steering"]))
	


