class PIDController:
    """PID controller sederhana untuk pengendalian robot."""

    def __init__(self, kp, ki, kd, setpoint):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint

        self.integral = 0.0
        self.previous_error = 0.0

    def calculate(self, measurement, dt):
        error = self.setpoint - measurement

        self.integral += error * dt
        derivative = (error - self.previous_error) / dt

        output_p = self.kp * error
        output_i = self.ki * self.integral
        output_d = self.kd * derivative

        output = output_p + output_i + output_d

        self.previous_error = error

        return output


if __name__ == "__main__":
    pid = PIDController(
        kp=2.0,
        ki=0.5,
        kd=0.1,
        setpoint=100
    )

    measurement = 80
    dt = 1.0

    output = pid.calculate(measurement, dt)

    print("PID Controller")
    print(f"Setpoint   : {pid.setpoint}")
    print(f"Pengukuran : {measurement}")
    print(f"Output     : {output:.2f}")
