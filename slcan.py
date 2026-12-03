import can

# /dev/cu.usbserial-5B060119651
# /dev/cu.usbserial-5B060111751
# /dev/cu.usbserial-5B150592571

def fordka():
    # Tente adicionar o bitrate (ex: 500k) além do baudrate da porta
    while True:
        try:
            with can.interface.Bus(interface='slcan', 
                                channel='/dev/cu.usbserial-5B060119651', 
                                tty_baudrate=115200, 
                                bitrate=500000) as bus:
                for msg in bus:
                    #)
                    # if msg.arbitration_id == 0x07e:
                    #     print(f"steering data: [{msg.data}]")
                    #     steer = msg.data[0]
                    #     print(f"steer: [{steer:02x}]")
                    #     if steer >= 0x7D:
                    #         print("STEERING LEFT")
                    #     elif steer <= 0x7A:
                    #         print("STEERING RIGHT")
                    #     else:
                    #         print("STEERING CENTER")
                    # if msg.arbitration_id == 0x165:
                    #     print(f"brake data: [{msg.data}]")
                    #     brake = msg.data[0]
                    #     print(f"brake: [{brake:02x}]")
                    #     print(f"BRAKE {'ON' if brake == 0x20 else 'OFF'}")
                    if msg.arbitration_id == 0x165:
                        #print(f"throttle data [{msg.data}]")
                        pedals = msg.data[0]
                        #print(f"throttle: [{throttle:02x}]")
                        if pedals == 0x20:
                            print("BRAKE ON")
                        elif pedals == 0x50:
                            print("THROTTLE ON")
                        elif pedals == 0x60:
                            print("THROTTLE AND BRAKE ON")
                        else:
                            print("PEDALS OFF")
                            
        except KeyboardInterrupt:
            print("Programa interrompido pelo usuário.")
            exit(0)
        except Exception as e:
            print(f"Erro: {e}")
            
def compass():
    # Tente adicionar o bitrate (ex: 500k) além do baudrate da porta
    while True:
        try:
            with can.interface.Bus(interface='slcan', 
                                channel='/dev/cu.usbserial-5B060119651', 
                                tty_baudrate=115200, 
                                bitrate=500000) as bus:
                for msg in bus:                
                    if msg.arbitration_id == 0x0de:
                        #print(f"steering data: [{msg.data}]")
                        steer_low = msg.data[0]
                        steer_high = msg.data[1]
                        print(f"steer low: [{steer_low:02x}] | steer high: [{steer_high:02x}]")
                        # if (steer_low == 0x1b and steer_high >= 0xF0) and (steer_low == 0x1C and steer_high <= 0x20):
                        #     print("STEERING CENTER")
                        if steer_low >= 0x1C and steer_high > 0x50:
                            print("STEERING LEFT")
                        elif steer_low <= 0x1b and steer_high < 0xF0:
                            print("STEERING RIGHT")
                        else:
                            print("STEERING CENTER")
                            
                    if msg.arbitration_id == 0x0FA and 1==0:
                        pedals = msg.data[0]
                        if pedals == 0x48:
                            print("BRAKE ON")
                        else:
                            print("BRAKE OFF")
                            
                    if msg.arbitration_id == 0x0fb and 1==0:
                        #print(f"throttle data [{msg.data}]")
                        pedals = msg.data[3]
                        if (pedals & 0xF) == 4:
                            print("THROTTLE OFF")
                        else:
                            print("THROTTLE ON")
                    
                            
        except KeyboardInterrupt:
            print("Programa interrompido pelo usuário.")
            exit(0)
        except Exception as e:
            print(f"Erro: {e}")
        
        

if __name__ == "__main__":
    #fordka()
    compass()