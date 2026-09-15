import serial
import struct

class IMU:
    PACKET_SIZE = 19
    HEADER = b'\xAA\xAA'

    def __init__(self, serial_port='/dev/serial0', baudrate=115200, timeout=1):
        self.ser = serial.Serial(serial_port, baudrate=baudrate, timeout=timeout)
        self.ser.reset_input_buffer()  # Clear serial buffer on startup

    def _parse_packet(self, packet):
        idx = packet[2]
        yaw, = struct.unpack('<h', packet[3:5])
        pitch, = struct.unpack('<h', packet[5:7])
        roll, = struct.unpack('<h', packet[7:9])
        # Convert to real values as per datasheet
        yaw_deg = yaw * 0.01
        pitch_deg = pitch * 0.01
        roll_deg = roll * 0.01
        return roll_deg, pitch_deg, yaw_deg

    def read_data(self):
        self.ser.reset_input_buffer()  # Clear serial monitor/buffer
        while True:
            byte = self.ser.read(1)
            if not byte or byte[0] != 0xAA:
                continue
            second = self.ser.read(1)
            if not second or second[0] != 0xAA:
                continue
            rest = self.ser.read(self.PACKET_SIZE - 2)
            if len(rest) != self.PACKET_SIZE - 2:
                continue
            packet = self.HEADER + rest
            try:
                roll, pitch, yaw = self._parse_packet(packet)
                return roll, pitch, yaw
            except Exception:
                continue  # If parse fails, try again

    def close(self):
        self.ser.close()

# Usage example:
if __name__ == '__main__':
    imu = IMU(serial_port='/dev/serial0')
    try:
        roll, pitch, yaw = imu.read_data()
        print(f"Roll: {roll:.2f}, Pitch: {pitch:.2f}, Yaw: {yaw:.2f}")
    finally:
        imu.close()