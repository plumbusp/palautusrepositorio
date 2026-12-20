import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app({
        "TESTING": True,
        "games": {},
    })
    with app.test_client() as test_client:
        yield test_client


def test_start_page_offers_game_modes(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Tekoälyä vastaan" in response.get_data(as_text=True)
    assert "Kaksi pelaajaa" in response.get_data(as_text=True)


def test_two_player_round_updates_score(client):
    client.post("/new", data={"mode": "kaksinpeli"})
    response = client.post(
        "/move",
        data={"first_move": "k", "second_move": "p"},
        follow_redirects=True,
    )

    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "0</strong> - <strong>1" in page
    assert "Kierroksia: 1" in page


def test_ai_round_uses_existing_ai_and_score_logic(client):
    client.post("/new", data={"mode": "tekoaly"})
    response = client.post(
        "/move",
        data={"first_move": "k"},
        follow_redirects=True,
    )

    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Tietokone valitsi:" in page
    assert "Kierroksia: 1" in page


@pytest.mark.parametrize(
    ("first_move", "second_move"),
    [
        ("x", "k"),
        ("k", "x"),
    ],
)
def test_invalid_move_ends_two_player_game(client, first_move, second_move):
    client.post("/new", data={"mode": "kaksinpeli"})
    response = client.post(
        "/move",
        data={"first_move": first_move, "second_move": second_move},
        follow_redirects=True,
    )

    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Virheellinen siirto. Peli päättyi." in page
    assert "Kierroksia: 0" in page
    assert "Pelaa kierros" not in page


@pytest.mark.parametrize(
    ("first_move", "second_move", "winner"),
    [
        ("k", "s", "Ensimmäinen pelaaja voitti!"),
        ("k", "p", "Toinen pelaaja voitti!"),
    ],
)
def test_game_ends_when_either_player_reaches_five_wins(
    client, first_move, second_move, winner
):
    client.post("/new", data={"mode": "kaksinpeli"})
    for _ in range(5):
        response = client.post(
            "/move",
            data={"first_move": first_move, "second_move": second_move},
            follow_redirects=True,
        )

    page = response.get_data(as_text=True)
    assert winner in page
    assert "Kierroksia: 5" in page
    assert "Pelaa kierros" not in page

    response = client.post(
        "/move",
        data={"first_move": first_move, "second_move": second_move},
        follow_redirects=True,
    )
    page = response.get_data(as_text=True)
    assert "Kierroksia: 5" in page
    assert "Pelaa kierros" not in page
