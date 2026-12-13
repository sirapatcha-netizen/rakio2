import random
import time

HIDDEN = "hidden"
REVEALED = "revealed"
MATCHED = "matched"

SYMBOLS = ["A", "B", "C", "D", "E", "F", "G", "H"]


def create_game(rows=4, cols=4):
    total_cells = rows * cols
    if total_cells % 2 != 0:
        raise ValueError("จำนวนช่องทั้งหมดต้องเป็นเลขคู่เพื่อให้จับคู่ได้ครบ")

    num_pairs = total_cells // 2
    chosen = SYMBOLS[:num_pairs]
    deck_1d = chosen + chosen
    random.shuffle(deck_1d)

    # สร้าง 2D Array สำหรับเก็บสัญลักษณ์ของไพ่ และสถานะของแต่ละช่อง
    card_board = []
    state_board = []
    for r in range(rows):
        row_cards = []
        row_states = []
        for c in range(cols):
            row_cards.append(deck_1d[r * cols + c])
            row_states.append(HIDDEN)
        card_board.append(row_cards)
        state_board.append(row_states)

    return card_board, state_board


def print_board(card_board, state_board):
    rows, cols = len(card_board), len(card_board[0])
    print("\n    " + " ".join(f"{c}" for c in range(cols)))
    for r in range(rows):
        row_items = []
        for c in range(cols):
            state = state_board[r][c]
            if state == HIDDEN:
                row_items.append("#")
            elif state == REVEALED:
                row_items.append(card_board[r][c])
            elif state == MATCHED:
                row_items.append("*")
        print(f"{r:2d}  " + " ".join(row_items))
    print("คำอธิบาย: # = ปิดอยู่ | ตัวอักษร = เปิดชั่วคราว | * = จับคู่สำเร็จแล้ว\n")


def ask_coord(prompt_text, rows, cols, state_board):
    while True:
        raw = input(prompt_text).strip().split()
        if len(raw) != 2:
            print("พิมพ์พิกัดเป็น [แถว คอลัมน์] เช่น `0 1`")
            continue
        try:
            r, c = int(raw[0]), int(raw[1])
        except ValueError:
            print("กรุณาใส่ตัวเลขเท่านั้น เช่น `0 1`")
            continue

        if not (0 <= r < rows and 0 <= c < cols):
            print(f"พิกัดอยู่นอกตาราง (แถว 0-{rows - 1}, คอลัมน์ 0-{cols - 1})")
            continue

        if state_board[r][c] != HIDDEN:
            print("ช่องนี้เปิดหรือจับคู่ไปแล้ว เลือกช่องอื่นนะครับ")
            continue

        return r, c


def main():
    rows, cols = 4, 4
    card_board, state_board = create_game(rows, cols)
    total_pairs = (rows * cols) // 2
    matched_pairs = 0
    moves = 0

    print("=== เกมจับคู่ไพ่ (MEMORY MATCH — 2D ARRAY) ===")
    while matched_pairs < total_pairs:
        print_board(card_board, state_board)
        r1, c1 = ask_coord("เลือกการ์ดใบที่ 1 [แถว คอลัมน์]: ", rows, cols, state_board)
        state_board[r1][c1] = REVEALED

        print_board(card_board, state_board)
        r2, c2 = ask_coord("เลือกการ์ดใบที่ 2 [แถว คอลัมน์]: ", rows, cols, state_board)
        state_board[r2][c2] = REVEALED

        print_board(card_board, state_board)
        moves += 1

        if card_board[r1][c1] == card_board[r2][c2]:
            state_board[r1][c1] = MATCHED
            state_board[r2][c2] = MATCHED
            matched_pairs += 1
            print(f"จับคู่สำเร็จ! ({matched_pairs}/{total_pairs} คู่)")
        else:
            print("ยังไม่ตรงกัน เดี๋ยวคว่ำการ์ดกลับ...")
            time.sleep(1.2)
            state_board[r1][c1] = HIDDEN
            state_board[r2][c2] = HIDDEN

    print_board(card_board, state_board)
    print(f"ยินดีด้วย! จับคู่ครบทั้ง {total_pairs} คู่ ใน {moves} ตา")


if __name__ == "__main__":
    main()