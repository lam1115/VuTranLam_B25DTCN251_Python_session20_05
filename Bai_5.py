import logging

logging.basicConfig(
    filename="fantasy_league.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

players = [
    {
        "player_id": "T101",
        "name": "Faker",
        "market_value": 5000,
        "fan_tokens": 1500,
        "match_points": 0,
        "form_multiplier": 1.0
    },
    {
        "player_id": "GEN01",
        "name": "Chovy",
        "market_value": 4800,
        "fan_tokens": 800,
        "match_points": 500,
        "form_multiplier": 1.2
    },
    {
        "player_id": "DRX01",
        "name": "Deft",
        "market_value": 3000,
        "fan_tokens": 0,
        "match_points": 0,
        "form_multiplier": 0.8
    }
]


def find_player_by_id(
    player_list: list,
    player_id: str
) -> int:
    """
    Tìm vị trí tuyển thủ theo ID.
    """

    for index, player in enumerate(player_list):
        if player.get("player_id", "").upper() == player_id:
            return index

    return -1


def get_investment_status(
    fan_tokens: int
) -> str:
    """
    Xác định trạng thái đầu tư.
    """

    if fan_tokens == 0:
        return "Chưa có người đầu tư"

    if fan_tokens <= 1000:
        return "Đang thu hút"

    return "Tuyển thủ Hot"


def display_market(
    player_list: list
) -> None:
    """
    Hiển thị sàn giao dịch tuyển thủ.
    """

    if player_list == []:
        print(
            "Sàn giao dịch hiện chưa có tuyển thủ nào."
        )
        return

    print("\n--- SÀN GIAO DỊCH TUYỂN THỦ ---")

    print(
        f'{"ID":<10} | '
        f'{"Tên":<15} | '
        f'{"Giá trị":<12} | '
        f'{"Token":<10} | '
        f'{"Điểm":<10} | '
        f'{"Hệ số":<8} | '
        f'{"Trạng thái"}'
    )

    print("-" * 110)

    for player in player_list:

        fan_tokens = player.get(
            "fan_tokens",
            0
        )

        print(
            f'{player.get("player_id", "Unknown"):<10} | '
            f'{player.get("name", "Unknown"):<15} | '
            f'{player.get("market_value", 0):<12,} | '
            f'{fan_tokens:<10,} | '
            f'{player.get("match_points", 0):<10} | '
            f'{player.get("form_multiplier", 1.0):<8} | '
            f'{get_investment_status(fan_tokens)}'
        )

    logging.info(
        "User viewed the player market."
    )


def invest_tokens(
    player_list: list
) -> None:
    """
    Đầu tư fan token.
    """

    print("\n--- ĐẦU TƯ FAN TOKEN ---")

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        player_list,
        player_id
    )

    if index == -1:
        print("Không tìm thấy tuyển thủ!")

        logging.warning(
            f"Invest failed - Player {player_id} not found"
        )
        return

    while True:

        try:
            amount = int(
                input(
                    "Nhập số token muốn đầu tư: "
                )
            )

            if amount <= 0:
                print(
                    "Số token phải là số nguyên dương. Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:

            print(
                "Số token phải là số nguyên dương. Vui lòng nhập lại."
            )

            logging.warning(
                "Invalid token input while investing"
            )

    player_list[index]["fan_tokens"] += amount

    print(
        f"\nThành công: Đã đầu tư {amount} token vào tuyển thủ {player_id}."
    )

    print(
        f'Số Fan Token hiện tại của '
        f'{player_list[index]["name"]}: '
        f'{player_list[index]["fan_tokens"]:,}'
    )

    logging.info(
        f"Invested {amount} tokens into {player_id}"
    )


def calc_actual_withdrawal(
    withdraw_amount: int
) -> float:
    """
    Tính token thực nhận sau phí.
    """

    if withdraw_amount < 0:
        raise ValueError(
            "Withdraw amount must be positive"
        )

    return withdraw_amount * 0.9


def withdraw_tokens(
    player_list: list
) -> None:
    """
    Rút vốn fan token.
    """

    print("\n--- RÚT VỐN FAN TOKEN ---")

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        player_list,
        player_id
    )

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    player = player_list[index]

    while True:

        try:
            amount = int(
                input(
                    "Nhập số token muốn rút: "
                )
            )

            if amount <= 0:
                print(
                    "Số token phải lớn hơn 0."
                )
                continue

            break

        except ValueError:
            print(
                "Số token phải là số nguyên."
            )

    if amount > player["fan_tokens"]:

        print(
            "Không thể rút. Số token muốn rút vượt quá số Fan Token hiện có."
        )

        print(
            f'Fan Token hiện có của '
            f'{player["name"]}: '
            f'{player["fan_tokens"]:,}'
        )

        logging.warning(
            "Withdraw failed - Amount exceeds current fan tokens"
        )

        return

    actual_received = calc_actual_withdrawal(
        amount
    )

    fee = amount - actual_received

    player["fan_tokens"] -= amount

    print(
        f"\nThành công: Đã rút {amount} token khỏi tuyển thủ {player_id}."
    )

    print(
        f"Phí giao dịch 10%: {fee} token"
    )

    print(
        f"Số token thực nhận về ví: {actual_received} token"
    )

    print(
        f'Fan Token còn lại của '
        f'{player["name"]}: '
        f'{player["fan_tokens"]:,}'
    )

    logging.info(
        f"Withdrawn {amount} tokens from {player_id}. "
        f"Actual received: {actual_received}"
    )


def update_form(
    player_list: list
) -> None:
    """
    Cập nhật hệ số phong độ.
    """

    print(
        "\n--- CẬP NHẬT HỆ SỐ PHONG ĐỘ ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        player_list,
        player_id
    )

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    while True:

        try:
            multiplier = float(
                input(
                    "Nhập hệ số phong độ mới (0.5 - 2.5): "
                )
            )

            if multiplier < 0.5 or multiplier > 2.5:
                print(
                    "Hệ số phong độ chỉ được nằm trong khoảng 0.5 đến 2.5."
                )
                continue

            break

        except ValueError:
            print(
                "Hệ số phong độ phải là số thực. Vui lòng nhập lại."
            )

    player_list[index][
        "form_multiplier"
    ] = multiplier

    print(
        f'\nThành công: Đã cập nhật hệ số phong độ cho '
        f'{player_list[index]["name"]}.'
    )

    print(
        f"Hệ số mới: x{multiplier}"
    )

    logging.info(
        f"Updated form multiplier for "
        f"{player_id} to {multiplier}"
    )


def calculate_match_points(
    player_list: list
) -> None:
    """
    Chấm điểm sau trận đấu.
    """

    print(
        "\n--- CHẤM ĐIỂM SAU TRẬN ĐẤU ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    index = find_player_by_id(
        player_list,
        player_id
    )

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    while True:

        try:
            base_points = float(
                input(
                    "Nhập điểm gốc của trận đấu: "
                )
            )

            if base_points < 0:
                print(
                    "Điểm không được âm."
                )
                continue

            break

        except ValueError:
            print(
                "Điểm phải là số."
            )

    player = player_list[index]

    earned_points = (
        base_points
        * player["form_multiplier"]
    )

    player["match_points"] += earned_points

    print(
        f'\n>> Tuyển thủ {player["name"]} '
        f'nhận được {earned_points:.0f} điểm '
        f'(Hệ số x{player["form_multiplier"]}).'
    )

    print(
        f"Tổng điểm: "
        f"{player['match_points']:.0f}"
    )

    logging.info(
        f"Added {earned_points} match points to {player_id}"
    )


def test_calc_actual_withdrawal():
    """
    Test thủ công thay cho unittest.
    """

    try:

        result = calc_actual_withdrawal(
            100
        )

        if result == 90.0:

            logging.info(
                "TEST PASSED - Withdrawal 100 returns 90.0"
            )

        else:

            logging.error(
                "TEST FAILED - Withdrawal 100"
            )

    except Exception as error:

        logging.error(error)

    try:

        calc_actual_withdrawal(-100)

        logging.error(
            "TEST FAILED - Negative withdrawal should raise ValueError"
        )

    except ValueError:

        logging.info(
            "TEST PASSED - Negative withdrawal raises ValueError"
        )


if __name__ == "__main__":

    test_calc_actual_withdrawal()

    while True:

        choice = input("""
===== HỆ THỐNG RIKKEI ESPORTS FANTASY =====
1. Xem Sàn Giao Dịch Tuyển Thủ
2. Đầu tư Fan Token
3. Rút vốn (Hoàn trả Token)
4. Biến động phong độ (Cập nhật hệ số)
5. Chấm điểm sau trận đấu
6. Thoát hệ thống
==================================================
Chọn chức năng (1-6):
""")

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ.")
            continue

        match choice:

            case "1":
                display_market(players)

            case "2":
                invest_tokens(players)

            case "3":
                withdraw_tokens(players)

            case "4":
                update_form(players)

            case "5":
                calculate_match_points(players)

            case "6":
                print(
                    "Đóng hệ thống Rikkei Esports Fantasy."
                )

                logging.info(
                    "System shutdown."
                )

                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )