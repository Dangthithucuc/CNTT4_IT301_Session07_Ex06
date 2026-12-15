"""Tính năng "Phát ngay": chuyển một bài lên đầu danh sách phát."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, value):
        node = Node(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, value):
        position = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return position
            current = current.next
            position += 1
        return None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def play_now(playlist, code):
    if playlist.head is None:
        return False
    if playlist.head.value == code:
        return True

    prev = playlist.head
    while prev.next is not None:
        if prev.next.value == code:
            target = prev.next
            prev.next = target.next
            if target is playlist.tail:
                playlist.tail = prev
            target.next = playlist.head
            playlist.head = target
            return True
        prev = prev.next

    return False


if __name__ == "__main__":
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)
    print("Phát ngay ZM003:", play_now(playlist, "ZM003"))
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)
    print("Phát ngay ZM004:", play_now(playlist, "ZM004"))
    print("Danh sách phát:", playlist.to_text(),
          "| bài cuối:", playlist.tail.value)
    print("Phát ngay ZM004 lần nữa:", play_now(playlist, "ZM004"))
    print("Phát ngay ZM999:", play_now(playlist, "ZM999"))
    playlist.add_last("ZM005")
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)

    # Danh sách mới tạo, chưa có bài nào
    empty = Playlist()
    print("Phát ngay trên danh sách mới:", play_now(empty, "ZM001"))
