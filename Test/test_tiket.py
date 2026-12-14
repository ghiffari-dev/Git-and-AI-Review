from App.tiket import add_ticket


def test_ticket_baru():
    """Kode benar: tiket baru berhasil dibuat."""
    tickets = {}

    result = add_ticket(tickets, "T-001", "Internet bermasalah")

    assert result is True
    assert tickets["T-001"] == "Internet bermasalah"


def test_duplicate_id():
    """Mendeteksi bug: tiket lama tertimpa."""
    tickets = {"T-001": "Internet bermasalah"}

    result = add_ticket(tickets, "T-001", "WiFi mati")

    assert tickets["T-001"] == "Internet bermasalah"


def test_empty_description():
    """Mendeteksi bug: deskripsi kosong diterima."""
    tickets = {}

    result = add_ticket(tickets, "T-002", "")

    assert result is False
    assert "T-002" not in tickets
