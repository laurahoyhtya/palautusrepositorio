import unittest

from tekoaly_parannettu import TekoalyParannettu
from web_app import create_app


class GameSessionExpiryTests(unittest.TestCase):
    def test_idle_game_session_expires_on_next_request(self):
        app = create_app(
            {
                "TESTING": True,
                "SECRET_KEY": "test-secret",
                "GAME_SESSION_TTL_SECONDS": 0,
            }
        )
        client = app.test_client()
        pelit = app.extensions["kps_pelit"]

        response = client.post("/peli/aloita", data={"pelimuoto": "a"})

        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(pelit), 1)

        client.get(response.headers["Location"])

        self.assertEqual(pelit, {})


class ImprovedAiTests(unittest.TestCase):
    def test_counters_the_most_common_observed_next_move(self):
        ai = TekoalyParannettu(10)
        for siirto in ("k", "p", "k", "p", "k"):
            ai.aseta_siirto(siirto)

        self.assertEqual(ai.anna_siirto(), "s")

    def test_forgets_transitions_outside_its_memory_window(self):
        ai = TekoalyParannettu(3)
        for siirto in ("k", "p", "k"):
            ai.aseta_siirto(siirto)
        self.assertEqual(ai.anna_siirto(), "s")

        ai.aseta_siirto("s")
        ai.aseta_siirto("k")

        self.assertEqual(ai.anna_siirto(), "k")


if __name__ == "__main__":
    unittest.main()