class PIDController:
    """PID controller sederhana untuk pengendalian robot."""

    def __init__(self, kp, setpoint):
        self.kp = kp
        self.setpoint = setpoint

    def calculate(self, measurement):
        error = self.setpoint - measurement
        output = self.kp * error
        return output


if __name__ == "__main__":
    pid = PIDController(kp=2.0, setpoint=100)
    measurement = 80

    output = pid.calculate(measurement)

    print("PID Proportional Controller")
    print(f"Setpoint   : {pid.setpoint}")
    print(f"Pengukuran : {measurement}")
    print(f"Output     : {output}")
