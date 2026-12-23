import unittest
from controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_pid_calculation(self):
        pid = PIDController(
            kp=2.0, ki=0.5, kd=0.1,
            setpoint=100
        )

        output = pid.calculate(80, 1.0)
        self.assertAlmostEqual(output, 52.0)

    def test_zero_error(self):
        pid = PIDController(
            kp=2.0, ki=0.5, kd=0.1,
            setpoint=100
        )

        output = pid.calculate(100, 1.0)
        self.assertAlmostEqual(output, 0.0)

    def test_output_limit(self):
        pid = PIDController(
            kp=10.0, ki=1.0, kd=0.0,
            setpoint=100,
            output_min=-100,
            output_max=100
        )

        output = pid.calculate(0, 1.0)
        self.assertEqual(output, 100)

    def test_anti_windup(self):
        pid = PIDController(
            kp=10.0, ki=1.0, kd=0.0,
            setpoint=100,
            output_min=-100,
            output_max=100
        )

        pid.calculate(0, 1.0)
        self.assertEqual(pid.integral, 0.0)

    def test_invalid_dt(self):
        pid = PIDController(
            kp=2.0, ki=0.5, kd=0.1,
            setpoint=100
        )

        with self.assertRaises(ValueError):
            pid.calculate(80, 0)


if __name__ == "__main__":
    unittest.main()
