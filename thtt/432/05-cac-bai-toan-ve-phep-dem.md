---
layout: thtt_article
title: "Các bài toán về phép đếm"
slug: "05-cac-bai-toan-ve-phep-dem"
section: "Chuẩn bị thi vào đại học"
author: "Đậu Thanh Kỳ (GV THPT Nguyễn Xuân Ôn, Diễn Châu, Nghệ An)"
issue: 432
month: "06"
year: 2013
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/432/05-cac-bai-toan-ve-phep-dem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

### I. Phương pháp chung

- **Hoán vị** ($P_n = n!$): Tất cả $n$ phần tử đều tham gia, mỗi phần tử xuất hiện đúng một lần và có phân biệt thứ tự.
- **Chỉnh hợp chập $k$ của $n$** ($A_n^k = n(n-1)\cdots(n-k+1)$): Chọn $k$ phần tử từ $n$ phần tử và có phân biệt thứ tự.
- **Tổ hợp chập $k$ của $n$** ($C_n^k = \dfrac{n!}{k!(n-k)!}$): Chọn $k$ phần tử từ $n$ phần tử và không phân biệt thứ tự.

### II. Các dạng toán

#### Dạng 1. Bài toán đếm liên quan đến thực tế

**Thí dụ 1 (Có sắp xếp).** *Có bao nhiêu cách xếp $7$ bạn $A, B, C, D, E, F, G$ vào một ghế dài sao cho:*
a) *Bạn $D$ ngồi chính giữa?*
b) *Hai bạn $A$ và $G$ ngồi ở hai đầu ghế?*

**Lời giải.** a) Xếp $D$ ở giữa có $1$ cách, $6$ bạn còn lại có $6!$ cách $\implies 1 \times 6! = 720$ cách.
b) Xếp $A, G$ ở hai đầu ghế có $2!$ cách, $5$ bạn còn lại có $5!$ cách $\implies 2! \times 5! = 240$ cách. $\blacksquare$

**Thí dụ 2 (Không sắp xếp).** *Đội thanh niên xung kích có $12$ học sinh gồm $5$ em lớp $A$, $4$ em lớp $B$ và $3$ em lớp $C$. Chọn $4$ em sao cho chúng thuộc không quá $2$ trong $3$ lớp. Có bao nhiêu cách?*

**Lời giải.** Tổng số cách chọn $4$ em là $C_{12}^4 = 495$. Số cách chọn sao cho cả $3$ lớp đều có đại diện là

$$C_5^2 C_4^1 C_3^1 + C_5^1 C_4^2 C_3^1 + C_5^1 C_4^1 C_3^2 = 120 + 90 + 60 = 270.$$

Vậy số cách thỏa mãn là $495 - 270 = 225$. $\blacksquare$

#### Dạng 2. Bài toán đếm liên quan đến số tự nhiên

**Thí dụ 3.** *Từ các chữ số $1, 2, \dots, 9$ lập được bao nhiêu số có $3$ chữ số khác nhau và:* a) *Lớn hơn $400$?* b) *Không nhỏ hơn $666$?* c) *Nhỏ hơn $345$?*

**Lời giải.** Gọi số là $\overline{a_1a_2a_3}$.
a) $a_1 \ge 4$ có $6$ cách, $\overline{a_2a_3}$ có $A_8^2$ cách $\implies 6 \cdot A_8^2 = 336$ số.
b) Nếu $a_1 \in \{7, 8, 9\}$: $3 \cdot A_8^2 = 168$ số. Nếu $a_1 = 6$ thì $a_2 \in \{7, 8, 9\}$ ($3$ cách), $a_3$ có $7$ cách $\implies 21$ số. Tổng: $189$ số.
c) Nếu $a_1 \in \{1, 2\}$: $2 \cdot A_8^2 = 112$ số. Nếu $a_1 = 3$ và $a_2 \in \{1, 2\}$: $2 \cdot 7 = 14$ số. Nếu $a_1 = 3, a_2 = 4$: $a_3 \in \{1, 2\}$ có $2$ số. Tổng: $128$ số. $\blacksquare$

**Thí dụ 4.** *Từ $\{0, 1, 2, 3, 4, 5, 7, 8, 9\}$ lập được bao nhiêu số có $5$ chữ số khác nhau:* a) *Là số chẵn?* b) *Chia hết cho $5$?*

*(Lưu ý: lời giải gốc tính trên đủ $10$ chữ số $\{0, 1, \dots, 9\}$.)*
a) $a_5 = 0$: $9 \cdot A_8^3 = 3024$ số; $a_5 \in \{2, 4, 6, 8\}$: $4 \cdot 8 \cdot A_8^3 = 10752$ số. Tổng: $13776$ số.
b) $a_5 = 0$: $3024$ số; $a_5 = 5$: $8 \cdot A_8^3 = 2688$ số. Tổng: $5712$ số. $\blacksquare$

**Thí dụ 5.** *Từ $\{1, 2, 3, 4, 5, 6\}$ lập được bao nhiêu số có $5$ chữ số khác nhau sao cho:* a) *Có mặt chữ số $3$?* b) *Có mặt cả hai chữ số $2$ và $4$?*

**Lời giải.** a) Chọn vị trí cho chữ số $3$ có $5$ cách, xếp $4$ chữ số còn lại có $A_5^4$ cách $\implies 5 \cdot A_5^4 = 600$ số.
b) Xếp $2$ và $4$ vào $5$ vị trí có $A_5^2$ cách, $3$ vị trí còn lại có $A_4^3$ cách $\implies A_5^2 \cdot A_4^3 = 480$ số. $\blacksquare$

**Thí dụ 6.** *Có bao nhiêu số tự nhiên $5$ chữ số trong đó chữ số $0$ xuất hiện đúng $2$ lần, chữ số $1$ xuất hiện đúng $1$ lần và hai chữ số còn lại đôi một khác nhau?*

**Lời giải.** Chọn $2$ vị trí (trừ vị trí đầu) cho chữ số $0$: $C_4^2$ cách; chọn $1$ vị trí cho chữ số $1$: $3$ cách; chọn và xếp $2$ chữ số từ $8$ chữ số còn lại: $A_8^2$ cách. Tổng: $C_4^2 \cdot 3 \cdot A_8^2 = 1008$ số. $\blacksquare$

**Thí dụ 7.** *Từ $\{1, 2, \dots, 9\}$ lập được bao nhiêu số có $6$ chữ số khác nhau sao cho tổng các chữ số hàng chục, hàng trăm, hàng nghìn bằng $8$?*

**Lời giải.** Gọi số là $\overline{a_1a_2a_3a_4a_5a_6}$. Từ $a_3 + a_4 + a_5 = 8$ suy ra $\{a_3, a_4, a_5\} = \{1, 2, 5\}$ hoặc $\{1, 3, 4\}$. Mỗi bộ có $3! \cdot A_6^3 = 720$ số. Tổng cộng $1440$ số. $\blacksquare$

#### Dạng 3. Bài toán đếm liên quan đến hình học

**Thí dụ 8.** *Cho $20$ đường thẳng song song $a_1, \dots, a_{20}$ và $30$ đường thẳng song song $b_1, \dots, b_{30}$ vuông góc với các đường thẳng $a_i$. Tính số hình chữ nhật tạo thành.*

**Lời giải.** Mỗi hình chữ nhật ứng duy nhất với một cặp đường $a_i, a_j$ và một cặp đường $b_m, b_n$, nên số hình chữ nhật là $C_{20}^2 \cdot C_{30}^2 = 82650$. $\blacksquare$

**Thí dụ 9.** *Đa giác đều $A_1A_2\dots A_{2n}$ nội tiếp $(O)$ có số tam giác lập từ $3$ đỉnh gấp $20$ lần số hình chữ nhật lập từ $4$ đỉnh. Tìm $n$.*

**Lời giải.** Số tam giác là $C_{2n}^3$; mỗi hình chữ nhật ứng với $2$ trong $n$ đường chéo qua tâm $O$ nên số hình chữ nhật là $C_n^2$. Giải $C_{2n}^3 = 20 C_n^2 \iff \dfrac{2n(2n-1)(2n-2)}{6} = 10n(n-1) \iff n = 8$. $\blacksquare$

### Bài tập

1. Lớp 11A có $40$ học sinh ($22$ nam, $18$ nữ). Chọn Ban cán sự gồm $4$ chức vụ: lớp trưởng, bí thư, lớp phó văn nghệ, lớp phó lao động. Tính số cách nếu: a) Tùy ý; b) Toàn nam; c) Lớp trưởng là nam và lớp phó văn nghệ là nữ.
2. Có $10$ cuốn sách khác nhau ($4$ Toán, $3$ Lí, $3$ Hóa), lấy $5$ cuốn tặng cho $5$ học sinh $A, B, C, D, E$ mỗi em một cuốn. Tính số cách nếu: a) Chỉ tặng Toán và Hóa; b) Có ít nhất $1$ cuốn Toán; c) Sau khi tặng, mỗi loại còn ít nhất $1$ cuốn.
3. Đội văn nghệ có $18$ người ($10$ nam, $8$ nữ). Chọn nhóm đồng ca $6$ người. Tính số cách nếu: a) Toàn nữ; b) Đúng $2$ nam; c) Ít nhất $5$ nữ; d) Ít nhất $1$ nam.
4. Từ $\{1, 2, 3, 4, 5, 6\}$ lập được bao nhiêu số $6$ chữ số khác nhau có tổng $3$ chữ số đầu nhỏ hơn tổng $3$ chữ số cuối đúng $1$ đơn vị?
5. Từ $\{0, 1, 2, 3, 4, 5\}$ lập được bao nhiêu số $6$ chữ số khác nhau sao cho: a) $2$ và $3$ đứng cạnh nhau? b) $4$ và $5$ không đứng cạnh nhau?
6. Có bao nhiêu số có $5$ chữ số mà tổng các chữ số là số lẻ?
7. Cho $n$ điểm ($n \ge 4$) không có $3$ điểm nào thẳng hàng, các đường nối từng cặp điểm không song song, trùng hay vuông góc nhau. Qua mỗi điểm kẻ các đường vuông góc với các đường nối $2$ điểm trong $n - 1$ điểm còn lại. Tính số giao điểm tối đa của các đường vuông góc đó.
8. Cho $d_1 \parallel d_2$, lấy $10$ điểm trên $d_1$ và $15$ điểm trên $d_2$. Lập được bao nhiêu tam giác từ $25$ điểm này?
9. Tìm số giao điểm tối đa của: a) $10$ đường thẳng; b) $6$ đường tròn; c) $10$ đường thẳng và $6$ đường tròn nói trên.
