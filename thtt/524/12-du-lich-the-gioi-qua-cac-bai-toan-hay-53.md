---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 53 & Đề bài toán 55"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-53"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 524
month: 2
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/524/12-du-lich-the-gioi-qua-cac-bai-toan-hay-53/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 53

**Bài toán 53.** *Tam giác nguyên được định nghĩa là tam giác có số đo các cạnh là các số nguyên. Hãy tìm tất cả các tam giác nguyên có chu vi bằng diện tích (không tính đến đơn vị đo).*

**Lời giải.** Điều kiện bài toán tương đương với
$$\sqrt{p(p - a)(p - b)(p - c)} = 2p \quad (1)$$
với ba số nguyên dương $a, b, c$ là ba cạnh của tam giác, $p = \dfrac{a + b + c}{2}$ là nửa chu vi tam giác.

Đặt $p - a = x,\ p - b = y,\ p - c = z$. Khi đó $(1)$ trở thành:
$$\sqrt{(x + y + z)xyz} = 2(x + y + z) \Leftrightarrow xyz = 4(x + y + z) \quad (2).$$

Ở đây $x, y, z$ tất cả là các số nguyên dương hoặc chúng là các phân số với mẫu số là $2$. Tuy nhiên với $x, y, z$ là các phân số với mẫu số là $2$ không thỏa mãn phương trình $(2)$. Do đó $x, y, z$ là các số nguyên dương. Không mất tính tổng quát, giả sử rằng $x \ge y \ge z$. Từ $(2)$ suy ra:
$$x = \frac{4y + 4z}{yz - 4}, \quad \text{do đó } x = \frac{4y + 4z}{yz - 4} \ge y.$$

Rõ ràng là $yz - 4 > 0$ nên ta có:
$$y^2 z - 8y - 4z \le 0 \Leftrightarrow (y - y_1)(y - y_2) \le 0 \quad (3).$$

Với $y_1, y_2$ là nghiệm của PT $z y^2 - 8y - 4z = 0$:
$$y_1 = \frac{4 + \sqrt{16 + 4z^2}}{z},\qquad y_2 = \frac{4 - \sqrt{16 + 4z^2}}{z}.$$

Vì $y_2 < 0$ nên $y - y_2 > 0$, do đó
$$(3) \Leftrightarrow y - y_1 \le 0 \Leftrightarrow y \le y_1 \Leftrightarrow y \le \frac{4 + \sqrt{16 + 4z^2}}{z} \Leftrightarrow yz \le 4 + \sqrt{16 + 4z^2} \Rightarrow z^2 - 4 \le \sqrt{16 + 4z^2} \quad (4)\ (\text{vì } y \ge z)$$
$$\Rightarrow z^4 - 8z^2 + 16 \le 16 + 4z^2 \Leftrightarrow z^4 \le 12z^2 \Leftrightarrow z^2 \le 12 \Rightarrow z \le 3.$$

Xét ba trường hợp:
- **TH1:** $z = 1,\ y \le \dfrac{4 + \sqrt{16 + 4}}{1} < 9;\ x = \dfrac{4y + 4z}{yz - 4} = \dfrac{4y + 4}{y - 4}$.
  Để $x$ nguyên dương ta có các trường hợp:
  - Với $y = 5$ thì $x = 24$;
  - Với $y = 6$ thì $x = 14$;
  - Với $y = 8$ thì $x = 9$.
- **TH2:** $z = 2,\ y \le \dfrac{4 + \sqrt{16 + 4\cdot 4}}{2} < 5;\ x = \dfrac{4y + 4z}{yz - 4} = \dfrac{4y + 8}{2y - 4} = \dfrac{2y + 4}{y - 2}$.
  Để $x$ nguyên dương ta có các trường hợp:
  - Với $y = 3$ thì $x = 10$;
  - Với $y = 4$ thì $x = 6$.
- **TH3:** $z = 3,\ y \le \dfrac{4 + \sqrt{16 + 4\cdot 9}}{3} < 4;\ x = \dfrac{4y + 4z}{yz - 4} = \dfrac{4y + 12}{3y - 4}$.
  Với $y = z = 3$ thì $x$ không nguyên.

Từ các trường hợp $x, y, z$ tìm được ta tìm được $5$ nghiệm của bài toán:

| $x$ | $y$ | $z$ | $x + y + z = p$ | $a$ | $b$ | $c$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $24$ | $5$ | $1$ | $30$ | $6$ | $25$ | $29$ |
| $14$ | $6$ | $1$ | $21$ | $7$ | $15$ | $20$ |
| $9$ | $8$ | $1$ | $18$ | $9$ | $10$ | $17$ |
| $10$ | $3$ | $2$ | $15$ | $5$ | $12$ | $13$ |
| $6$ | $4$ | $2$ | $12$ | $6$ | $8$ | $10$ |

*Nhận xét.* Hoan nghênh bạn Đào Quang Anh (8C2, THCS&THPT Archimedes Đông Anh, Hà Nội) và bạn Phạm Hữu Đăng (11T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) có lời giải đúng.

*NHƯ HOÀNG (Hà Nội)*

## Bài tập đề nghị — Bài toán 55

Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.3.2021.

**Bài toán 55.** *Cho tam giác $ABC$ có $AB = 3,\ BC = 5,\ AC = 7$ và $AD, CE$ là các phân giác trong cắt nhau tại $P$. Tính độ dài đoạn thẳng $AP$.*

*KHÁNH HỮU (Hà Nội)*
