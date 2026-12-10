import concepts as c


def test_same_words_in_any_order_merge():
    counts = {"energy_of_photon": 1, "photon_energy": 3, "keplers_third_law": 1, "kepler_third_law": 2}
    a = c.cluster(counts)
    assert a == {"energy_of_photon": "photon_energy", "keplers_third_law": "kepler_third_law"}


def test_only_qualifier_words_merge():
    counts = {"wave_speed": 5, "wave_speed_equation": 2, "kinetic_energy": 4, "rotational_kinetic_energy": 3,
              "mass_defect": 2, "nuclear_mass_defect": 1}
    a = c.cluster(counts)
    assert a == {"wave_speed_equation": "wave_speed"}


def test_keep_separate_and_force_win():
    counts = {"wave_speed": 5, "wave_speed_equation": 2, "odd_name": 1}
    assert c.cluster(counts, keep_separate=[["wave_speed", "wave_speed_equation"]]) == {}
    assert c.cluster(counts, force={"odd_name": "wave_speed"}) == {"wave_speed_equation": "wave_speed", "odd_name": "wave_speed"}


def test_apply_aliases_keeps_order_and_drops_repeats():
    assert c.apply_aliases(["a_b", "x_y", "a_b_law"], {"a_b_law": "a_b"}) == ["a_b", "x_y"]


def test_ai_proposals_are_checked(monkeypatch, tmp_path):
    monkeypatch.setattr(c, "AI_CACHE", tmp_path / "cache.json")
    from types import SimpleNamespace as NS
    import json

    class Fake:
        messages = None
        def __init__(self):
            self.messages = self
        def create(self, **kw):
            body = {"groups": [{"canonical": "mass_defect", "aliases": ["nuclear_mass_defect", "made_up_name"]},
                               {"canonical": "not_a_name", "aliases": ["wave_speed"]},
                               {"canonical": "a_b", "aliases": ["a_b_c"]}, {"canonical": "a_b_c", "aliases": ["a_b_d"]}]}
            return NS(content=[NS(type="text", text=json.dumps(body))])

    counts = {"mass_defect": 3, "nuclear_mass_defect": 1, "wave_speed": 2, "a_b": 1, "a_b_c": 1, "a_b_d": 1}
    got = c.ai_aliases(Fake(), counts)
    assert got["nuclear_mass_defect"] == "mass_defect" and "made_up_name" not in got and "wave_speed" not in got
    assert got["a_b_d"] == "a_b" and got["a_b_c"] == "a_b"                      # chains are resolved
