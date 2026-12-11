---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Viết số trong hình vuông» — Mừng xuân Kỷ Mão"
slug: "14-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "B.P và P.P, Việt Hà"
issue: 258
month: "12"
year: 1998
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/258/14-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Viết số trong hình vuông»

Trong hình vuông kích thước $4 \times 4$ ô kí hiệu các hàng từ trên xuống dưới là $a, b, c, d$ và các cột từ trái sang phải là $1, 2, 3, 4$, ta có Hình 1 (bảng 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-14-hinh-1.svg' | relative_url }}" alt="Hình 1: Kí hiệu các ô a1..a4, b1..b4, c1..c4, d1..d4 trong hình vuông 4x4">
  <figcaption>Hình 1 — Kí hiệu các ô trong hình vuông $4 \times 4$.</figcaption>
</figure>

Từ điều kiện: Tổng $4$ số theo mỗi hàng $=$ tổng $4$ số theo mỗi cột $=$ tổng $4$ số theo đường chéo $= k$, có thể kí hiệu thêm để biến đổi gọn hơn như sau: Đặt
$$a_2 + a_3 = A,\quad b_1 + c_1 = B,\quad b_4 + c_4 = C,\quad d_2 + d_3 = D,\quad b_2 + c_3 = E,\quad c_2 + b_3 = F.$$

Điều kiện của đề bài là:
$$a_1 + A + a_4 = d_1 + D + d_4 = b_1 + b_2 + b_3 + b_4 = c_1 + c_2 + c_3 + c_4 = k \quad (1)$$
$$a_1 + B + d_1 = a_4 + C + d_4 = a_2 + b_2 + c_2 + d_2 = a_3 + b_3 + c_3 + d_3 = k \quad (2)$$
$$a_1 + E + d_4 = d_1 + F + a_4 = k. \quad (3)$$

Từ $(1)$ và $(3)$ có:
$$a_1 + a_4 + d_1 + d_4 + A + D = 2k = a_1 + d_4 + d_1 + a_4 + E + F \quad (4)$$
$$\Rightarrow A + D = E + F. \quad (5)$$

Tương tự từ $(2)$ và $(3)$ suy ra:
$$B + C = E + F. \quad (6)$$

Cộng cột $2$ và cột $3$ (hai vế của $(2)$), cộng dòng $2$ và dòng $3$ (hai vế của $(1)$) ta có:
$$A + D + E + F = B + C + E + F = 2k. \quad (7)$$

Từ $(5)$, $(6)$, $(7)$ ta có:
$$A + D = B + C = E + F = k. \quad (8)$$
Từ $(8)$ và $(4)$ suy ra:
$$a_1 + a_4 + d_1 + d_4 = k. \quad (9)$$
Từ $(9)$ và $(3)$ có:
$$a_1 + d_4 = c_2 + b_3 = F, \quad (10)$$
$$a_4 + d_1 = b_2 + c_3 = E. \quad (11)$$

Các điều kiện $(8)$, $(9)$, $(10)$, $(11)$ giúp ta điền $16$ số *khác nhau* vào $16$ ô của hình vuông. Trong bài này tập $16$ số tự nhiên là $S = \{4, 5, 6, \dots, 19\}$ nên:
$$k = \frac{4 + 5 + 6 + \dots + 19}{4} = 46.$$

Chú ý rằng lời giải này cũng đúng cho bài điền số vào hình vuông ở tạp chí TH&TT số 229 (7/1996), trong đó yêu cầu tập $16$ số tự nhiên là $S = \{1, 2, 3, \dots, 16\}$, do đó $k = \dfrac{1 + 2 + 3 + \dots + 16}{4} = 34$ (từ bài này ta cộng thêm $3$ đơn vị vào mỗi ô sẽ được bài toán đang xét).

Bài toán cho thêm điều kiện $a_1 = 19$ và $a_3 = 12$ nên từ $(9)$ có $a_2 + a_4 = 46 - (19 + 12) = 15$.

- **Xét 1 lời giải:** chọn $a_2 + a_4 = 8 + 7$ ($a_4 = 7$) và chọn $E = F = 23 = 19 + 4 = 18 + 5 = 17 + 6 = 16 + 7 = 15 + 8 = 14 + 9 = 13 + 10 = 12 + 11$.
  Từ $(10)$ có $d_4 = F - a_1 = 4$. Chọn $b_2 + c_3 = 14 + 9$, $c_2 + b_3 = 13 + 10$ và $a_4 + d_1 = 7 + 16$. Từ đó $d_2 + d_3 = 46 - (a_2 + a_3) = 26 = 11 + 15$. Chọn tiếp $b_1, c_1, b_4, c_4$ trong $4$ số còn lại, thỏa mãn $(1)$, $(2)$ ta được **Bảng 2**.
- Nếu lấy $a_2 + a_4 = 10 + 5$ và chọn $F = 19 + 16 = 17 + 18 = 35$, $E = 11\dots$ ta có **Bảng 3**.
- Nếu lấy $a_2 + a_4 = 6 + 9$ và chọn $F = 19 + 14 = 18 + 15 = 33$, $E = 13\dots$ ta có **Bảng 4**. Mời các bạn tìm kiếm thêm các lời giải khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-14-bang-2-3-4.svg' | relative_url }}" alt="Bảng 2, Bảng 3, Bảng 4 là ba lời giải của bài toán Viết số trong hình vuông 4x4 với tổng k = 46">
  <figcaption>Ba nghiệm minh họa (Bảng 2, Bảng 3, Bảng 4) của bài toán «Viết số trong hình vuông».</figcaption>
</figure>

**Nhận xét.** Các bạn có bảng số đúng tiêu biểu: Vũ Quốc Hiển (Phú Thọ), Hoàng Xuân Quang, Phan Duy Viên, Nguyễn Hải Yến (Vĩnh Phúc), Tống Anh Quân (Nam Định), Thạch Thị Thu Huyền (Hà Nội), Nguyễn Đại Dương (Hà Nam), Bùi Quang Vinh (Thanh Hóa).

*— B.P và P.P*

---

## Mừng xuân Kỷ Mão

Vừa "Đâu cái điển" xong, bây giờ lại xin các bạn "nghiên cứu" giúp phép tính "lằng nhằng" này gọi là để mừng Xuân Kỷ Mão:

```text
          K Y M A O
      ×   * * * * *
      -------------
        * * * * * O
      * * * * * A
    * * * * * M
  * * * * * Y
* * * * * K
-------------------
* * * * * * * * * *
```

Xin có $5$ phần thưởng "lì xì" cho $5$ bạn giải đúng nhất và gửi về nhanh nhất!

*— VIỆT HÀ*
