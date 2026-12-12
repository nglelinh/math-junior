---
layout: thtt_article
title: "Bài toán tìm các chữ số của một số tự nhiên"
slug: "01-bai-toan-tim-cac-chu-so-cua-mot-so-tu-nhien"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, TP. Hải Phòng)"
issue: 461
month: "11"
year: 2015
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/461/01-bai-toan-tim-cac-chu-so-cua-mot-so-tu-nhien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Bài toán tìm chữ số của một số viết trong hệ thập phân thường gặp trong các đề thi học sinh giỏi từ lớp cuối tiểu học đến cấp THCS, THPT, trong đó học sinh được học nhiều vào năm học lớp 6 khi học về ƯC, BC, số nguyên tố, hợp số, số chính phương. Việc giải các bài toán dạng này có tác dụng lớn trong việc rèn luyện tư duy lôgic và khả năng sáng tạo cho học sinh. Bài viết này giới thiệu với bạn đọc cách giải một số dạng toán của bài toán tìm chữ số của một số thông qua một số thí dụ cụ thể.

## Dạng 1. Tìm từng chữ số bằng cách xét chữ số tận cùng của một tích

**Thí dụ 1.** *Tìm số $\overline{abcd}$ biết rằng:*

$$\overline{abcd} + \overline{bcd} + \overline{cd} + d = 4574.$$

**Lời giải.** Từ giả thiết ta có

$$1000a + 200b + 30c + 4d = 4574 \tag{1}$$

Xét hàng đơn vị có tích $4 \cdot d = \overline{\ldots 4} \Rightarrow d = 1$ hoặc $d = 6$.

- Nếu $d = 1$ thay vào $(1)$ được

$$100a + 20b + 3c = 457 \tag{2}$$

Xét hàng đơn vị có tích $3 \cdot c = \overline{\ldots 7} \Rightarrow c = 9$. Thay vào đẳng thức $(2)$ ta có $10a + 2b = 43$. Vế trái đẳng thức này là số chẵn, vế phải là số lẻ, do đó không tìm được $a, b$.

- Nếu $d = 6$ thay vào $(1)$ ta có

$$100a + 20b + 3c = 455 \tag{3}$$

Tích $3 \cdot c = \overline{\ldots 5} \Rightarrow c = 5$, thay vào $(3)$ ta có $10a + 2b = 44 \Rightarrow$ tích $2 \cdot b = \overline{\ldots 4} \Rightarrow b = 2$ hoặc $b = 7$.

Với $b = 2 \Rightarrow a = 4$; với $b = 7 \Rightarrow a = 3$.

Vậy các số $\overline{abcd}$ cần tìm là: $4256;\; 3756$.

*Nhận xét.* Lời giải bài toán trên đã dựa vào tích của một số nhân với $10$ có tận cùng $0$ và cách tìm chữ số tận cùng của các số.

**Thí dụ 2.** *Tìm số $\overline{abcd}$ biết: $\overline{abc} \cdot c = \overline{dac}$ ($a, b, c, d$ là các chữ số khác nhau).*

**Lời giải.** Từ giả thiết có

$$(100a + 10b + c)c = 100d + 10a + c \Rightarrow 100ac + 10bc + c^2 = 100d + 10a + c \tag{1}$$

Vì $c^2$ có tận cùng là $c$ (khác $0$), nên $c \in \{1, 5, 6\}$.

- Nếu $c = 1$ thì $\overline{abc} = \overline{dac}$ (loại vì $a, b, c, d$ khác nhau).
- Nếu $c = 5$ thay vào $(1)$ ta được:

$$500a + 50b + 25 = 100d + 10a + 5 \Rightarrow 50a + 5b + 2 = 10d + a \tag{2}$$

$$\Rightarrow 49a + 5b + 2 = 10d \le 90 \Rightarrow a = 1.$$

Thay vào $(2)$ được: $50 + 5b + 1 = 10d$. Khi đó tích $5b = \overline{\ldots 9} \Rightarrow$ không tìm được $b$.

- Nếu $c = 6$ thay vào $(1)$ ta được

$$60a + 6b + 3 = 10d + a \tag{3}$$

$$\Rightarrow 59a + 6b + 3 = 10d \le 90 \Rightarrow a = 1.$$

Thay vào $(3)$: $59 + 6b + 3 = 10d \Rightarrow 62 + 6b = 10d \Rightarrow 6b < 30$ và $6b = \overline{\ldots 8} \Rightarrow b = 3 \Rightarrow d = 8$.

Vậy số $\overline{abcd} = 1368$.

*Nhận xét.* Lời giải bài toán trên sử dụng tính chất $c^2$ và $c$ có cùng chữ số tận cùng khi $c$ có tận cùng là $0, 1, 5, 6$ và cách tìm chữ số tận cùng của các số. Trong cách xét các chữ số tận cùng để tìm các chữ số ta tìm lần lượt từng chữ số.

## Dạng 2. Sử dụng các tính chất chia hết

**Thí dụ 3.** *Tìm các chữ số $a, b, c$ biết: $\overline{abc} - \overline{ca} = \overline{ca} - \overline{ac}$.*

**Lời giải.** Ta có $\overline{ca} - \overline{ac} < 100 \Rightarrow \overline{abc} - \overline{ca} < 100 \Rightarrow \overline{abc} < 200$. Do đó $a = 1$.

Ta có phép tính: $\overline{1bc} - \overline{c1} = \overline{c1} - \overline{1c}$

$$\Rightarrow 100 + 10b + c - 10c - 1 = 10c + 1 - 10 - c \Rightarrow 10b + 108 = 18c \Rightarrow 5b + 54 = 9c \tag{1}$$

$$\Rightarrow 5b \;\vdots\; 9 \Rightarrow b \;\vdots\; 9 \Rightarrow b \in \{0; 9\}.$$

- Với $b = 0$ thay vào $(1) \Rightarrow 9c = 54 \Rightarrow c = 6$.
- Với $b = 9$ thay vào $(1) \Rightarrow 5 \cdot 9 + 54 = 9c \Rightarrow c = 11$ (loại).

Vậy $a = 1, b = 0, c = 6$.

*Nhận xét.* Lời giải bài toán trên dựa vào số chữ số của các số sẽ tìm được giới hạn giá trị của các chữ số. Sau đó sử dụng dấu hiệu chia hết cho $9$ tìm được các chữ số còn lại.

**Thí dụ 4.** *Tìm số $\overline{abcdmn}$ biết: $\overline{abcdmn} \cdot 2 = \overline{cdmnab}$.*

**Lời giải.** Từ $\overline{abcdmn} \cdot 2 = \overline{cdmnab}$

$$\Rightarrow (\overline{ab} \cdot 10000 + \overline{cdmn}) \cdot 2 = \overline{cdmn} \cdot 100 + \overline{ab}$$

$$\Rightarrow 20000 \cdot \overline{ab} + 2 \cdot \overline{cdmn} = 100 \cdot \overline{cdmn} + \overline{ab} \Rightarrow 19999 \cdot \overline{ab} = 98 \cdot \overline{cdmn}$$

$$\Rightarrow 2857 \cdot \overline{ab} = 14 \cdot \overline{cdmn} \Rightarrow 14 \cdot \overline{cdmn} \;\vdots\; 2857.$$

Mà $(2857, 14) = 1 \Rightarrow \overline{cdmn} \;\vdots\; 2857 \Rightarrow \overline{cdmn} \in \{2857;\; 5714;\; 8571\}$.

- Với $\overline{cdmn} = 2857 \Rightarrow \overline{ab} = 14 \Rightarrow \overline{abcdmn} = 142857$.
- Với $\overline{cdmn} = 2 \cdot 2857 \Rightarrow \overline{ab} = 28 \Rightarrow \overline{abcdmn} = 285714$.
- Với $\overline{cdmn} = 3 \cdot 2857 \Rightarrow \overline{ab} = 42 \Rightarrow \overline{abcdmn} = 428571$.

Vậy các số $\overline{abcdmn}$ cần tìm là: $142857;\; 285714;\; 428571$.

*Nhận xét.* Lời giải trên sử dụng tính chất chia hết: Với $a, b, c \in \mathbb{N}^*$, $ab \;\vdots\; c$ mà $(b, c) = 1$ thì $a \;\vdots\; c$. Đồng thời dựa vào giả thiết bài toán ta chia số cần tìm ra thành $2$ nhóm là số $\overline{ab}$, $\overline{cdmn}$ chứ không nên tìm đơn lẻ từng chữ số.

**Thí dụ 5.** *Tìm số $\overline{ab}$ biết: $\overline{1999ab} = 37k$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Theo đề bài có:

$$\overline{1999ab} \;\vdots\; 37 \Rightarrow (199900 + \overline{ab}) \;\vdots\; 37 \Rightarrow (5402 \cdot 37 + 26 + \overline{ab}) \;\vdots\; 37 \Rightarrow (26 + \overline{ab}) \;\vdots\; 37;$$

$$0 < 26 + \overline{ab} < 126 \Rightarrow 26 + \overline{ab} \in \{37;\; 74;\; 111\}.$$

- Với $26 + \overline{ab} = 37 \Rightarrow \overline{ab} = 11$.
- Với $26 + \overline{ab} = 74 \Rightarrow \overline{ab} = 48$.
- Với $26 + \overline{ab} = 111 \Rightarrow \overline{ab} = 85$.

Vậy các số $\overline{ab}$ cần tìm là: $11;\; 48;\; 85$.

*Nhận xét.* Lời giải bài toán trên sử dụng tính chất chia hết của một tổng. Vận dụng tính chất này ta tách số bị chia đã cho thành hai phần trong đó có một phần chia hết cho số chia. Trong bài này ta tìm gộp cả hai chữ số $a, b$.

**Thí dụ 6.** *Tìm các chữ số $a, b$ sao cho: $\overline{19ab}$ chia hết cho $5$ và $8$.*

**Lời giải.**

*Cách 1.* Từ $\overline{19ab} \;\vdots\; 5 \Rightarrow b = 0$ hoặc $b = 5$.

- Với $b = 0$ ta có $\overline{19a0} \;\vdots\; 8 \Rightarrow (1900 + 10a) \;\vdots\; 8 \Rightarrow (4 + 2a) \;\vdots\; 8 \Rightarrow (4 + 2a) \in \{8;\; 16\}$.
  - Với $4 + 2a = 8 \Rightarrow a = 2 \Rightarrow (a, b) = (2; 0)$.
  - Với $4 + 2a = 16 \Rightarrow a = 6 \Rightarrow (a, b) = (6; 0)$.
- Với $b = 5$ ta có $\overline{19a5} \;\vdots\; 8 \Rightarrow (1905 + 10a) \;\vdots\; 8 \Rightarrow (1 + 2a) \;\vdots\; 8$ (loại).

Vậy cặp $(a, b)$ cần tìm là: $(2; 0),\; (6; 0)$.

*Cách 2.* Từ $\overline{19ab}$ chia hết cho $5$ và $8$ $\Rightarrow \overline{19ab} \;\vdots\; \operatorname{BCNN}(5; 8) \Rightarrow \overline{19ab} \;\vdots\; 40 \Rightarrow (1900 + \overline{ab}) \;\vdots\; 40 \Rightarrow (40 \cdot 47 + 20 + \overline{ab}) \;\vdots\; 40 \Rightarrow (20 + \overline{ab}) \;\vdots\; 40$, mà $0 \le \overline{ab} < 100 \Rightarrow 20 + \overline{ab} \in \{40;\; 80\} \Rightarrow \overline{ab} \in \{20;\; 60\}$.

*Nhận xét.* Trong cách 1) số cần tìm chia hết cho $5$ và cho $8$. Mà dấu hiệu chia hết cho $5$ có tận cùng $0$ và $5$, vậy nên xét dấu hiệu chia cho $5$ trước rồi mới xét tới các dấu hiệu khác. Trong cách 2) sử dụng tính chất chia hết là $A \;\vdots\; m,\; A \;\vdots\; n$ thì $A \;\vdots\; \operatorname{BCNN}(m, n)$. Cách 2 làm bài gọn hơn nhưng chỉ nên sử dụng với $2$ chữ số ($3$ chữ số) cần tìm viết liền nhau.

**Thí dụ 7.** *Tìm các chữ số $a, b$ sao cho: $\overline{62ab427} \;\vdots\; 99$.*

**Lời giải.**

*Cách 1.* $A = \overline{62ab427} \;\vdots\; 99 \Leftrightarrow A \;\vdots\; 11$ và $A \;\vdots\; 9$.

- Với $A \;\vdots\; 11 \Leftrightarrow (7 + 4 + a + 6) - (2 + b + 2) \;\vdots\; 11 \Leftrightarrow (13 + a - b) \;\vdots\; 11 \Leftrightarrow (2 + a - b) \;\vdots\; 11$ $(1)$.
- Với $A \;\vdots\; 9 \Leftrightarrow (6 + 2 + a + b + 4 + 2 + 7) \;\vdots\; 9 \Leftrightarrow (a + b + 21) \;\vdots\; 9 \Leftrightarrow (a + b + 3) \;\vdots\; 9 \Leftrightarrow (a + b + 3) \in \{9;\; 18\} \Leftrightarrow a + b \in \{6;\; 15\}$.

Từ $(1)$ suy ra $a - b = 9$ ($a > b$) hoặc $b - a = 2$ ($b > a$). Ta có các trường hợp:

- $\begin{cases} a - b = 9 \\ a + b = 6 \end{cases}$ (loại); $\quad \begin{cases} a - b = 9 \\ a + b = 15 \end{cases} \Leftrightarrow \begin{cases} a = 12 \\ b = 3 \end{cases}$ (loại);
- $\begin{cases} b - a = 2 \\ b + a = 15 \end{cases}$ (loại); $\quad \begin{cases} b - a = 2 \\ a + b = 6 \end{cases} \Leftrightarrow \begin{cases} a = 2 \\ b = 4. \end{cases}$

Vậy cặp $(a, b)$ là $(2; 4)$ và có số $6224427$.

*Cách 2.* $\overline{62ab427} \;\vdots\; 99 \Leftrightarrow (62630 \cdot 99 + 57 + 99 \cdot 10 \cdot \overline{ab} + 10 \cdot \overline{ab}) \;\vdots\; 99 \Leftrightarrow (10 \cdot \overline{ab} + 57) \;\vdots\; 99 \Leftrightarrow 10 \cdot \overline{ab} + 57 = k \cdot 99$, $k \in \{1; 2; 3; \ldots; 10\}$, $k \cdot 99$ có tận cùng là $7$. Suy ra $k = 3$, do đó $10 \cdot \overline{ab} + 57 = 3 \cdot 99 \Rightarrow \overline{ab} = 24$.

Vậy cặp $(a, b)$ là $(2; 4)$ và có số $6224427$.

*Nhận xét.* Lời giải cách 1 sử dụng dấu hiệu chia hết cho $11$: số $A = \overline{\ldots a_5 a_4 a_3 a_2 a_1 a_0} \;\vdots\; 11 \Leftrightarrow |(a_0 + a_2 + a_4 + \cdots) - (a_1 + a_3 + a_5 + \cdots)| \;\vdots\; 11$ và sử dụng tính chất: Với $(m, n) = 1$ thì $A \;\vdots\; m$ và $A \;\vdots\; n \Leftrightarrow A \;\vdots\; (mn)$.

**Thí dụ 8.** *Tìm các chữ số $a, b, c, d$ và $*$ biết: $\overline{abcd0} + \overline{abcd} = \overline{5482*}$ (các chữ số $a, b, c, d$, và $*$ có thể giống nhau).*

**Lời giải.** Từ giả thiết ta có:

$$10 \cdot \overline{abcd} + \overline{abcd} = \overline{5482*} \Rightarrow 11 \cdot \overline{abcd} = \overline{5482*} \Rightarrow \overline{5482*} \;\vdots\; 11$$

$$\Rightarrow (54820 + *) \;\vdots\; 11 \Rightarrow (11 \cdot 4983 + 7 + *) \;\vdots\; 11 \Rightarrow (7 + *) \;\vdots\; 11 \Rightarrow 7 + * = 11 \Rightarrow * = 4.$$

Vậy $11 \cdot \overline{abcd} = 54824 \Rightarrow \overline{abcd} = 4984$. Vậy bộ giá trị $(a, b, c, d)$ là $(4; 9; 8; 4)$ và $* = 4$.

*Nhận xét.* Trong lời giải trên đã chọn số $\overline{abcd}$ thành một nhóm. Từ đó sẽ tìm cả số $\overline{abcd}$ chứ không tìm đơn lẻ từng chữ số.

**Thí dụ 9.** *Tìm số $\overline{abc}$ biết: $(\overline{abc} + \overline{cba}) \;\vdots\; 68$ (các chữ số $a, b, c$ có thể giống nhau).*

**Lời giải.** Từ $(\overline{abc} + \overline{cba}) \;\vdots\; 68$ và $68 = 4 \cdot 17$, ta có:

$$(100a + 10b + c + 100c + 10b + a) \;\vdots\; 68 \Rightarrow 101(a + c) + 20b \;\vdots\; 4 \cdot 17, \text{ với } (4; 17) = 1.$$

- Xét $101(a + c) + 20b \;\vdots\; 4 \Rightarrow 101(a + c) \;\vdots\; 4 \Rightarrow (a + c) \;\vdots\; 4 \Rightarrow a + c \in \{4;\; 8;\; 12;\; 16\}$ $(1)$.
- Xét $101(a + c) + 20b \;\vdots\; 17 \Rightarrow 17b + 102(a + c) + 3b - (a + c) \;\vdots\; 17 \Rightarrow 3b - (a + c) \;\vdots\; 17 \Rightarrow 3b - (a + c) \in \{0;\; 17\}$.
  - Nếu $3b - (a + c) = 17 \Rightarrow 3b > 17 \Rightarrow b \in \{6; 7; 8; 9\}$.
    - Với $b = 6 \Rightarrow a + c = 1$ (loại vì $a + c \;\vdots\; 4$).
    - Với $b = 7 \Rightarrow a + c = 4$ (chọn) $\Rightarrow \overline{abc} \in \{173;\; 272;\; 371\}$.
    - Với $b = 8 \Rightarrow a + c = 7$ (loại vì $a + c \;\vdots\; 4$).
    - Với $b = 9 \Rightarrow a + c = 10$ (loại).
  - Nếu $3b - (a + c) = 0 \Rightarrow 3b = a + c \Rightarrow 3b \in \{4;\; 8;\; 12;\; 16\} \Rightarrow 3b = 12 \Rightarrow b = 4,\; a + c = 12$.
    Các cặp $(a; c)$ là: $(3; 9),\; (4; 8),\; (5; 7),\; (6; 6),\; (7; 5),\; (8; 4),\; (9; 3)$ $\Rightarrow \overline{abc} \in \{349;\; 448;\; 547;\; 646;\; 745;\; 844;\; 943\}$.

Kết hợp các trường hợp các số $\overline{abc}$ cần tìm là: $173;\; 272;\; 371;\; 349;\; 448;\; 547;\; 646;\; 745;\; 844;\; 943$.

*Nhận xét.* Lời giải trên đã sử dụng tính chất: Với $(m, n) = 1$ thì $A \;\vdots\; (m \cdot n) \Leftrightarrow A \;\vdots\; m$ và $A \;\vdots\; n$. Cần chú ý vai trò $a$ và $c$ như nhau cho nên nhóm $(a + c)$ thành một nhóm.

**Thí dụ 10.** *Tìm các chữ số $a, b, c$ biết: $\overline{abbc} = \overline{ab} \cdot \overline{ac} \cdot 7$.*

**Lời giải.** Từ giả thiết ta có:

$$100 \cdot \overline{ab} + \overline{bc} = \overline{ab} \cdot \overline{ac} \cdot 7 \Leftrightarrow \overline{bc} = \overline{ab} \cdot (7 \cdot \overline{ac} - 100) \tag{1}$$

Từ $(1)$ suy ra $\overline{bc}$ chia hết cho $\overline{ab}$ và thương $k = 7 \cdot \overline{ac} - 100 \le 9 \Rightarrow 7 \cdot \overline{ac} \le 109 \Rightarrow a = 1$.

Ta có $k = 7 \cdot \overline{1c} - 100 \le 9 \Rightarrow k = 7(10 + c) - 100 \le 9 \Rightarrow 7c \le 39$. Từ $k = 7c - 30 > 0 \Rightarrow c = 5,\; k = 5$.

Thay $k = 5, c = 5$ vào $(1)$ suy ra: $10b + 5 = (10 + b) \cdot 5 \Rightarrow 5b = 45 \Rightarrow b = 9$.

Vậy bộ $(a, b, c)$ cần tìm là $(1; 9; 5)$.

*Nhận xét.* Lời giải trên vận dụng tính chất: Nếu số bị chia và số chia có hai chữ số thì thương là số có một chữ số. Tính chất này được sử dụng trong trường hợp số bị chia, số chia có hai, ba, bốn chữ số để giới hạn giá trị các chữ số.

**Thí dụ 11.** *Tìm các chữ số $a, b, c$ biết:*

$$\frac{1}{\overline{ab} \cdot \overline{bc}} + \frac{1}{\overline{bc} \cdot \overline{ca}} + \frac{1}{\overline{ca} \cdot \overline{ab}} = \frac{11}{3321}.$$

**Lời giải.** Quy đồng mẫu số ta được:

$$81 \cdot 41 \cdot (\overline{ca} + \overline{ab} + \overline{bc}) = 11 \cdot \overline{ca} \cdot \overline{ab} \cdot \overline{bc} \tag{1}$$

Do $41$ là số nguyên tố và là ước của vế phải $(1)$ nên $41$ phải là ước của một trong ba số $\overline{ca}, \overline{ab}, \overline{bc}$. Chẳng hạn $\overline{ca} \;\vdots\; 41 \Rightarrow \overline{ca} \in \{41;\; 82\}$. Xét hai trường hợp:

- Nếu $\overline{ca} = 41 \Rightarrow a = 1;\; c = 4$. Thay vào $(1)$ ta có

$$81(41 + \overline{1b} + \overline{b4}) = 11 \cdot \overline{1b} \cdot \overline{b4} \tag{2}$$

Vì $(81, 11) = 1$ nên $81$ là ước của $\overline{1b} \cdot \overline{b4}$, mà $\overline{1b}$ không chia hết cho $27$ suy ra $\overline{b4} \;\vdots\; 9 \Rightarrow b = 5$. Thay $b = 5$ vào $(2)$ ta thấy thoả mãn. Lập luận tương tự với $\overline{ab} \;\vdots\; 41$ hoặc $\overline{bc} \;\vdots\; 41$.

- Nếu $\overline{ca} = 82 \Rightarrow a = 2;\; c = 8$. Thay vào $(1)$ ta có

$$81(82 + \overline{2b} + \overline{b8}) = 22 \cdot \overline{2b} \cdot \overline{b8} \tag{3}$$

Vế phải của $(3)$ chẵn nên ở vế trái $(3)$ chẵn $\Rightarrow b$ là số chẵn. Từ $(3)$, do $(81; 22) = 1$ nên $\overline{2b} \cdot \overline{b8} \;\vdots\; 81$, mà $\overline{2b}$ không thể chia hết cho $81 \Rightarrow \overline{b8} \;\vdots\; 3$, $b$ là số chẵn $\Rightarrow b = 4$. Khi đó $24 \cdot 48$ không chia hết cho $81$, do đó không tìm được $b$.

Vậy các bộ số $(a, b, c)$ cần tìm là: $(1; 5; 4),\; (5; 4; 1),\; (4; 1; 5)$.

*Nhận xét.* Trong bài toán trên sử dụng tính chất:
- Cho $a$ là số nguyên tố, $mn \;\vdots\; a$ thì $m \;\vdots\; a$ hoặc $n \;\vdots\; a$.
- Nếu $ab \;\vdots\; 3^4$ và $a$ không chia hết cho $3^3$ thì $b \;\vdots\; 3^2$.

## Dạng 3. Sử dụng tính chất của số chính phương

**Thí dụ 12.** *Tìm các chữ số $a, b$ sao cho: $\overline{ab} + \overline{ba} = k^2$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Từ $\overline{ab} + \overline{ba} = k^2 \Leftrightarrow 11(a + b) = k^2$ ($k \in \mathbb{N}^*$) $\Rightarrow (a + b) \;\vdots\; 11$, $0 < a + b < 20 \Rightarrow a + b = 11 = 9 + 2 = 2 + 9 = 8 + 3 = 3 + 8 = 7 + 4 = 4 + 7 = 6 + 5 = 5 + 6$.

Thử lại, các cặp $(a, b)$ cần tìm là: $(9; 2),\; (2; 9),\; (8; 3),\; (3; 8),\; (7; 4),\; (4; 7),\; (6; 5),\; (5; 6)$.

*Nhận xét.* Trong lời giải trên đã sử dụng tính chất của số chính phương là: Với $a$ là số nguyên tố, $ab = k^2$ thì $b \;\vdots\; a$ (hoặc $b = am^2$).

**Thí dụ 13.** *Tìm chữ số $a$ biết: $\overline{(a + 1)a(a + 2)(a + 3)} = k^2$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Để số đã cho là số chính phương thì $a + 3 \in \{4; 5; 6; 9\} \Rightarrow a \in \{1; 2; 3; 6\}$. Ta có các số tương ứng là: $2134;\; 3245;\; 4356;\; 7689$. Trong các số trên chỉ có $4356 = 66^2$ thoả mãn, vậy $a = 3$.

*Nhận xét.* Trong lời giải trên sử dụng tính chất số tận cùng của một số chính phương: Một số chính phương có tận cùng là $0, 1, 4, 5, 6, 9$. Một số chính phương không thể có tận cùng là $2, 3, 7, 8$.

**Thí dụ 14.** *Tìm các chữ số $a, b$ biết: $\overline{aabb} = k^2$ ($k \in \mathbb{N}^*$).*

**Lời giải.** Từ $\overline{aabb} = k^2$ ($k \in \mathbb{N}^*$)

$$\Rightarrow \overline{aa} \cdot 100 + \overline{bb} = k^2 \Rightarrow 11a \cdot 100 + 11b = k^2 \Rightarrow 11(100a + b) = k^2 \tag{1}$$

$$\Rightarrow (100a + b) \;\vdots\; 11 \Rightarrow 99a + (a + b) \;\vdots\; 11.$$

Do đó $(a + b) \;\vdots\; 11$; $0 < a + b < 20 \Rightarrow a + b = 11$. Thay $a + b = 11$ vào $(1)$ ta có:

$$11(99a + a + b) = k^2 \Rightarrow 11^2(9a + 1) = k^2 \Rightarrow 9a + 1 \text{ là số chính phương.}$$

Xét bảng sau:

| $a$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
|---|---|---|---|---|---|---|---|---|---|
| $9a$ | $9$ | $18$ | $27$ | $36$ | $45$ | $54$ | $63$ | $72$ | $81$ |
| $9a+1$ | $10$ | $19$ | $28$ | $37$ | $46$ | $55$ | $64$ | $73$ | $82$ |

Trong các số trên chỉ có $9a + 1 = 64 = 8^2$ thoả mãn. Do đó $a = 7,\; b = 11 - 7 = 4$.

*Nhận xét.* Lời giải trên đã sử dụng tính chất của số chính phương là:
- Với $a$ là số nguyên tố $ab = k^2$ thì $b \;\vdots\; a$ (hoặc $b = am^2$).
- Cho $a^2 b = k^2$ thì $b$ là số chính phương.

**Thí dụ 15.** *Tìm số $\overline{abcd}$ sao cho: $\overline{abcd} = k^2$ ($k \in \mathbb{N}^*$) và $\overline{ab} - \overline{cd} = 1$ (các chữ số $a, b, c, d$ có thể giống nhau).*

**Lời giải.** Từ $\overline{abcd} = k^2$

$$\Rightarrow k^2 = 100 \cdot \overline{ab} + \overline{cd} = 100(1 + \overline{cd}) + \overline{cd} \Rightarrow k^2 = 100 + 101 \cdot \overline{cd}$$

$$\Rightarrow 101 \cdot \overline{cd} = k^2 - 100 \Rightarrow 101 \cdot \overline{cd} = (k + 10)(k - 10).$$

Do $k < 100 \Rightarrow k - 10 < 101$ và $101$ là số nguyên tố $\Rightarrow k + 10 \;\vdots\; 101 \Rightarrow k + 10 = 101 \Leftrightarrow k = 91$.

Suy ra $\overline{abcd} = 91^2 = 8281$.

*Nhận xét.* Để giải bài toán trên cần tìm được giá trị $k$ thì sẽ tìm được số $\overline{abcd}$, và ta đã giới hạn giá trị của $k$ dựa vào đánh giá $1000 < k^2 < 10000$.

**Thí dụ 16.** *Tìm số $\overline{abcd}$ sao cho: $\overline{abcd} + 72 = k^2$ ($k \in \mathbb{N}^*$) và $\overline{abd} = (b + d - 2a)^2$.*

**Lời giải.** Vì $a \ge 1,\; 0 \le b, c, d \le 9 \Rightarrow b + d - 2a \le 16$.

Từ $\overline{abd} = (b + d - 2a)^2 \Rightarrow 10^2 \le \overline{abd} \le 16^2 \Rightarrow \overline{abd} \in \{10^2; 11^2; 12^2; 13^2; 14^2; 15^2; 16^2\}$.

Do $\overline{abcd} + 72 = k^2$ ($k \in \mathbb{N}^*$) suy ra $d \in \{2; 3; 4; 7; 8; 9\}$. Khi đó $\overline{abd} = 12^2;\; \overline{abd} = 13^2$.

- Nếu $\overline{abd} = 12^2 = 144$ thì $144 = (4 + 4 - 2)^2$ (loại). Do đó $\overline{abd} = 12^2$ không xảy ra.
- Nếu $\overline{abd} = 13^2 = 169$ thì $169 = (6 + 9 - 2 \cdot 1)^2$ (đúng). Do đó $\overline{abd} = 169$.

Suy ra $\overline{16c9} + 72 = k^2 \Rightarrow k$ là số lẻ.

Ta có $1609 + 72 \le \overline{16c9} + 72 \le 1699 + 72 \Rightarrow 41^2 \le k^2 < 43^2 \Rightarrow k = 41$.

Suy ra $\overline{abcd} + 72 = 41^2 \Rightarrow \overline{abcd} = 1609$. Vậy số $\overline{abcd} = 1609$.

**Thí dụ 17.** *Tìm số $\overline{ab}$ sao cho: $\overline{ab}$ là số nguyên tố và $(\overline{ab} - \overline{ba})$ là số chính phương.*

**Lời giải.** Ta có $\overline{ab} - \overline{ba} = 10a + b - (10b + a) = 9(a - b) = 3^2(a - b)$.

Để cho $\overline{ab} - \overline{ba}$ là số chính phương ($a > b$) thì $a - b$ là số chính phương thỏa mãn $1 \le a - b \le 8$. Suy ra $a - b \in \{1; 4\}$.

- Với $a - b = 1 \Rightarrow \overline{ab} \in \{21; 32; 43; 54; 65; 76; 87; 98\}$. Trong các số trên chỉ có số $\overline{ab} = 43$ là số nguyên tố.
- Với $a - b = 4 \Rightarrow \overline{ab} \in \{51; 62; 73; 84; 95\}$. Trong các số trên có số $\overline{ab} = 73$ là số nguyên tố.

Vậy các số $\overline{ab}$ cần tìm là: $43;\; 73$.

## Dạng 4. Ước lượng giá trị của biểu thức nào đó chứa các chữ số để giảm bớt các trường hợp cần xét

**Thí dụ 18.** *Tìm số $\overline{abcd}$ sao cho: $\overline{abcd} + \overline{abc} + \overline{ab} + a = 4321$.*

**Lời giải.** Từ giả thiết ta có:

$$1111a + 111b + 11c + d = 4321 \tag{1}$$

Vì $b, c, d$ đều nhỏ hơn $10$ nên

$$1111a = 4321 - (111b + 11c + d) > 4321 - (1110 + 110 + 10) = 3091$$

$$\Rightarrow 3091 < 1111a < 4321 \Rightarrow a = 3.$$

Thay vào $(1)$ ta có: $1111 \cdot 3 + 111b + 11c + d = 4321 \Rightarrow 111b + 11c + d = 988$ $(2)$.

Lập luận tương tự có: $868 < 111b < 988 \Rightarrow b = 8$.

Thay vào $(2)$ ta có: $111 \cdot 8 + 11c + d = 988 \Rightarrow 11c + d = 100 \Rightarrow 90 < 11c < 100 \Rightarrow c = 9 \Rightarrow d = 1$.

Vậy $\overline{abcd} = 3891$.

**Thí dụ 19.** *Tìm các chữ số $a, b, c, d, e, f$ trong mỗi phép tính sau, biết rằng hai chữ số $a, b$ hơn kém nhau $1$ đơn vị:*
- a) $\overline{ab5} \cdot \overline{cdef} = 2712960$;
- b) $\overline{a0b} \cdot \overline{cdef} = 600400$;
- c) $\overline{ab5c} \cdot \overline{bac} = 761436$.

**Lời giải.**

a) Ta có $\overline{ab5} = 100a + 10b + 5$.
- Nếu $a = b + 1 \Rightarrow \overline{ab5} = 110b + 105 \Rightarrow \overline{cdef} = \dfrac{2712960}{110b + 105} \in \mathbb{N}^*$. Thay $b = 0; 1; 2; \ldots; 8$ vào ta thấy các trường hợp này đều bị loại.
- Nếu $b = a + 1 \Rightarrow \overline{ab5} = 110a + 15 \Rightarrow \overline{cdef} = \dfrac{2712960}{110a + 15} \in \mathbb{N}^*$. Thay $a = 1; 2; 3; \ldots; 8$ vào ta được trường hợp $a = 7$ thỏa mãn. Suy ra $b = 8,\; \overline{cdef} = 3456$.

b) Tương tự câu a) ta tìm được: $a = 1,\; b = 0,\; \overline{cdef} = 6004$ hoặc $a = 3,\; b = 4,\; \overline{cdef} = 1975$.

c) Từ $\overline{ab5c} \cdot \overline{bac} = 761436 \Rightarrow c \in \{4; 6\}$.
- Với $c = 4 \Rightarrow \overline{bac} = \overline{ba4} = 100b + 10a + 4$.
  - Nếu $a = b + 1 \Rightarrow \overline{ba4} = 100b + 10(b + 1) + 4 = 110b + 14 \Rightarrow \overline{ab54} = \dfrac{761436}{110b + 14} \in \mathbb{N}^*$. Thay $b = 1; 2; 3; \ldots; 8$ vào được trường hợp $b = 2$ thỏa mãn. Suy ra $a = 3$.
  - Nếu $b = a + 1 \Rightarrow \overline{ba4} = 100b + 10a + 4 = 110a + 104 \Rightarrow \overline{ab54} = \dfrac{761436}{110a + 104} \in \mathbb{N}^*$. Thay $a = 1; 2; 3; \ldots; 8$ vào ta thấy các trường hợp này đều bị loại.
- Với $c = 6 \Rightarrow \overline{bac} = \overline{ba6} = 100b + 10a + 6$. Làm tương tự ta không tìm được $a, b$ thỏa mãn bài toán. Vậy $a = 3,\; b = 2,\; c = 4$.

*Nhận xét.* Để giải phần a), b), ta biểu diễn $\overline{cdef}$ theo chữ số $a$ hoặc $b$ dưới dạng phân số, mà $\overline{cdef}$ là số tự nhiên. Sau đó dùng phép thử sẽ tìm được số $\overline{cdef}$ (có thể kết hợp với máy tính thì phép thử nhanh hơn).

## Bài tập đề nghị

1. Tìm các chữ số $a, b$ sao cho: $\overline{1235679a4b} \;\vdots\; 24$.
2. Tìm số $\overline{abc}$ biết: $9a = 5b + 4c$ ($a, b, c$ là các chữ số khác nhau).
3. Tìm số $\overline{ab}$ biết: $\overline{ab} = (a + b)^2$.
4. Tìm số $\overline{abc}$ biết: $\overline{abc} = (a + b + c)^3$.
5. Tìm số $\overline{abcd}$ biết: $\overline{abcd} = (\overline{ab} + \overline{cd})^2$.
6. Tìm các chữ số $x, y, a, b$ biết: $\overline{xxyy} = \overline{aa} \cdot \overline{bb}$.
7. Tìm các số $A = \overline{a_2 a_3 a_4 \ldots a_n}$ nhỏ nhất biết: $\overline{1a_2 a_3 a_4 \ldots a_n} = 2 \cdot \overline{a_2 a_3 a_4 \ldots a_n 1}$.
