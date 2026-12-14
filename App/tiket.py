def add_ticket(tickets, tid, text):
    # Validasi ID dan deskripsi tiket
    if not isinstance(tid, str) or not tid.strip():
        return False

    if not isinstance(text, str) or not text.strip():
        return False

    # Mencegah ID tiket yang sudah digunakan
    if tid in tickets:
        return False

    # Menambahkan tiket baru
    tickets[tid] = text
    return True
