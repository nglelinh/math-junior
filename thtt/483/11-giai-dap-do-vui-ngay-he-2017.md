---
layout: thtt_article
title: "Giải đáp Đố vui ngày hè 2017 & Kết quả cuộc thi"
slug: 11-giai-dap-do-vui-ngay-he-2017
section: "Đố vui ngày hè"
author: "Đan Quỳnh, Như Hoàng, Việt Hải, Nguyễn Hiệp"
issue: 483
month: "09"
year: 2017
magazine_pages: "35–38"
pages: [37, 38, 39, 40]
lang: vi
permalink: /thtt/483/11-giai-dap-do-vui-ngay-he-2017/
---

## Đợt một

### Bài 1. Hình vuông và tam giác vuông với 2017
*a) Tìm hai hình vuông có cạnh nguyên sao cho tổng diện tích bằng $2017$ (với ít phép thử nhất).*
*b) Tìm các tam giác vuông có ba cạnh nguyên mà một cạnh bằng $2017$.*

**Lời giải.**
a) Từ $2017 = m^2 + n^2$ ($m < n$) suy ra $32 \le n \le 44$. Vì chữ số tận cùng của $m^2 + n^2$ là $7$ nên hai số chính phương tận cùng bằng $1$ và $6$, tức $n$ chỉ có thể tận cùng bằng $1, 4, 6, 9$. Chỉ cần thử $n \in \{34, 36, 39, 41, 44\}$ ($5$ phép thử) thu được nghiệm duy nhất $2017 = 9^2 + 44^2$.
b) - Nếu $2017$ là cạnh huyền: $2017^2 = (44^2+9^2)^2 = (44^2-9^2)^2 + (2\cdot 44 \cdot 9)^2 = 1855^2 + 792^2$, cho tam giác $(792, 1855, 2017)$.
- Nếu $2017$ là cạnh góc vuông: $n^2 - m^2 = 2017^2$. Vì $2017$ là số nguyên tố nên chỉ có $n - m = 1, n + m = 2017^2 = 4068289$, cho tam giác $(2017, 2034144, 2034145)$.
*(Đan Quỳnh, Hà Nội)*

### Bài 2. Tam giác nguyên!
*Tìm tất cả tam giác có ba cạnh nguyên mà chu vi bằng diện tích.*

**Lời giải.** Gọi $a \le b \le c \in \mathbb{Z}^+$, nửa chu vi $p = \frac{a+b+c}{2}$. Đặt $x = p - a \ge y = p - b \ge z = p - c > 0$. Điều kiện Heron $\sqrt{p(p-a)(p-b)(p-c)} = 2p$ trở thành:
$$xyz = 4(x + y + z).$$
Dễ thấy $x, y, z \in \mathbb{Z}^+$, và $xyz \le 12x \Rightarrow z^2 \le yz \le 12 \Rightarrow z \in \{1, 2, 3\}$.
- $z = 1 \Rightarrow (x-4)(y-4) = 20$: nghiệm $(x; y; z) \in \{(24; 5; 1), (14; 6; 1), (9; 8; 1)\}$.
- $z = 2 \Rightarrow (x-2)(y-2) = 8$: nghiệm $(10; 3; 2), (6; 4; 2)$.
- $z = 3 \Rightarrow 3y^2 - 8y - 12 \le 0 \Rightarrow y = 3$, không cho $x$ nguyên.

Vậy có đúng $5$ tam giác nguyên thỏa mãn (trong đó có $2$ tam giác vuông):

| $x$ | $y$ | $z$ | $p$ | $a$ | $b$ | $c$ |
|---:|---:|---:|---:|---:|---:|---:|
| 24 | 5 | 1 | 30 | 6 | 25 | 29 |
| 14 | 6 | 1 | 21 | 7 | 15 | 20 |
| 9 | 8 | 1 | 18 | 9 | 10 | 17 |
| 10 | 3 | 2 | 15 | 5 | 12 | 13 |
| 6 | 4 | 2 | 12 | 6 | 8 | 10 |

*(Như Hoàng, Hà Nội)*

### Bài 3. Phân chia một tam giác đều
*Cho tam giác đều $ABC$. Vẽ đoạn $DE$ ngắn nhất ($D \in AB, E \in AC$) chia $\triangle ABC$ thành hai phần có diện tích bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-31-do-vui-tam-giac.svg' | relative_url }}" alt="Hình 1: Đoạn thẳng DE chia đôi diện tích tam giác đều ABC">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(Vũ Thanh Thảo, 11 Toán, THPT Sơn Tây, Hà Nội)*. Từ $S_{ADE} = \dfrac{1}{2}S_{ABC}$ suy ra $AD \cdot AE = \dfrac{1}{2}AB^2$. Theo định lí côsin và AM–GM:
$$DE^2 = AD^2 + AE^2 - AD \cdot AE \ge AD \cdot AE = \frac{1}{2}AB^2 \Rightarrow DE \ge \frac{AB}{\sqrt{2}}.$$
*(Lưu ý bản in gốc in nhầm $DE \ge \frac{AB}{2}$.)* Đẳng thức xảy ra khi $AD = AE = \dfrac{AB}{\sqrt{2}}$, tức vẽ $DE \parallel BC$ với $AD = AE = \dfrac{AB}{\sqrt{2}}$.
*(Việt Hải, Hà Nội)*

## Đợt hai

### Bài 1. Cắt ghép hình vuông
*Ba tấm bìa hình vuông cạnh $4\text{ cm}$ ($a$), $13\text{ cm}$ ($b$), $16\text{ cm}$ ($c$), mặt trên xanh, mặt dưới trắng. Cắt thành ít nhất bao nhiêu đa giác vuông góc để ghép thành hình vuông xanh cạnh $21\text{ cm}$, và có bao nhiêu cách?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-32-do-vui-cat-ghep.svg' | relative_url }}" alt="Bốn cách cắt ghép hình vuông cạnh 21 cm (Hình 2, 3, 4, 5)">
  <figcaption>Các cách cắt ghép tối ưu thành $6$ đa giác (Hình 2, 3, 4, 5)</figcaption>
</figure>

**Lời giải.** Vì $4^2 + 13^2 + 16^2 = 21^2$, số đa giác ít nhất là $6$. Các Hình 2, 3, 4, 5 cho 4 cách cắt ghép cơ bản; lấy đối xứng Hình 3, 4, 5 qua trục dọc cho thêm 3 cách, và chia $a$ thành 2 mảnh, $b$ thành 3 mảnh cho thêm các cách khác.
*(Việt Hải, Hà Nội)*

### Bài 2. Tháng 6 năm 2017
*Viết các số từ $1$ đến $2017$ lên bảng. Xóa ngẫu nhiên nhiều nhất bao nhiêu số để chắc chắn còn lại $6$ số và tổng của chúng?*

**Lời giải.** Xóa $332$ số, gọi $1685$ số còn lại là $a_1 < a_2 < \dots < a_{1685}$. Ta có $a_i \le 332 + i$, nên $S = a_1 + a_2 + a_3 + a_4 + a_5 \le a_{1343}$. Hai dãy $a_6 < \dots < a_{1685}$ ($1680$ số) và $a_{1344} - S < \dots < a_{1685} - S$ ($342$ số) đều nằm trong $[1; 2017]$ nhưng tổng cộng có $2022 > 2017$ phần tử, nên theo nguyên lý Dirichlet tồn tại $a_n = a_m - S \Leftrightarrow a_1+a_2+a_3+a_4+a_5+a_n = a_m$.

Ngược lại, nếu xóa $333$ số nhỏ nhất thì tổng $6$ số nhỏ nhất còn lại là $334+335+336+337+338+339 = 2019 > 2017$. Vậy đáp số là **$332$ số**.
*(Nguyễn Hiệp, Hà Nội)*

### Bài 3. Xóa những chữ số nào!
*Cho $A = 1234567891011\dots 100101102$ ($198$ chữ số). Xóa $102$ chữ số để số còn lại ($96$ chữ số): a) lớn nhất; b) nhỏ nhất.*

**Lời giải.**
a) Giữ 5 chữ số $9$ đầu tiên từ $9, 19, 29, 39, 49$ (xóa $8 + 19\cdot 4 = 84$ chữ số), kế đến chữ số $8$ trong $58$ (xóa thêm $17$, tổng $101$ chữ số), và xóa tiếp chữ số $5$ trong $59$: thu được số lớn nhất là **`99999896061...101102`**.
b) Đưa 5 chữ số $0$ đầu tiên từ $10, 20, 30, 40, 50$ lên trước (xóa $10 + 19\cdot 4 = 86$ chữ số), rồi xóa các chữ số $5$ trong $51, 52, 53$ để lấy $1, 2, 3$ (tổng $89$ chữ số), và xóa tiếp $13$ chữ số trước số $0$ của $60$ (đủ $102$ chữ số). Bỏ $5$ số $0$ vô nghĩa ở đầu được số nhỏ nhất gồm $91$ chữ số: **`12306162...102`**.
*(Như Hoàng, Hà Nội)*

## Kết quả cuộc thi Đố vui ngày hè 2017

- **Giải Nhất (1 giải):** Châu Minh Khánh (12T1, THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long).
- **Giải Nhì (2 giải):** Hoàng Minh Dũng (TP. Đồng Hới, Quảng Bình); Vũ Thanh Thảo (11 Toán, THPT Sơn Tây, Hà Nội).
- **Giải Ba (3 giải):** Cao Ngọc Toản (Thừa Thiên Huế); Lê Trí Phú (THPT chuyên Long An); Nguyễn Văn Bản (Điện Biên).
- **Giải Khuyến khích (3 giải):** Nguyễn Hương Giang (Hà Nội); Lê Ngô Nhật Huy (Bến Tre); Đàm Ngọc Hiếu (Phú Yên).
