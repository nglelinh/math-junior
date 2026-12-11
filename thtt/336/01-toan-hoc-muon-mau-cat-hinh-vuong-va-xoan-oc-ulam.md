---
layout: thtt_article
title: "Cắt các hình vuông ghép thành đa giác đều & Giải đáp «Bảng các số tự nhiên xếp theo đường xoắn ốc»"
slug: "01-toan-hoc-muon-mau-cat-hinh-vuong-va-xoan-oc-ulam"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 336
month: "06"
year: 2005
magazine_pages: "Bìa 2, 3, 13"
pages: "Bìa 2, 3, 13"
lang: vi
permalink: /thtt/336/01-toan-hoc-muon-mau-cat-hinh-vuong-va-xoan-oc-ulam/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Cắt các hình vuông ghép thành đa giác đều

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/muon-mau-hinh-1-cat-hinh-vuong.svg' | relative_url }}" alt="Hình 1 — Cắt 2 hình vuông MNEF và MNPQ ghép thành hình vuông ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

Hình 1 biểu diễn cách cắt 2 hình vuông bằng nhau $MNEF$ và $MNPQ$ theo các đường $MP$ và $NQ$ rồi ghép chúng lại (các mảnh $r, u, v$ chuyển đến vị trí $r', u', v'$) thành một hình vuông $ABCD$ nội tiếp được hình tròn bán kính $OB = R = MN$ (h. 1). Diện tích hình vuông $ABCD$ là $S_{ABCD} = 2R^2 = 2S_{MNPQ}$.

Liệu có thể cắt *một số nguyên* các hình vuông bằng nhau cạnh $R$ rồi ghép thành một đa giác đều nội tiếp được trong hình tròn bán kính $R$ không? Câu trả lời là điều đó làm được đối với hình vuông và đa giác đều 12 cạnh.

### Dành cho bạn đọc

1. Tính diện tích đa giác đều 12 cạnh theo bán kính $R$ của đường tròn ngoại tiếp đa giác đó.
2. Hãy vẽ ít nhất 2 cách cắt 3 hình vuông cạnh $R$ rồi ghép thành đa giác đều 12 cạnh nội tiếp được hình tròn bán kính $R$ với số mảnh cắt ra càng ít càng tốt.

---

## Giải đáp: Bảng các số tự nhiên xếp theo đường xoắn ốc

*(Đề đăng trên THTT số 332 tháng 2.2005)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/muon-mau-hinh-2-xoan-oc-ulam.svg' | relative_url }}" alt="Hình 2 — Bảng 11x11 các số tự nhiên xếp theo đường xoắn ốc Ulam">
  <figcaption>Hình 2</figcaption>
</figure>

Với mỗi dãy số $x_1, x_2, x_3, \dots$, đặt $d_{n-1} = x_n - x_{n-1}$ với $n = 2, 3, \dots$

**1)** Xét dãy số xuất phát từ ô số 1 theo hướng $AC$ trong bảng (h. 2):

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ ... |
|---|---|---|---|---|---|---|
| $x_n$ | $1$ | $3$ | $13$ | $31$ | $57$ | $91$ ... |
| $d_n$ | $2$ | $10$ | $18$ | $26$ | $34$ | ... |

Ta nhận thấy $d_1 = 2$ và $d_n - d_{n-1} = 8$ với $n = 2, 3, \dots$ *(Các bạn hãy chứng minh bằng quy nạp điều này dựa vào sự sắp xếp các số theo các hình vuông với tâm ở ô số 1)* suy ra $d_n = 8n - 6$.

Ta có *công thức truy hồi* của dãy trên là $x_1 = 1$ và $x_n = x_{n-1} + 8n - 14$ với $n = 2, 3, 4, \dots$ Từ đó:
$$x_2 - x_1 = d_1 = 8 - 6, \quad x_3 - x_2 = d_2 = 8 \cdot 2 - 6, \quad \dots, \quad x_n - x_{n-1} = d_{n-1} = 8(n - 1) - 6.$$
Cộng theo từng vế các đẳng thức trên được công thức tổng quát của dãy trên là:
$$x_n = 4n^2 - 10n + 7 \quad \text{với } n = 1, 2, 3, \dots$$
Với $n = 7k$ ($k = 1, 2, 3, \dots$) thì $x_n$ chia hết cho $7$ nên dãy trên chứa vô hạn hợp số.

Lập luận tương tự như trên với các dãy số khác:
- **2)** Dãy số $x_1 = 1, x_2 = 7, x_3 = 21, x_4 = 43, \dots$ có công thức là $x_n = 4n^2 - 6n + 3$ ($n = 1, 2, 3, \dots$). Với $n = 3k$ thì $x_n \mathbin{\vdots} 3$ nên dãy chứa vô hạn hợp số.
- **3)** Dãy số $x_1 = 1, x_2 = 5, x_3 = 17, x_4 = 37, \dots$ có công thức là $x_n = 4n^2 - 8n + 5$ ($n = 1, 2, 3, \dots$). Với $n = 5k$ thì $x_n \mathbin{\vdots} 5$ nên dãy chứa vô hạn hợp số.
- **4)** Dãy số $x_1 = 5, x_2 = 15, x_3 = 33, x_4 = 59, \dots$ có công thức là $x_n = 4n^2 - 2n + 3$ ($n = 1, 2, 3, \dots$). Với $n = 3k$ thì $x_n \mathbin{\vdots} 3$ nên dãy chứa vô hạn hợp số.
- **5)** Dãy số $x_1 = 5, x_2 = 19, x_3 = 41, x_4 = 71, \dots$ có công thức là $x_n = 4n^2 + 2n - 1$ ($n = 1, 2, 3, \dots$). Với $n = 5k + 1$ thì $x_n \mathbin{\vdots} 5$ nên dãy chứa vô hạn hợp số.
- **6)** Dãy số $x_1 = 5, x_2 = 16, x_3 = 35, x_4 = 62, \dots$ có công thức là $x_n = 4n^2 - n + 2$ ($n = 1, 2, 3, \dots$). Với $n = 2k$ thì $x_n \mathbin{\vdots} 2$ nên dãy chứa vô hạn hợp số.
- **7)** Dãy số $x_1 = 5, x_2 = 18, x_3 = 39, x_4 = 68, \dots$ có công thức là $x_n = 4n^2 + n = n(4n + 1)$ ($n = 1, 2, 3, \dots$). Dãy này chứa toàn hợp số với mọi $n > 1$.
- **8)** Dãy số $x_1 = 7, x_2 = 22, x_3 = 45, x_4 = 76, \dots$ có công thức là $x_n = 4n^2 + 3n = n(4n + 3)$ ($n = 1, 2, 3, \dots$). Dãy này chứa toàn hợp số với mọi $n > 1$.

Nhà toán học Mỹ Sta-ni-xlap U-lam cùng với các cộng sự của ông đã lập chương trình cho máy tính MANIAC để biểu thị các số nguyên tố trong bảng các số tự nhiên nhỏ hơn 65000 xếp theo đường xoắn ốc.

Trên bìa 1 THTT số này trình bày *Bầu trời sao các số nguyên tố trong bảng các số tự nhiên nhỏ hơn 10000 xếp theo đường xoắn ốc của U-lam*. Nhiều vấn đề về sự phân bố các số nguyên tố trong bảng của U-lam còn chưa được khám phá, chẳng hạn: Tồn tại chăng một đường thẳng hoặc một tia chứa vô hạn số nguyên tố?

*(Tiếp trang 13)* Các bạn sau có lời giải tốt: 1) *Lê Đình Trường* (11B6, THPT Hàm Rồng, TP Thanh Hóa); 2) *Nguyễn Thị Chung* (10A4, THPT Nguyễn Viết Xuân, Vĩnh Phúc); 3) *Ngô Tuấn Anh* (10A9, THPT chuyên Vĩnh Phúc); 4) *Nguyễn Bá Đông* (11A26, THPT Lê Quý Đôn, Hà Tây). Trong số báo tiếp theo sẽ giải đáp bài *Sắp xếp quầy hàng* (đề đăng trên THTT số 331 tháng 1.2005). — **PHI PHI**
