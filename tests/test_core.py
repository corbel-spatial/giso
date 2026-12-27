import shapely

import giso


def test_init(tmp_data_file, test_data_url) -> None:
    g = giso.Giso(data_file=tmp_data_file, data_url=test_data_url)
    assert isinstance(g, giso.Giso)


def test_init_autoupdate(tmp_data_file, test_data_url):
    g = giso.Giso(data_file=tmp_data_file, data_url=test_data_url, autoupdate=True)
    assert isinstance(g, giso.Giso)


def test_update(g: giso.Giso) -> None:
    g.update()


def test_update_clear(g: giso.Giso) -> None:
    g.clear()


def test_update_overwrite(g: giso.Giso) -> None:
    g.update(overwrite=True)


def test_geocode(g: giso.Giso) -> None:
    assert isinstance(g.geocode("US-CA"), shapely.MultiPolygon)
    assert isinstance(giso.geocode("US-CA"), shapely.MultiPolygon)
    assert isinstance(g.geocode("US-PR"), shapely.MultiPolygon)
    assert isinstance(giso.geocode("US-PR"), shapely.MultiPolygon)
    assert isinstance(g.geocode("GB-LND"), shapely.Polygon)
    assert isinstance(giso.geocode("GB-LND"), shapely.Polygon)
    assert isinstance(g.geocode("SG-01"), shapely.Polygon)
    assert isinstance(giso.geocode("SG-01"), shapely.Polygon)
    assert g.geocode("") is None
    assert giso.geocode("") is None


def test_reverse_geocode(g: giso.Giso) -> None:
    assert g.reverse_geocode(-122.2483823, 37.8245529) == "US-CA"
    assert giso.reverse_geocode(-122.2483823, 37.8245529) == "US-CA"
    assert g.reverse_geocode(-66.5830656, 18.2698972) == "US-PR"
    assert giso.reverse_geocode(-66.5830656, 18.2698972) == "US-PR"
    assert g.reverse_geocode(-0.0891538, 51.5134394) == "GB-LND"
    assert giso.reverse_geocode(-0.0891538, 51.5134394) == "GB-LND"
    assert g.reverse_geocode(103.8455041, 1.2936855) == "SG-01"
    assert giso.reverse_geocode(103.8455041, 1.2936855) == "SG-01"
    assert g.reverse_geocode(0, 0) is None
    assert giso.reverse_geocode(0, 0) is None

    # String & format detection
    assert g.reverse_geocode(37.8245529, -122.2483823) == "US-CA"
    assert giso.reverse_geocode(37.8245529, -122.2483823) == "US-CA"
    assert g.reverse_geocode("37.824553N 122.248383W") == "US-CA"
    assert giso.reverse_geocode("37.824553N 122.248383W") == "US-CA"
    assert giso.reverse_geocode("10SEG6614786615") == "US-CA"
    assert giso.reverse_geocode("10S 566147 4186615") == "US-CA"
    assert giso.reverse_geocode("13S 532214 4307262") == "US-CO"
    assert giso.reverse_geocode((-122.2483823, 37.8245529)) == "US-CA"
    assert giso.reverse_geocode("-122.2483823", "37.8245529") == "US-CA"
    assert giso.reverse_geocode("invalid string") is None


def test_reverse_geocode_verbose(g: giso.Giso) -> None:
    r1 = g.reverse_geocode(-122.2483823, 37.8245529, True)
    assert isinstance(r1, dict)
    assert r1["iso_3166_2"] == "US-CA"

    r2 = giso.reverse_geocode(-122.2483823, 37.8245529, True)
    assert isinstance(r2, dict)
    assert r2["iso_3166_2"] == "US-CA"

    r3 = g.reverse_geocode("37.824553N 122.248383W", True)
    assert isinstance(r3, dict)
    assert r3["iso_3166_2"] == "US-CA"

    r4 = giso.reverse_geocode("37.824553N 122.248383W", verbose=True)
    assert isinstance(r4, dict)
    assert r4["iso_3166_2"] == "US-CA"
