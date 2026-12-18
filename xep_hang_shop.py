"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # Tự chọn các thuộc tính lưu bảng xếp hạng (không dùng sort(), sorted()).
        self._ranking = []
        self._shops = {}

    def _comes_before(self, shop_a, shop_b):
        """Kiểm tra shop_a có đứng trước shop_b hay không."""
        if shop_a[1] > shop_b[1]:
            return True

        if shop_a[1] == shop_b[1] and shop_a[0] < shop_b[0]:
            return True

        return False

    def _insert_sorted(self, shop):
        """Chèn shop vào đúng vị trí bằng tìm kiếm nhị phân."""
        left = 0
        right = len(self._ranking)

        while left < right:
            mid = (left + right) // 2

            if self._comes_before(shop, self._ranking[mid]):
                right = mid
            else:
                left = mid + 1

        self._ranking.append(shop)

        for i in range(len(self._ranking) - 1, left, -1):
            self._ranking[i] = self._ranking[i - 1]

        self._ranking[left] = shop

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        code = normalize(code)

        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"

        if rating < 0 or rating > 5:
            return f"Điểm không hợp lệ: {rating}"

        if code in self._shops:
            return f"Shop đã có: {code}"

        shop = (code, rating)

        self._shops[code] = rating
        self._insert_sorted(shop)

        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        code = normalize(code)

        if rating < 0 or rating > 5:
            return f"Điểm không hợp lệ: {rating}"

        if code not in self._shops:
            return f"Không có shop {code}"

        old_rating = self._shops[code]

        for i in range(len(self._ranking)):
            if self._ranking[i][0] == code:
                del self._ranking[i]
                break

        self._shops[code] = rating

        self._insert_sorted((code, rating))

        return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0:
            return []

        result = []

        limit = k
        if limit > len(self._ranking):
            limit = len(self._ranking)

        for i in range(limit):
            code, rating = self._ranking[i]
            result.append(f"{i + 1}. {code} {rating} sao")

        return result

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        code = normalize(code)

        for i in range(len(self._ranking)):
            if self._ranking[i][0] == code:
                return f"{code} đứng thứ {i + 1}/{len(self._ranking)}"

        return f"Không có shop {code}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
