---
layout: thtt_article
title: "Chiếc quạt thần diệu & Giải đáp «Chuyển chỗ»"
slug: "15-toan-hoc-muon-mau-chiec-quat-than-dieu"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 310
month: "04"
year: 2003
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/310/15-toan-hoc-muon-mau-chiec-quat-than-dieu/
---

## Chiếc quạt thần diệu

Chọn một chiếc quạt đẹp và viết các số trên đó như ở bìa 1, bạn sẽ có một chiếc quạt thần diệu dùng để đoán một số người khác đã nghĩ.

Gấp quạt lại. Bạn đề nghị một người A nghĩ một số nguyên nào đó từ $1$ đến $31$. Bạn xòe quạt để mỗi lần xuất hiện một cột số và hỏi: *Số đang nghĩ có ở cột số này không?* Người A chỉ trả lời: *có* hoặc *không*. Sau khi xòe hết quạt và nghe trả lời, bạn nói ngay được số người A đang nghĩ là số nào. Chẳng hạn: xòe quạt lần lượt xuất hiện cột số từ phải sang trái và nhận được câu trả lời: *có, không, có, không, không, không, không, không, không, có*. Bạn đoán được ngay số đang nghĩ là $19$.

**Dành cho bạn đọc:**
1) Hãy giải thích cách đoán số nhờ chiếc quạt thần diệu.
2) Nếu viết $12$ cột số thì có thể đoán được các số trong khoảng nào?

## Giải đáp: Chuyển chỗ

1) Kí hiệu viết tắt các đồ vật: Bàn ($B$), Ghế ($G$), Đivăng ($Đ$), Tủ ($T$), Tivi ($V$), Máy tính ($M$), Sách ($S$), Hoa ($H$). Số lần chuyển ít nhất từ Hình 1 đến Hình 2 là $24$ lần qua 4 bước như sơ đồ dưới đây:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-chuyen-cho-steps.svg' | relative_url }}" alt="Sơ đồ 4 bước chuyển chỗ từ Hình 1 sang Hình 2 và hai bảng số Hình 1, Hình 3">
  <figcaption>Sơ đồ 4 bước chuyển chỗ (24 lượt) từ Hình 1 sang Hình 2 và bảng số của Hình 1, Hình 3</figcaption>
</figure>

2) Chứng tỏ không thể chuyển đồ vật từ Hình 1 sang Hình 3: đánh số các vật trên Hình 1 từ $1$ đến $9$ (ô trống ứng với số $9$). Với mỗi số $a_i$ trong bảng, đặt đặc số $s(a_i)$ là số các số $x$ đứng sau $a_i$ (bên phải hoặc ở hàng dưới) mà $x < a_i$. Đặt tổng đặc số của bảng hình $k$ là $T_k = \sum_{i=1}^9 s(a_i)$. Ta có $T_1 = 0$, $T_2 = 14$, $T_3 = 13$.

- Khi chuyển một đồ vật sang ô trống kề bên thì tính chẵn lẻ của $T$ thay đổi.
- Khi ô trống quay lại đường chéo của hình vuông thì số lần chuyển phải là số chẵn; nhưng $T_1 = 0$ (chẵn) còn $T_3 = 13$ (lẻ), nên không thể chuyển từ Hình 1 sang Hình 3.

*Các bạn tìm ra cách chuyển 24 lần và nhận tặng phẩm: Trần Quốc Nam (Tp. Hồ Chí Minh), Trần Thị Hoa My (Nam Định), Nguyễn Thành Đạt (Vĩnh Phúc), Nguyễn Tiến Liên (Thanh Hóa), Đỗ Quang Trung B (Phú Thọ), Đinh Thị Hồng Minh (Hòa Bình).*

*Phi Phi*
