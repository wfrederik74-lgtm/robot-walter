class PIDController:
    """PID controller dengan fitur anti-windup."""

    def __init__(self, kp, ki, kd, setpoint,
                 output_min=-100, output_max=100):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint

        self.output_min = output_min
        self.output_max = output_max

        self.integral = 0.0
        self.previous_error = 0.0

    def calculate(self, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = self.setpoint - measurement
        derivative = (error - self.previous_error) / dt

        output_p = self.kp * error
        output_d = self.kd * derivative

        # Hitung integral sementara
        candidate_integral = self.integral + error * dt
        candidate_i = self.ki * candidate_integral

        # Anti-windup: hentikan integrasi jika saturasi
        candidate_output = output_p + candidate_i + output_d

        if (
            self.output_min <= candidate_output <= self.output_max
            or (candidate_output > self.output_max and error < 0)
            or (candidate_output < self.output_min and error > 0)
        ):
            self.integral = candidate_integral

        output_i = self.ki * self.integral
        output = output_p + output_i + output_d

        output = max(self.output_min, min(self.output_max, output))

        self.previous_error = error

        return output


if __name__ == "__main__":
    pid = PIDController(
        kp=2.0,
        ki=0.5,
        kd=0.1,
        setpoint=100,
        output_min=-100,
        output_max=100
    )

    measurement = 80
    output = pid.calculate(measurement, 1.0)

    print("PID Controller dengan Anti-Windup")
    print(f"Setpoint   : {pid.setpoint}")
    print(f"Pengukuran : {measurement}")
    print(f"Output     : {output:.2f}")
