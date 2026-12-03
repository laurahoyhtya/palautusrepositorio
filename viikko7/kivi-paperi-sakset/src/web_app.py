import os
from secrets import token_hex, token_urlsafe
from time import monotonic

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from kivi_paperi_sakset import SIIRTOJEN_NIMET
from pelin_tehdas import PELIMUODOT, luo_peli


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("FLASK_SECRET_KEY") or token_hex(32),
        GAME_SESSION_TTL_SECONDS=30 * 60,
    )
    if test_config is not None:
        app.config.update(test_config)

    app.extensions["kps_pelit"] = {}

    @app.before_request
    def siivoa_vanhentuneet_pelit():
        pelit = app.extensions["kps_pelit"]
        nyt = monotonic()
        aikaraja = app.config["GAME_SESSION_TTL_SECONDS"]

        for pelin_tunnus, pelisessio in tuple(pelit.items()):
            if nyt - pelisessio["viimeksi_kaytetty"] >= aikaraja:
                pelit.pop(pelin_tunnus, None)

        nykyinen = pelit.get(session.get("pelin_tunnus"))
        if nykyinen is not None:
            nykyinen["viimeksi_kaytetty"] = nyt

    def nykyinen_pelisessio():
        pelit = app.extensions["kps_pelit"]
        pelin_tunnus = session.get("pelin_tunnus")
        pelisessio = pelit.get(pelin_tunnus)

        if pelisessio is None:
            session.pop("pelin_tunnus", None)

        return pelisessio

    @app.get("/")
    def etusivu():
        return render_template("index.html", pelimuodot=PELIMUODOT)

    @app.post("/peli/aloita")
    def aloita_peli():
        pelimuoto = request.form.get("pelimuoto")
        if pelimuoto not in PELIMUODOT:
            abort(400)

        pelit = app.extensions["kps_pelit"]
        vanha_tunnus = session.get("pelin_tunnus")
        if vanha_tunnus is not None:
            pelit.pop(vanha_tunnus, None)

        peli = luo_peli(pelimuoto)
        if peli is None:
            abort(400)

        pelin_tunnus = token_urlsafe(24)
        pelit[pelin_tunnus] = {
            "peli": peli,
            "pelimuoto": pelimuoto,
            "ensimmainen_siirto": None,
            "viimeisin_kierros": None,
            "viimeksi_kaytetty": monotonic(),
        }
        session["pelin_tunnus"] = pelin_tunnus
        return redirect(url_for("nayta_peli"))

    @app.get("/peli")
    def nayta_peli():
        pelisessio = nykyinen_pelisessio()
        if pelisessio is None:
            flash("Aloita uusi peli valitsemalla pelimuoto.", "info")
            return redirect(url_for("etusivu"))

        nimi, _ = PELIMUODOT[pelisessio["pelimuoto"]]
        return render_template(
            "peli.html",
            pelisessio=pelisessio,
            pelimuodon_nimi=nimi,
            siirtojen_nimet=SIIRTOJEN_NIMET,
        )

    @app.post("/peli/siirto")
    def pelaa_siirto():
        pelisessio = nykyinen_pelisessio()
        if pelisessio is None:
            flash("Aloita ensin uusi peli.", "error")
            return redirect(url_for("etusivu"))

        peli = pelisessio["peli"]
        if peli.peli_ohi:
            flash("Peli on jo päättynyt. Aloita uusi peli.", "info")
            return redirect(url_for("nayta_peli"))

        siirto = request.form.get("siirto")
        if not peli.onko_ok_siirto(siirto):
            flash("Valitse siirroksi kivi, paperi tai sakset.", "error")
            return redirect(url_for("nayta_peli"))

        if peli.toinen_pelaaja_on_ihminen:
            if pelisessio["ensimmainen_siirto"] is None:
                pelisessio["ensimmainen_siirto"] = siirto
                flash("Siirrä vuoro toiselle pelaajalle.", "info")
            else:
                try:
                    pelisessio["viimeisin_kierros"] = peli.pelaa_kierros(
                        pelisessio["ensimmainen_siirto"], siirto
                    )
                except ValueError as error:
                    flash(str(error), "error")
                else:
                    pelisessio["ensimmainen_siirto"] = None
        else:
            try:
                pelisessio["viimeisin_kierros"] = peli.pelaa_kierros(siirto)
            except ValueError as error:
                flash(str(error), "error")

        return redirect(url_for("nayta_peli"))

    @app.post("/peli/lopeta")
    def lopeta_peli():
        pelin_tunnus = session.pop("pelin_tunnus", None)
        if pelin_tunnus is not None:
            app.extensions["kps_pelit"].pop(pelin_tunnus, None)

        flash("Peli päättyi.", "info")
        return redirect(url_for("etusivu"))

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=8000)
