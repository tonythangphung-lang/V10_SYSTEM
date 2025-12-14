def judge(radar, invariants):
    """
    Quyết định cuối cùng của Phase 1
    Trả về: OK | UNCERTAIN | REJECT
    """

    # Rule 1: rủi ro cao → loại
    if radar.get("risk_score", 0) >= 3:
        return "REJECT"

    # Rule 2: vi phạm bất biến → không chấm liều
    if not all(invariants.values()):
        return "UNCERTAIN"

    # Rule 3: có flag nhẹ → cần chuyên gia
    if radar.get("risk_score", 0) > 0:
        return "UNCERTAIN"

    # Rule 4: sạch → OK
    return "OK"
