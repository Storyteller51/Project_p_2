from Z2 import *
if __name__ == "__main__":
    hub = SmartHomeHub()
    
    light = SmartLight("Лавовая лампа", brightness=40)
    thermostat = SmartThermostat("Термостат зала", target_temp=21.5)
    lock = SmartLock("Замочек к сердечку")
    
    for d in (light, thermostat, lock):
        hub.add_device(d)
    
    hub.turn_all_on()
    hub.report()
    
    light.set_brightness(20)
    thermostat.target_temp = 10.0
    
    hub.turn_all_off()
    hub.report()