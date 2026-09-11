import serial
import struct
import time

class BNO080:
    def __init__(self, port, baud):
        self.ser = serial.Serial(port, baud, timeout=1)
        self._init_packet()
        self._features = {
            'rotation_vector': (0x05, 100)
        }
        self._enabled_features = []

    def _init_packet(self):
        # SH-2 packet configuration (see BNO080/085 datasheet)
        self.SHTP_HEADER_SIZE = 4
        self.SHTP_REPORT_ID_ROTATION_VECTOR = 0x05
        self.packet_buffer = bytearray(512)

    def enable_feature(self, feature):
        # Enable a sensor feature, e.g. rotation vector
        if feature not in self._features:
            raise ValueError("Unknown feature: {}".format(feature))
        report_id, interval = self._features[feature]
        self._send_feature_command(report_id, interval)
        self._enabled_features.append(feature)

    def _send_feature_command(self, report_id, interval):
        # This sends a packet to enable a feature
        # interval in ms
        feature_packet = struct.pack('<BBBBBBBBBB',
            0, 0,         # Feature Report subtype, reserved
            report_id,    # Feature Report ID
            0,            # Feature flags
            0, 0,         # Change sensitivity
            interval & 0xFF, (interval >> 8) & 0xFF,  # Report interval (100ms)
            0, 0          # Batch interval, reserved
        )
        packet_len = len(feature_packet) + self.SHTP_HEADER_SIZE
        header = struct.pack('<HH', packet_len, 2)  # 2 = Command Channel
        self.ser.write(header + feature_packet)
        time.sleep(0.01)  # Wait for command to take

    def get_quaternion(self):
        # Wait for a rotation vector report and parse quaternion
        while True:
            data = self.ser.read(512)
            if not data:
                continue
            # Find correct report packet
            if len(data) < self.SHTP_HEADER_SIZE:
                continue
            packet_len = struct.unpack('<H', data[:2])[0]
            channel = data[2]
            # Look for rotation vector report (ID 0x05)
            payload = data[self.SHTP_HEADER_SIZE:]
            if payload and payload[0] == self.SHTP_REPORT_ID_ROTATION_VECTOR:
                # Parse quaternion, fixed point
                q_i = struct.unpack('<hhhh', payload[1:9])
                # Convert to float (1.0f = 2^14)
                q = [i / (1 << 14) for i in q_i]
                # BNO080: w, x, y, z (order!)
                return (q[0], q[1], q[2], q[3])
            time.sleep(0.01)