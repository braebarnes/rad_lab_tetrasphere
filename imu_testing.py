from imu_class import IMU  # If class is in imu.py
import time

def main():
    imu = IMU(serial_port='/dev/serial0')
    try:
        while True:
            roll, pitch, yaw = imu.read_data()
            print(f"Roll: {roll:.2f}, Pitch: {pitch:.2f}, Yaw: {yaw:.2f}")
            time.sleep(0.1)  # 10Hz rate, adjust as desired
    except KeyboardInterrupt:
        print("\nTest stopped.")
    finally:
        imu.close()

if __name__ == '__main__':
    main()