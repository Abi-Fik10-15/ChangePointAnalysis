from src.change_point_detection import generate_synthetic, detect_change_points
def test_detect_known_change_points():
    df = generate_synthetic(n=300, change_pts=[100, 200])
    cps = detect_change_points(df['value'].values, pen=5)
    assert any(abs(cp - 100) <= 5 for cp in cps), f"Expected cp near 100, got {cps}"
    assert any(abs(cp - 200) <= 5 for cp in cps), f"Expected cp near 200, got {cps}"
