from app.core.executive_ai.trust_calibration.trust_calibration_engine import TrustCalibrationEngine


result = TrustCalibrationEngine().calibrate()

print(result)

assert result["status"] == "trust_calibrated"

assert "trust" in result

print("PASS | Trust Calibration Engine")
