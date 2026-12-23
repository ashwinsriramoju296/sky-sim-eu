"""EU upgrade for sky-sim-eu (fork of TUDelft-CNS-ATM/bluesky, MIT).

Separation checks used in ATM simulation: great circle distance, vertical
separation and a conflict test against the usual 5 NM / 1000 ft rule.

Pure Python. Run: python3 verify.py
"""
import math
import unittest

EARTH_NM = 3440.065


def distance_nm(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * EARTH_NM * math.asin(math.sqrt(a))


def vertical_sep_ft(alt1_ft, alt2_ft):
    return abs(alt1_ft - alt2_ft)


def is_conflict(a, b, horiz_nm=5.0, vert_ft=1000.0):
    """a and b are dicts with lat, lon, alt_ft."""
    h = distance_nm(a["lat"], a["lon"], b["lat"], b["lon"])
    v = vertical_sep_ft(a["alt_ft"], b["alt_ft"])
    return h < horiz_nm and v < vert_ft, round(h, 2), v


def closing_speed_kt(hdg1, spd1, hdg2, spd2):
    """Component of relative speed along the line of sight, in knots."""
    d = math.radians(hdg2 - hdg1)
    vx = spd1 - spd2 * math.cos(d)
    vy = spd2 * math.sin(d)
    return math.hypot(vx, vy)


class TestVerify(unittest.TestCase):
    def test_distance_same_point(self):
        self.assertEqual(distance_nm(25.0, 55.0, 25.0, 55.0), 0.0)

    def test_distance_one_degree_lat(self):
        self.assertAlmostEqual(distance_nm(25.0, 55.0, 26.0, 55.0), 60.0, places=1)

    def test_conflict_true(self):
        a = {"lat": 25.0, "lon": 55.0, "alt_ft": 35000}
        b = {"lat": 25.02, "lon": 55.0, "alt_ft": 35500}
        flag, h, v = is_conflict(a, b)
        self.assertTrue(flag)
        self.assertLess(h, 5)
        self.assertEqual(v, 500)

    def test_conflict_false_on_altitude(self):
        a = {"lat": 25.0, "lon": 55.0, "alt_ft": 35000}
        b = {"lat": 25.01, "lon": 55.0, "alt_ft": 37000}
        flag, _, _ = is_conflict(a, b)
        self.assertFalse(flag)

    def test_closing_speed_head_on(self):
        self.assertAlmostEqual(closing_speed_kt(0, 400, 180, 400), 800.0, places=2)
        self.assertAlmostEqual(closing_speed_kt(0, 400, 0, 400), 0.0, places=2)


if __name__ == "__main__":
    print("1 deg of latitude:", round(distance_nm(25, 55, 26, 55), 2), "NM")
    unittest.main(verbosity=2)
