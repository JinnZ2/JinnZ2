#!/usr/bin/env python3
"""route_geom.py - shared route geometry for road_hazard.py (TN16) and pulloffs.py (TN18).
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (claude-opus-5-5) · TN16 / TN18 build · 2026-12-14 · co-authored, CC0

A route is an ordered list of points in ONE of two modes:
  geometry mode: every point has "lat" and "lon"; route miles are measured along the line from the first point
                 (plus "start_mile", default 0). Fire perimeters, detections and lat/lon positions need this mode.
  mile mode:     every point has "mile" only (posted mile, or miles from a sign). Items are placed by "mile";
                 anything given only as lat/lon is UNKNOWN on the route.
Distances use a local flat (equirectangular) approximation around the first point: good enough to rank places
along a corridor, not a survey. Side of road is LEFT / RIGHT of the direction of travel.
"""
import math

UNKNOWN = "UNKNOWN"
MI_PER_DEG_LAT = 69.0
MI_PER_DEG_LON_EQ = 69.172


class Route:
    def __init__(self, spec):
        pts = (spec or {}).get("points") or []
        if len(pts) < 1:
            raise ValueError("route needs at least one point")
        geo = [("lat" in p and "lon" in p) for p in pts]
        if all(geo):
            self.mode = "geometry"
        elif all("mile" in p for p in pts) and not any(geo):
            self.mode = "mile"
        else:
            raise ValueError("route points must ALL carry lat/lon (geometry mode) or ALL carry mile only (mile mode)")
        self.name = (spec or {}).get("name", UNKNOWN)
        self.points = pts
        if self.mode == "geometry":
            self.lat0, self.lon0 = float(pts[0]["lat"]), float(pts[0]["lon"])
            self.kx = MI_PER_DEG_LON_EQ * math.cos(math.radians(self.lat0))
            self.xy = [self.to_xy(p["lat"], p["lon"]) for p in pts]
            m = float((spec or {}).get("start_mile", 0))
            self.miles = [m]
            for a, b in zip(self.xy, self.xy[1:]):
                m += math.dist(a, b)
                self.miles.append(m)
        else:
            self.miles = [float(p["mile"]) for p in pts]

    def to_xy(self, lat, lon):
        return ((float(lon) - self.lon0) * self.kx, (float(lat) - self.lat0) * MI_PER_DEG_LAT)

    def locate(self, item):
        """(mile, offset_mi, side) for an item with "mile" or "lat"/"lon". UNKNOWN parts where the route mode or
        the item cannot say. side is LEFT / RIGHT of the direction of increasing mile."""
        if item.get("mile") is not None:
            return float(item["mile"]), item.get("offset_mi", UNKNOWN), item.get("side", UNKNOWN)
        if self.mode != "geometry" or item.get("lat") is None or item.get("lon") is None:
            return UNKNOWN, UNKNOWN, UNKNOWN
        return self.project(self.to_xy(item["lat"], item["lon"]))

    def project(self, p):
        if len(self.xy) == 1:
            return self.miles[0], round(math.dist(p, self.xy[0]), 3), UNKNOWN
        best = None
        for i, (a, b) in enumerate(zip(self.xy, self.xy[1:])):
            t, q = _foot(p, a, b)
            d = math.dist(p, q)
            if best is None or d < best[0]:
                cross = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
                side = "LEFT" if cross > 0 else "RIGHT" if cross < 0 else "ON_LINE"
                best = (d, self.miles[i] + t * (self.miles[i + 1] - self.miles[i]), side)
        d, mile, side = best
        return round(mile, 3), round(d, 3), side

    def segments_between(self, m_from, m_to):
        """Route segments (a, b, mile_a, mile_b) clipped to [min, max] of the two miles. Geometry mode only."""
        lo, hi = min(m_from, m_to), max(m_from, m_to)
        out = []
        for i, (a, b) in enumerate(zip(self.xy, self.xy[1:])):
            ma, mb = self.miles[i], self.miles[i + 1]
            if mb < lo or ma > hi or mb == ma:
                continue
            ta, tb = max(0.0, (lo - ma) / (mb - ma)), min(1.0, (hi - ma) / (mb - ma))
            out.append((_lerp(a, b, ta), _lerp(a, b, tb), ma + ta * (mb - ma), ma + tb * (mb - ma)))
        return out

    @property
    def end_mile(self):
        return self.miles[-1]

    @property
    def start_mile(self):
        return self.miles[0]


def _lerp(a, b, t):
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def _foot(p, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]
    L2 = vx * vx + vy * vy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / L2))
    return t, (a[0] + t * vx, a[1] + t * vy)


def point_in_polygon(p, poly):
    x, y, inside = p[0], p[1], False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def _seg_cross_t(a, b, c, d):
    """Parameter t on a->b where it crosses c->d, or None."""
    r = (b[0] - a[0], b[1] - a[1])
    s = (d[0] - c[0], d[1] - c[1])
    den = r[0] * s[1] - r[1] * s[0]
    if den == 0:
        return None
    t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / den
    u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / den
    return t if 0 <= t <= 1 and 0 <= u <= 1 else None


def _seg_dist(a, b, c, d):
    if _seg_cross_t(a, b, c, d) is not None:
        return 0.0
    return min(math.dist(a, _foot(a, c, d)[1]), math.dist(b, _foot(b, c, d)[1]),
               math.dist(c, _foot(c, a, b)[1]), math.dist(d, _foot(d, a, b)[1]))


def polygon_vs_route(route, poly_latlon, m_from, m_to):
    """Fire perimeter (list of [lat, lon]) against the route between two miles.
    Returns {"spans_road_at_mile": first mile ahead inside the perimeter or UNKNOWN,
             "min_distance_mi": nearest approach of the perimeter to that stretch}."""
    poly = [route.to_xy(la, lo) for la, lo in poly_latlon]
    if len(poly) < 3:
        raise ValueError("a perimeter needs at least three points")
    edges = list(zip(poly, poly[1:] + poly[:1]))
    first, dmin = None, None
    segs = route.segments_between(m_from, m_to)
    forward = m_to >= m_from
    if not forward:
        segs = [(b, a, mb, ma) for a, b, ma, mb in reversed(segs)]
    for a, b, ma, mb in segs:
        hits = []
        if point_in_polygon(a, poly):
            hits.append(0.0)
        for c, d in edges:
            t = _seg_cross_t(a, b, c, d)
            if t is not None:
                hits.append(t)
        if hits and first is None:
            first = round(ma + min(hits) * (mb - ma), 3)
        for c, d in edges:
            dd = _seg_dist(a, b, c, d)
            dmin = dd if dmin is None else min(dmin, dd)
    return {"spans_road_at_mile": UNKNOWN if first is None else first,
            "min_distance_mi": UNKNOWN if dmin is None else round(dmin, 3)}
