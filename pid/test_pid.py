import unittest
from controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional_integral_derivative(self):
        pid = PIDController(
            kp=2.0,
            ki=0.5,
            kd=0.1,
            setpoint=100
        )

        output = pid.calculate(measurement=80, dt=1.0)

        self.assertAlmostEqual(output, 52.0)

    def test_zero_error(self):
        pid = PIDController(
            kp=2.0,
            ki=0.5,
            kd=0.1,
            setpoint=100
        )

        output = pid.calculate(measurement=100, dt=1.0)

        self.assertAlmostEqual(output, 0.0)


if __name__ == "__main__":
    unittest.main()
