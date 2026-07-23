class LED:
    def __init__(self, pin, brightness=0):
        self.pin = pin,

    def set_brightness(self, new_brightness):
        """ set the brightness of LED """
        self.brightness = new_brightness
        #set led through pin self.pin
        return