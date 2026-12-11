---
layout: thtt_article
title: "Toán học muôn màu: Đường đi của quân Hậu & Giải đáp «Hình nào nhiều cạnh nhất?»"
slug: "11-toan-hoc-muon-mau-duong-di-cua-quan-hau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 303
month: "09"
year: 2002
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/303/11-toan-hoc-muon-mau-duong-di-cua-quan-hau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Đường đi của quân Hậu

Trên bàn cờ vua kích thước $8 \times 8$ ô, mỗi bước đi từ ô này sang ô khác của quân Hậu được biểu thị bởi một đoạn thẳng theo hàng dọc hoặc hàng ngang hoặc đường chéo của các ô như ở hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-quan-hau.svg' | relative_url }}" alt="Hình 1 — Đường đi của quân Hậu trên bàn cờ 8x8">
  <figcaption>Hình 1</figcaption>
</figure>

### Dành cho bạn đọc

1) Hỏi quân Hậu xuất phát từ một ô góc bàn cờ (h. 1) cần đi liên tiếp ít nhất là bao nhiêu bước để lướt qua tất cả các ô của bàn cờ (mỗi ô ít nhất một lần) và trở về vị trí ban đầu. Hãy vẽ tất cả các đường đi như thế mà bạn tìm được.
2) Hãy phát biểu bài toán trên theo ngôn ngữ hình học.

---

## Giải đáp: Hình nào nhiều cạnh nhất?

Với mỗi hình $H_n$ (gồm $n$ điểm không thẳng hàng và mọi đoạn thẳng không cắt nhau nối từng cặp điểm có thể nối được), ta gọi hình bao của $H_n$ là đa giác tạo thành từ các cạnh của $H_n$ sao cho mọi đỉnh và mọi cạnh của $H_n$ đều nằm bên trong hoặc trên biên của hình bao này.

**Mệnh đề 1.** *Nếu $H_n$ có số cạnh nhiều nhất thì hình bao của nó là hình tam giác.*

Giả sử trái lại ta sẽ dựng được hình có nhiều cạnh hơn: nếu hình bao là đa giác lõm thì vẽ thêm $1$ cạnh ở phần lõm, nếu là đa giác lồi nhiều hơn $3$ cạnh thì di chuyển tương đương $\mathcal{D}$ hai cạnh kề nhau vào phía trong đa giác để trở thành đa giác lõm rồi vẽ thêm $1$ cạnh.

**Mệnh đề 2.** *Số cạnh nhiều nhất của $H_n$ là $S(n) = 3n - 6$.*

Dễ thấy $S(3) = 3,\; S(4) = 6$. Xét $n > 3$. Nếu tồn tại $S(n - 1) = 3(n - 1) - 6$ thì ta thêm $1$ điểm vào bên trong một tam giác nào đó, điểm này nối với $3$ đỉnh của tam giác đó tạo thành $3$ cạnh mới nên tồn tại hình $H_n$ có số cạnh là $3(n - 1) - 6 + 3 = 3n - 6$. Vậy $S(n) \ge 3n - 6\;(1)$.

Giả sử tồn tại hình $H_n$ có số cạnh nhiều nhất là $S(n)$. Khi bỏ đi $1$ đỉnh nào đó, đỉnh đó phải nối với ít nhất $3$ đỉnh (do yêu cầu không để sót cạnh nào) nên $S(n) \le S(n - 1) + 3$. Lập luận tương tự có:
$$S(n) \le S(n - 1) + 3 \cdot 1 \le S(n - 2) + 3 \cdot 2 \le \dots \le S(3) + 3(n - 3) = 3n - 6 \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra $S(n) = 3n - 6$. Ta có $S(6) = 12$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-nhieu-canh-nhat.svg' | relative_url }}" alt="Hình 2 đến Hình 6 — 5 hình H6 không tương đương">
  <figcaption>5 hình $H_6$ không tương đương $\mathcal{D}$ (Hình 2 – Hình 6).</figcaption>
</figure>

Gọi số cạnh xuất phát từ đỉnh $A$ là $d(A)$ thì $d(A)$ không đổi (bất biến) qua phép tương đương $\mathcal{D}$. Có tất cả $5$ hình $H_6$ không tương đương $\mathcal{D}$. Ở hình 2 thì $d(A) = d(B) = d(C) = d(E) = d(G) = d(H) = 4$. Còn ở các hình 3, 4, 5, 6 thì $d(A) = d(B) = 5,\; d(C) = d(E) = 4,\; d(G) = d(H) = 3$.

Các bạn sau có lời giải tốt được nhận tặng phẩm:
1) Văn Đỗ Phúc Anh, 11/6 THPT Nguyễn Đình Chiểu, *Bến Tre*.
2) Bùi Văn Đại, 12T, PTCT, ĐHKHTN – ĐHQG *Hà Nội*.
3) Nguyễn Bá Đại, xóm Đảo, xã Nghĩa Hòa, Nghĩa Đàn, *Nghệ An*.

— **Phi Phi**
