---
layout: thtt_article
title: "Kĩ thuật chọn điểm rơi trong bất đẳng thức Cô-si"
slug: "06-ki-thuat-chon-diem-roi-trong-bat-dang-thuc-co-si"
section: "Phương pháp giải toán"
author: "Trần Phương"
issue: 325
month: "07"
year: 2004
magazine_pages: "8–11"
pages: "8–11"
lang: vi
permalink: /thtt/325/06-ki-thuat-chon-diem-roi-trong-bat-dang-thuc-co-si/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*(Trung tâm CENSIP Hà Nội)*

Trong bài này sử dụng kí hiệu $\operatorname{Min}, \operatorname{Max}$ để chỉ giá trị nhỏ nhất, giá trị lớn nhất của biểu thức.

### 1. Bất đẳng thức Cô-si

$$a_1 + a_2 + \dots + a_n \ge n\sqrt[n]{a_1 a_2 \dots a_n} \quad \text{với mọi } a_i \ge 0.$$

Đẳng thức xảy ra $\Leftrightarrow a_1 = a_2 = \dots = a_n$.

### 2. Bài toán xuất phát

*Cho $a, b > 0$. Tìm $\operatorname{Min}$ của $S = \dfrac{a}{b} + \dfrac{b}{a}$.*

**Lời giải.** Sử dụng BĐT Cô-si:
$$S = \frac{a}{b} + \frac{b}{a} \ge 2\sqrt{\frac{a}{b} \cdot \frac{b}{a}} = 2.$$

Với $a = b$ thì $\operatorname{Min} S = 2$.

### 3. Làm quen với điểm rơi trong BĐT Cô-si

*Nhận xét.* Từ bài toán trên ta có thể thay đổi miền xác định để có các bài toán sau:

#### Bài 1
*Cho $a \ge 3$. Tìm $\operatorname{Min}$ của $S = a + \dfrac{1}{a}$.*

**Bình luận và lời giải:**
- *Sai lầm thường gặp:* $S = a + \dfrac{1}{a} \ge 2\sqrt{a \cdot \dfrac{1}{a}} = 2 \Rightarrow \operatorname{Min} S = 2$.
- *Nguyên nhân sai lầm:* $\operatorname{Min} S = 2 \Leftrightarrow a = \dfrac{1}{a} = 1$, mâu thuẫn với giả thiết $a \ge 3$.
- *Phân tích và tìm tòi lời giải:* Xét bảng biến thiên của $a$, $\dfrac{1}{a}$ và $S$ để dự đoán $\operatorname{Min} S$:

| $a$ | $3$ | $4$ | $5$ | $\dots$ | $19$ | $20$ |
|---|---|---|---|---|---|---|
| $\dfrac{1}{a}$ | $\dfrac{1}{3}$ | $\dfrac{1}{4}$ | $\dfrac{1}{5}$ | $\dots$ | $\dfrac{1}{19}$ | $\dfrac{1}{20}$ |
| $S$ | $3\dfrac{1}{3}$ | $4\dfrac{1}{4}$ | $5\dfrac{1}{5}$ | $\dots$ | $19\dfrac{1}{19}$ | $20\dfrac{1}{20}$ |

Nhìn bảng biến thiên ta thấy khi $a$ tăng thì $S$ càng lớn và từ đó dẫn đến dự đoán khi $a = 3$ thì $S$ nhận giá trị nhỏ nhất. Để dễ hiểu và tạo sự ấn tượng ta sẽ nói rằng $\operatorname{Min} S = \dfrac{10}{3}$ đạt tại **điểm rơi** $a = 3$.

Do BĐT Cô-si xảy ra dấu bằng tại điều kiện các số tham gia phải bằng nhau nên ta đưa vào tham số $\alpha$ sao cho tại điểm rơi $a = 3$ thì cặp số $\dfrac{a}{\alpha}$ và $\dfrac{1}{a}$ phải bằng nhau.

- *Xác định điểm rơi:* $a = 3$ cho cặp số $\dfrac{a}{\alpha} = \dfrac{3}{\alpha}$ và $\dfrac{1}{a} = \dfrac{1}{3}$ thì phải xảy ra $\dfrac{1}{3} = \dfrac{3}{\alpha} \Rightarrow \alpha = 9$.

Từ đó ta biến đổi $S$ theo điểm rơi này.

- *Lời giải đúng:*
$$S = a + \frac{1}{a} = \left(\frac{a}{9} + \frac{1}{a}\right) + \frac{8a}{9} \ge 2\sqrt{\frac{a}{9} \cdot \frac{1}{a}} + \frac{8 \cdot 3}{9} = \frac{10}{3}.$$

Với $a = 3$ thì $\operatorname{Min} S = \dfrac{10}{3}$.

#### Bài 2
*Cho $a \ge 2$. Tìm $\operatorname{Min}$ của $S = a + \dfrac{1}{a^2}$.*

**Bình luận và lời giải:**
- *Xác định điểm rơi:* $a = 2$ cho cặp số $\dfrac{a}{\alpha} = \dfrac{2}{\alpha}$ và $\dfrac{1}{a^2} = \dfrac{1}{4}$ thì phải xảy ra $\dfrac{1}{4} = \dfrac{2}{\alpha} \Rightarrow \alpha = 8$.
- *Sai lầm thường gặp:*
$$S = a + \frac{1}{a^2} = \left(\frac{a}{8} + \frac{1}{a^2}\right) + \frac{7a}{8} \ge 2\sqrt{\frac{a}{8} \cdot \frac{1}{a^2}} + \frac{7a}{8} = \frac{2}{\sqrt{8a}} + \frac{7a}{8} \ge \frac{2}{\sqrt{8 \cdot 2}} + \frac{7 \cdot 2}{8} = \frac{2}{4} + \frac{7}{4} = \frac{9}{4}.$$
Với $a = 2$ thì $\operatorname{Min} S = \dfrac{9}{4}$.
- *Nguyên nhân sai lầm:* Mặc dù đã biến đổi $S$ theo điểm rơi $a = 2$ và $\operatorname{Min} S = \dfrac{9}{4}$ là đáp số đúng nhưng cách giải trên đã mắc sai lầm trong việc đánh giá mẫu số: "Nếu $a \ge 2$ thì $\dfrac{2}{\sqrt{8a}} \ge \dfrac{2}{\sqrt{8 \cdot 2}} = \dfrac{2}{4}$ là đánh giá sai". Trong lời giải đúng ta cần phải biến đổi $S$ sao cho khi sử dụng BĐT Cô-si sẽ khử hết biến số $a$ ở cả mẫu số và tử số.
- *Lời giải đúng:*
$$S = a + \frac{1}{a^2} = \left(\frac{a}{8} + \frac{a}{8} + \frac{1}{a^2}\right) + \frac{6a}{8} \ge 3\sqrt[3]{\frac{a}{8} \cdot \frac{a}{8} \cdot \frac{1}{a^2}} + \frac{6 \cdot 2}{8} = \frac{9}{4}.$$

Với $a = 2$ thì $\operatorname{Min} S = \dfrac{9}{4}$.

#### Bài 3
*Cho $\begin{cases} a, b > 0 \\ a + b \le 1. \end{cases}$ Tìm $\operatorname{Min}$ của $S = ab + \dfrac{1}{ab}$.*

**Bình luận và lời giải:**
- *Sai lầm thường gặp:* $S = ab + \dfrac{1}{ab} \ge 2\sqrt{ab \cdot \dfrac{1}{ab}} = 2 \Rightarrow \operatorname{Min} S = 2$.
- *Nguyên nhân sai lầm:* $\operatorname{Min} S = 2 \Leftrightarrow ab = \dfrac{1}{ab} = 1 \Rightarrow 1 = \sqrt{ab} \le \dfrac{a + b}{2} \le \dfrac{1}{2} \Rightarrow 1 \le \dfrac{1}{2}$: Vô lí.
- *Phân tích và tìm tòi lời giải:* Biểu thức của $S$ chứa 2 biến số $a, b$ nhưng nếu đặt $t = ab$ hoặc $t = \dfrac{1}{ab}$ thì $S = t + \dfrac{1}{t}$ là biểu thức chứa một biến số. Khi đổi biến số ta cần phải tìm miền xác định cho biến số mới, cụ thể là:
$$\text{Đặt } t = \frac{1}{ab} \Rightarrow t = \frac{1}{ab} \ge \frac{1}{\left(\dfrac{a + b}{2}\right)^2} \ge \frac{1}{\left(\dfrac{1}{2}\right)^2} = 4.$$

Dẫn đến bài toán phụ: *Cho $t \ge 4$. Tìm $\operatorname{Min}$ của $S = t + \dfrac{1}{t}$.*
- *Xác định điểm rơi:* $t = 4$ cho cặp số $\dfrac{t}{\alpha} = \dfrac{4}{\alpha}$ và $\dfrac{1}{t} = \dfrac{1}{4}$ thì phải xảy ra $\dfrac{1}{4} = \dfrac{4}{\alpha} \Rightarrow \alpha = 16$.
- *Giải bài toán phụ:*
$$S = t + \frac{1}{t} = \left(\frac{t}{16} + \frac{1}{t}\right) + \frac{15t}{16} \ge 2\sqrt{\frac{t}{16} \cdot \frac{1}{t}} + \frac{15t}{16} = \frac{2}{4} + \frac{15t}{16} \ge \frac{2}{4} + \frac{15 \cdot 4}{16} = \frac{17}{4}.$$
Với $t = 4$ hay $a = b = \dfrac{1}{2}$ thì $\operatorname{Min} S = \dfrac{17}{4}$.
- *Lời giải bài 3:* Do $t = 4 \Leftrightarrow a = b = \dfrac{1}{2}$ nên:
$$S = ab + \frac{1}{ab} = \left(ab + \frac{1}{16ab}\right) + \frac{15}{16ab} \ge 2\sqrt{ab \cdot \frac{1}{16ab}} + \frac{15}{16\left(\dfrac{a + b}{2}\right)^2} \ge \frac{17}{4}.$$

Với $a = b = \dfrac{1}{2}$ thì $\operatorname{Min} S = \dfrac{17}{4}$.

#### Bài 4
*Cho $a, b, c > 0$ thỏa mãn $a + b + c \le \dfrac{3}{2}$. Tìm $\operatorname{Min}$ của $S = a + b + c + \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$.*

**Bình luận và lời giải:**
- *Sai lầm thường gặp:* $S \ge 6\sqrt[6]{abc \cdot \dfrac{1}{a} \cdot \dfrac{1}{b} \cdot \dfrac{1}{c}} = 6 \Rightarrow \operatorname{Min} S = 6$.
- *Nguyên nhân sai lầm:* $\operatorname{Min} S = 6 \Leftrightarrow a = b = c = \dfrac{1}{a} = \dfrac{1}{b} = \dfrac{1}{c} = 1 \Rightarrow a + b + c = 3 > \dfrac{3}{2}$, trái với giả thiết.
- *Phân tích và tìm tòi lời giải:* Do $S$ là một biểu thức đối xứng với $a, b, c$ nên dự đoán $\operatorname{Min} S$ đạt tại $a = b = c = \dfrac{1}{2}$.
- *Xác định điểm rơi:* $a = b = c = \dfrac{1}{2}$ cho các bộ số $a = b = c = \dfrac{1}{2}$ và $\dfrac{1}{\alpha a} = \dfrac{1}{\alpha b} = \dfrac{1}{\alpha c} = \dfrac{2}{\alpha}$ thì phải xảy ra $\dfrac{1}{2} = \dfrac{2}{\alpha} \Rightarrow \alpha = 4$.
- *Lời giải đúng:*
$$S = \left(a + b + c + \frac{1}{4a} + \frac{1}{4b} + \frac{1}{4c}\right) + \frac{3}{4}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)$$
$$\ge 6\sqrt[6]{abc \cdot \frac{1}{4a} \cdot \frac{1}{4b} \cdot \frac{1}{4c}} + \frac{3}{4}\left(3\sqrt[3]{\frac{1}{a} \cdot \frac{1}{b} \cdot \frac{1}{c}}\right)$$
$$= 3 + \frac{9}{4} \cdot \frac{1}{\sqrt[3]{abc}} \ge 3 + \frac{9}{4} \cdot \frac{1}{\dfrac{a + b + c}{3}} = 3 + \frac{27}{4} \cdot \frac{1}{a + b + c} \ge 3 + \frac{27}{4} \cdot \frac{1}{\dfrac{3}{2}} = \frac{15}{2}.$$

Với $a = b = c = \dfrac{1}{2}$ thì $\operatorname{Min} S = \dfrac{15}{2}$.

#### Bài 5
*Cho $a, b, c > 0$ thỏa mãn $a + b + c \le \dfrac{3}{2}$. Tìm $\operatorname{Min}$ của $S = \sqrt{a^2 + \dfrac{1}{b^2}} + \sqrt{b^2 + \dfrac{1}{c^2}} + \sqrt{c^2 + \dfrac{1}{a^2}}$.*

**Bình luận và lời giải:**
- *Sai lầm thường gặp:*
$$S \ge 3\sqrt[3]{\sqrt{a^2 + \frac{1}{b^2}} \cdot \sqrt{b^2 + \frac{1}{c^2}} \cdot \sqrt{c^2 + \frac{1}{a^2}}} \ge 3\sqrt[6]{\left(2\sqrt{a^2 \cdot \frac{1}{b^2}}\right)\left(2\sqrt{b^2 \cdot \frac{1}{c^2}}\right)\left(2\sqrt{c^2 \cdot \frac{1}{a^2}}\right)} = 3\sqrt[6]{8} = 3\sqrt{2} \Rightarrow \operatorname{Min} S = 3\sqrt{2}.$$
- *Nguyên nhân sai lầm:* $\operatorname{Min} S = 3\sqrt{2} \Leftrightarrow a = b = c = \dfrac{1}{a} = \dfrac{1}{b} = \dfrac{1}{c} = 1 \Rightarrow a + b + c = 3 > \dfrac{3}{2}$, trái với giả thiết.
- *Phân tích và tìm tòi lời giải:* Do $S$ là một biểu thức đối xứng với $a, b, c$ nên dự đoán $\operatorname{Min} S$ đạt tại $a = b = c = \dfrac{1}{2}$. Xác định điểm rơi: $a = b = c = \dfrac{1}{2}$ cho các bộ số $a^2 = b^2 = c^2 = \dfrac{1}{4}$ và $\dfrac{1}{\alpha a^2} = \dfrac{1}{\alpha b^2} = \dfrac{1}{\alpha c^2} = \dfrac{4}{\alpha}$ thì phải xảy ra $\dfrac{1}{4} = \dfrac{4}{\alpha} \Rightarrow \alpha = 16$.
- *Lời giải:*
$$S = \sqrt{a^2 + \underbrace{\frac{1}{16b^2} + \dots + \frac{1}{16b^2}}_{16\text{ số}}} + \sqrt{b^2 + \underbrace{\frac{1}{16c^2} + \dots + \frac{1}{16c^2}}_{16\text{ số}}} + \sqrt{c^2 + \underbrace{\frac{1}{16a^2} + \dots + \frac{1}{16a^2}}_{16\text{ số}}}$$
$$\ge \sqrt{17\sqrt[17]{\frac{a^2}{16^{16} b^{32}}}} + \sqrt{17\sqrt[17]{\frac{b^2}{16^{16} c^{32}}}} + \sqrt{17\sqrt[17]{\frac{c^2}{16^{16} a^{32}}}} = \sqrt{17}\left[\sqrt[17]{\frac{a}{16^8 b^{16}}} + \sqrt[17]{\frac{b}{16^8 c^{16}}} + \sqrt[17]{\frac{c}{16^8 a^{16}}}\right]$$
$$\ge \sqrt{17}\left[3\sqrt[3]{\sqrt[17]{\frac{a}{16^8 b^{16}}} \cdot \sqrt[17]{\frac{b}{16^8 c^{16}}} \cdot \sqrt[17]{\frac{c}{16^8 a^{16}}}}\right] = 3\sqrt{17} \cdot \sqrt[17]{\frac{1}{16^8 a^5 b^5 c^5}} = \frac{3\sqrt{17}}{2\sqrt[17]{(2a \cdot 2b \cdot 2c)^5}}$$
$$\ge \frac{3\sqrt{17}}{2\sqrt[17]{\left(\dfrac{2a + 2b + 2c}{3}\right)^{15}}} \ge \frac{3\sqrt{17}}{2}.$$

Với $a = b = c = \dfrac{1}{2}$ thì $\operatorname{Min} S = \dfrac{3\sqrt{17}}{2}$.

#### Bài 6
*Cho $a, b, c > 0$ và $a + 2b + 3c \ge 20$. Tìm $\operatorname{Min}$ của $S = a + b + c + \dfrac{3}{a} + \dfrac{9}{2b} + \dfrac{4}{c}$.*

**Lời giải.** Dự đoán $\operatorname{Min} S$ tại điểm rơi $a = 2$, $b = 3$, $c = 4$. Sử dụng BĐT Cô-si ta có:
$$\begin{cases} a + \dfrac{4}{a} \ge 2\sqrt{a \cdot \dfrac{4}{a}} = 4 \\ b + \dfrac{9}{b} \ge 2\sqrt{b \cdot \dfrac{9}{b}} = 6 \\ c + \dfrac{16}{c} \ge 2\sqrt{c \cdot \dfrac{16}{c}} = 8 \end{cases} \Rightarrow \begin{cases} \dfrac{3}{4}\left(a + \dfrac{4}{a}\right) \ge \dfrac{3}{4} \cdot 4 = 3 \\ \dfrac{1}{2}\left(b + \dfrac{9}{b}\right) \ge \dfrac{1}{2} \cdot 6 = 3 \\ \dfrac{1}{4}\left(c + \dfrac{16}{c}\right) \ge \dfrac{1}{4} \cdot 8 = 2 \end{cases}$$
$$\Rightarrow \frac{3}{4}a + \frac{1}{2}b + \frac{1}{4}c + \frac{3}{a} + \frac{9}{2b} + \frac{4}{c} \ge 8. \tag{1}$$

Mà $a + 2b + 3c \ge 20 \Rightarrow \dfrac{1}{4}a + \dfrac{b}{2} + \dfrac{3}{4}c \ge 5$ $(2)$.

Cộng các BĐT $(1), (2)$ theo từng vế được:
$$S = a + b + c + \frac{3}{a} + \frac{9}{2b} + \frac{4}{c} \ge 13.$$

Với $a = 2, b = 3, c = 4$ thì $\operatorname{Min} S = 13$.

### 4. Bài tập dành cho bạn đọc tự giải

- **Bài 1.** Cho $a, b, c, d > 0$. Tìm $\operatorname{Min}$ của $S = \left(1 + \dfrac{2a}{3b}\right)\left(1 + \dfrac{2b}{3c}\right)\left(1 + \dfrac{2c}{3d}\right)\left(1 + \dfrac{2d}{3a}\right)$.
- **Bài 2.** Cho $a, b, c > 0$ và $a + b + c \le 1$. Tìm $\operatorname{Min}$ của $S = \dfrac{a^2}{b} + \dfrac{b^2}{c} + \dfrac{c^2}{a} + \dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca}$.
- **Bài 3.** Cho $\begin{cases} a, b, c > 0 \\ ab \ge 12;\; bc \ge 8. \end{cases}$ Chứng minh rằng $S = (a + b + c) + 2\left(\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca}\right) + \dfrac{8}{abc} \ge \dfrac{121}{2}$.
- **Bài 4.** Cho $\begin{cases} a, b, c, d > 0 \\ a + b + c + d \le 2. \end{cases}$ Tìm $\operatorname{Min}$ của $S = \left(a + \dfrac{1}{b}\right)\left(b + \dfrac{1}{c}\right)\left(c + \dfrac{1}{d}\right)\left(d + \dfrac{1}{a}\right)$.
- **Bài 5.** Cho $a, b, c > 0$ và $a = \operatorname{Max}\{a, b, c\}$. Tìm $\operatorname{Min}$ của $S = \dfrac{a}{b} + 2\sqrt{1 + \dfrac{b}{c}} + 3\sqrt[3]{1 + \dfrac{c}{a}}$.
- **Bài 6.** Cho $\dfrac{1}{\sqrt{2}} \le c \le \operatorname{Min}\{a\sqrt{2}, b\sqrt{3}\}$; $a + c\sqrt{3} \ge \sqrt{6}$; $b\sqrt{3} + c\sqrt{10} \ge 2\sqrt{5}$. Chứng minh rằng $\dfrac{1}{a^2} + \dfrac{2}{b^2} + \dfrac{3}{c^2} \le \dfrac{118}{15}$.
- **Bài 7.** Cho tam giác $ABC$. Tìm $\operatorname{Min}$ của $T = \sin A + \sin B + \sin C + \dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C}$.
- **Bài 8.** Cho tam giác $ABC$ nhọn. Tìm $\operatorname{Min}$ của $T = \sqrt{\sin^2 A + \dfrac{1}{\cos^2 B}} + \sqrt{\sin^2 B + \dfrac{1}{\cos^2 C}} + \sqrt{\sin^2 C + \dfrac{1}{\cos^2 A}}$.
