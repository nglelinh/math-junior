---
layout: thtt_article
title: "Lời giải và bình luận các bài toán thi chọn học sinh giỏi Quốc gia PTTH năm 2008 (Tiếp theo kì trước)"
slug: "03-loi-giai-va-binh-luan-hsg-quoc-gia-2008"
section: "Thi học sinh giỏi Quốc gia"
author: "Nguyễn Khắc Minh (Cục Khảo thí và Kiểm định CLGD – Bộ GD&ĐT)"
issue: 379
month: "01"
year: 2009
magazine_pages: "4–7"
pages: "4–7"
lang: vi
permalink: /thtt/379/03-loi-giai-va-binh-luan-hsg-quoc-gia-2008/
---

### Bài 7

*Cho tam giác $ABC$, trung tuyến $AD$. Cho đường thẳng $d$ vuông góc với đường thẳng $AD$. Xét điểm $M$ nằm trên $d$. Gọi $E$ và $F$ lần lượt là trung điểm của $MB$ và $MC$. Đường thẳng đi qua $E$ và vuông góc với $d$ cắt đường thẳng $AB$ tại $P$, đường thẳng đi qua $F$ và vuông góc với $d$ cắt đường thẳng $AC$ tại $Q$. Chứng minh rằng đường thẳng đi qua $M$ và vuông góc với đường thẳng $PQ$ luôn đi qua một điểm cố định, khi điểm $M$ di động trên đường thẳng $d$.*

**Lời giải.** Chọn hệ trục tọa độ $Oxy$ có $O \equiv D$, trục $Oy$ trùng với đường thẳng $DA$ (bạn đọc tự vẽ hình). Khi đó $Ox \parallel d$.

Đặt $\overline{OA} = a$; do $A$ không trùng $D$ nên $a \ne 0$. Vì $A \in Oy$ nên $A = (0; a)$.

Gọi $(b; c)$ là tọa độ của $B$; do $B \notin Oy$ nên $b \ne 0$. Vì $B$ và $C$ đối xứng nhau qua $D$ nên $C = (-b; -c)$. Suy ra $\overrightarrow{AB} = (b; c - a)$ và $\overrightarrow{AC} = (-b; -c - a)$. Phương trình hai đường thẳng $AB$ và $AC$ là:

$$AB: (a - c)x + by - ab = 0; \qquad AC: (a + c)x - by + ab = 0. \qquad (1)$$

Kí hiệu $(x_M; y_M)$ là tọa độ của $M$; vì $M \in d$ nên $|y_M|$ là khoảng cách giữa $d$ và $Ox$. Khi $M$ di động trên $d$ thì $x_M$ thay đổi còn $y_M = h$ không đổi. Tọa độ hai trung điểm $E, F$ là:

$$E = \left(\frac{b + x_M}{2}; \frac{c + h}{2}\right), \qquad F = \left(\frac{x_M - b}{2}; \frac{h - c}{2}\right).$$

Gọi $d_1, d_2$ lần lượt là đường thẳng qua $E, F$ và vuông góc với $d$. Phương trình của chúng là:

$$d_1: x = \frac{b + x_M}{2}, \qquad d_2: x = \frac{x_M - b}{2}. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra tọa độ giao điểm:

$$P = d_1 \cap AB = \left(\frac{b + x_M}{2}; a - \frac{(a - c)(b + x_M)}{2b}\right), \qquad Q = d_2 \cap AC = \left(\frac{x_M - b}{2}; a + \frac{(a + c)(x_M - b)}{2b}\right).$$

Từ đó $\overrightarrow{PQ} = \left(-b; \dfrac{a x_M - bc}{b}\right)$. Đường thẳng $\Delta$ đi qua $M(x_M; h)$ và vuông góc với $PQ$ có phương trình:

$$-b(x - x_M) + \frac{a x_M - bc}{b}(y - h) = 0 \Leftrightarrow b^2\left(x - \frac{bc}{a}\right) - (a x_M - bc)\left(y - h + \frac{b^2}{a}\right) = 0.$$

Suy ra khi $M$ di động trên $d$, đường thẳng $\Delta$ luôn đi qua điểm cố định $\left(\dfrac{bc}{a}; h - \dfrac{b^2}{a}\right)$.

**Lời bàn.** Bài toán này, dù có hay không có chỉ dẫn phương pháp, thực chất chỉ dừng ở mức bài tập cơ bản thuộc chương trình Hình học lớp 10 THPT (chuẩn hoặc nâng cao). Vì vậy, việc có tới $81{,}2\%$ thí sinh dự thi bị điểm $0$ ở bài toán trên là điều đáng để những người quan tâm tới phong trào học sinh giỏi Toán phổ thông suy ngẫm.

---

### Bài 6

*Cho $x, y, z$ là các số thực không âm, đôi một khác nhau. Chứng minh rằng*

$$(xy + yz + zx)\left(\frac{1}{(x - y)^2} + \frac{1}{(y - z)^2} + \frac{1}{(z - x)^2}\right) \ge 4.$$

*Hỏi dấu bằng xảy ra khi nào?*

**Lời giải.** Không mất tính tổng quát, giả sử $z > y > x \ge 0$. Đặt $y = x + a$ và $z = x + a + b$ với $a, b > 0$. Vế trái trở thành:

$$P(x, a, b) = \bigl(3x^2 + 2(2a + b)x + a(a + b)\bigr)\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{(a + b)^2}\right).$$

Do $x \ge 0$ nên:

$$P \ge a(a + b)\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{(a + b)^2}\right) = \frac{a + b}{a} + \frac{a(a + b)}{b^2} + \frac{a}{a + b}$$

$$= 1 + \frac{b}{a} + \frac{a(a + b)}{b^2} + 1 - \frac{b}{a + b} = 2 + \frac{a(a + b)}{b^2} + \frac{b^2}{a(a + b)} \ge 4.$$

Dấu bằng ở bất đẳng thức cuối xảy ra khi và chỉ khi $x = 0$ và $a(a + b) = b^2$. Suy ra dấu bằng của bài toán xảy ra khi và chỉ khi một trong ba số bằng $0$ và tỉ số hai số còn lại bằng $\dfrac{\sqrt{5} - 1}{2}$ (với thứ tự đã giả sử là $x = 0$ và $\dfrac{y}{z} = \dfrac{\sqrt{5} - 1}{2}$).

---

### Bài 5

*Hỏi có tất cả bao nhiêu số tự nhiên chia hết cho $9$ mà mỗi số gồm tối đa $2008$ chữ số và trong đó có ít nhất hai chữ số $9$?*

**Lời giải.** Gọi $X$ là tập hợp tất cả các số tự nhiên thoả mãn yêu cầu đề bài; ta cần tính $|X|$. Kí hiệu:
- $A^* = \{a \in \mathbb{N} \mid a \text{ có không quá } 2008 \text{ chữ số}\}$;
- $A = \{a \in A^* \mid a \equiv 0 \pmod 9\}$;
- $A_k = \{a \in A \mid \text{trong các chữ số của } a \text{ có đúng } k \text{ chữ số } 9\}$, $k = \overline{0, 2008}$.

Với mỗi $a \in A^*$ có $m$ chữ số, bổ sung $2008 - m$ chữ số $0$ vào phía trước để có biểu diễn $(*)$ gồm đúng $2008$ chữ số, kí hiệu $\overline{a_1 a_2 \dots a_{2008}}^*$. Khi đó

$$A_k = \left\{\overline{a_1 a_2 \dots a_{2008}}^* \;\middle|\; \text{có đúng } k \text{ chữ số } 9 \text{ và } \sum_{i=1}^{2008} a_i \equiv 0 \pmod 9\right\}.$$

**Cách 1.** Vì $X = A \setminus (A_0 \cup A_1)$ và $A_0, A_1 \subset A$, $A_0 \cap A_1 = \varnothing$ nên

$$|X| = |A| - \bigl(|A_0| + |A_1|\bigr). \qquad (1)$$

- *Nhận xét 1.1:* $|A_0| = 9^{2007}$.
  *Chứng minh:* $\overline{a_1 a_2 \dots a_{2008}}^* \in A_0 \Leftrightarrow a_i \in \{0, 1, \dots, 8\}$ với mọi $i = \overline{1, 2007}$ và $a_{2008} = 9 - r$, trong đó $r \in \{1, \dots, 9\}$ thoả mãn $r \equiv \sum_{i=1}^{2007} a_i \pmod 9$. Do đó $|A_0| = 9^{2007}$.

- *Nhận xét 1.2:* $|A_1| = 2008 \cdot 9^{2006}$.
  *Chứng minh:* Mỗi phần tử của $A_1$ được lập qua hai bước: (Bước 1) lập dãy $2007$ chữ số từ $\{0, 1, \dots, 8\}$ có tổng chia hết cho $9$ (có $9^{2006}$ cách, tương tự Nhận xét 1.1); (Bước 2) chèn một chữ số $9$ vào một trong $2008$ vị trí (trước đầu, sau cuối hoặc xen giữa). Suy ra $|A_1| = 2008 \cdot 9^{2006}$.

Vì $|A| = 1 + \dfrac{10^{2008} - 1}{9}$ nên từ $(1)$ suy ra

$$|X| = \frac{10^{2008} - 2017 \cdot 9^{2007} + 8}{9}.$$

**Cách 2.** Ta có $X = \bigcup_{k=2}^{2008} A_k$ đôi một rời nhau nên $|X| = \sum_{k=2}^{2008} |A_k|$.

- *Nhận xét 2:* $|A_{2008}| = 1$ và $|A_k| = 9^{2007 - k} \cdot C_{2008}^k$ với mọi $k = \overline{0, 2007}$.
  *Chứng minh:* Chọn $k$ vị trí đặt chữ số $9$ (có $C_{2008}^k$ cách), rồi điền $2008 - k$ vị trí còn lại bằng các chữ số khác $9$ sao cho tổng chia hết cho $9$ (có $9^{2007 - k}$ cách).

Từ đó:

$$|X| = 1 + \sum_{k=2}^{2007} 9^{2007 - k} C_{2008}^k = 1 + \frac{1}{9}\left(\sum_{k=0}^{2008} 9^{2008 - k} C_{2008}^k - \sum_{k=0}^{1} 9^{2008 - k} C_{2008}^k - 1\right)$$

$$= 1 + \frac{1}{9}\bigl(10^{2008} - 9^{2008} - 2008 \cdot 9^{2007} - 1\bigr) = \frac{10^{2008} - 2017 \cdot 9^{2007} + 8}{9}.$$

**Lời bàn.** Tổng quát với $1 \le k \le n$, số các số tự nhiên chia hết cho $9$ gồm tối đa $n$ chữ số và có đúng $k$ chữ số $9$ bằng $1$ nếu $k = n$ và bằng $9^{n - k - 1} C_n^k$ nếu $k < n$.

---

### Bài 3

*Đặt $m = 2007^{2008}$. Hỏi có tất cả bao nhiêu số tự nhiên $n$ mà $n < m$ và $n(2n + 1)(5n + 2)$ chia hết cho $m$?*

**Lời giải.** Dễ thấy $(m, 10) = 1$, do đó

$$n(2n + 1)(5n + 2) \equiv 0 \pmod m \Leftrightarrow 10n(10n + 5)(10n + 4) \equiv 0 \pmod m. \qquad (*)$$

Phân tích $m = 3^{4016} \cdot 223^{2008}$. Đặt $x = 10n$, $q_1 = 3^{4016}$ và $q_2 = 223^{2008}$. Vì $(q_1, q_2) = 1$ nên

$$(*) \Leftrightarrow \begin{cases} x(x + 5)(x + 4) \equiv 0 \pmod{q_1} & (1) \\ x(x + 5)(x + 4) \equiv 0 \pmod{q_2}. & (2) \end{cases}$$

Vì $q_1$ là lũy thừa của số nguyên tố $3$ và $q_2$ là lũy thừa của số nguyên tố $223$, trong khi các hiệu giữa ba thừa số $x, x + 4, x + 5$ đều thuộc $\{1, 4, 5\}$ (nguyên tố cùng nhau với $3$ và $223$), nên $(1)$ xảy ra khi và chỉ khi $x \equiv r_1 \pmod{q_1}$ với $r_1 \in \{0; -4; -5\}$, và $(2)$ xảy ra khi và chỉ khi $x \equiv r_2 \pmod{q_2}$ với $r_2 \in \{0; -4; -5\}$.

Kết hợp với $x = 10n$ và $0 \le n < m$, ta tìm các số nguyên $x$ thỏa mãn hệ:

$$\begin{cases} x \equiv 0 \pmod{10} \\ x \equiv r_1 \pmod{q_1} \\ x \equiv r_2 \pmod{q_2} \\ 0 \le x < 10 q_1 q_2 \end{cases} \qquad (II)$$

với $r_1, r_2 \in \{0; -4; -5\}$.

Vì $10, q_1, q_2$ đôi một nguyên tố cùng nhau nên theo định lí Trung Quốc về các số dư (có thể chứng minh trực tiếp bằng cách đặt $m_1 = 10q_2$, $m_2 = 10q_1$, chọn $s_1 m_1 \equiv 1 \pmod{q_1}$, $s_2 m_2 \equiv 1 \pmod{q_2}$ và đặt $a = r_1 s_1 m_1 + r_2 s_2 m_2$), với mỗi cặp $(r_1; r_2)$ hệ $(II)$ có duy nhất một nghiệm $x \in [0; 10q_1q_2)$. Hai cặp $(r_1; r_2)$ khác nhau cho hai nghiệm $x$ khác nhau, và mỗi $x$ ứng với duy nhất một $n = \dfrac{x}{10}$.

Vì có tất cả $3^2 = 9$ cặp $(r_1; r_2)$ nên có đúng **$9$ số tự nhiên $n$** thỏa mãn yêu cầu đề bài.

**Chú ý.** Theo công văn số 1403/THPT ngày 25/02/2002 của Bộ GD&ĐT, thí sinh được phép vận dụng trực tiếp định lí Trung Quốc về các số dư như kết quả sách giáo khoa mà không cần chứng minh lại tính duy nhất nghiệm của hệ $(II)$.

**Thay cho lời kết.** Tại IMO 2008 ở Madrid (Tây Ban Nha, 10–22/7/2008), trưởng đoàn nhiều nước khi trao đổi về đề thi chọn học sinh giỏi Quốc gia môn Toán năm 2008 của Việt Nam đã bày tỏ sự ngạc nhiên vì đề năm 2008 chủ yếu gồm các *bài tập* (*exercise*) thay vì những *bài toán* (*problem*) đặc sắc như truyền thống trước đây.
