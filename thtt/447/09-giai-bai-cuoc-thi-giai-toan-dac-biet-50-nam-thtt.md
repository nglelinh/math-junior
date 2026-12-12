---
layout: thtt_article
title: "Giải bài Cuộc thi giải toán đặc biệt kỉ niệm 50 năm Tạp chí TH&TT (T7/THCS, T8/THCS, T7/THPT, T8/THPT)"
slug: "09-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt"
section: "Giải bài Cuộc thi giải toán đặc biệt"
author: "Ban Biên tập TH&TT"
issue: 447
month: "09"
year: 2014
magazine_pages: "25–27"
pages: "25–27"
lang: vi
permalink: /thtt/447/09-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt/
---

## Bài T7/THCS

*Cho $n$ số không âm $a_1, a_2, \dots, a_n$ ($n \in \mathbb{N}, n \ge 2$) thỏa mãn*

$$\begin{cases} a_1 \ge a_2 \ge \dots \ge a_n \\ a_1 + a_2 \le 2014 \\ a_3 + a_4 + \dots + a_n \le 2014. \end{cases}$$

*Tìm giá trị lớn nhất của biểu thức: $A = a_1^2 + a_2^2 + \dots + a_n^2$.*

**Lời giải.**
- Với trường hợp $n = 2$ thì $A = a_1^2 + a_2^2 \le (a_1 + a_2)^2 \le 2014^2$. Đẳng thức xảy ra khi $\begin{cases} a_1 a_2 = 0 \\ a_1 + a_2 = 2014 \end{cases} \Leftrightarrow (a_1, a_2) = (2014, 0)$.
- Với trường hợp $n = 3$, sử dụng giả thiết $a_1 \ge a_2 \ge a_3 \ge 0$, ta được $A = a_1^2 + a_2^2 + a_3^2 \le a_1^2 + a_2^2 + a_1 a_2 \le (a_1 + a_2)^2 \le 2014^2$. Đẳng thức xảy ra khi $\begin{cases} a_1 a_2 = 0 \\ a_1 + a_2 = 2014 \\ a_3^2 = a_1 a_2 \end{cases} \Leftrightarrow (a_1, a_2, a_3) = (2014, 0, 0)$.
- Với trường hợp $n = 4$, sử dụng giả thiết $a_1 \ge a_2 \ge a_3 \ge a_4 \ge 0$, ta được $A = a_1^2 + a_2^2 + a_3^2 + a_4^2 \le a_1^2 + a_2^2 + 2a_1 a_2 = (a_1 + a_2)^2 \le 2014^2$. Đẳng thức xảy ra khi $\begin{cases} a_1 a_2 = a_3^2 = a_4^2 \\ a_1 + a_2 = 2014 \end{cases} \Leftrightarrow (a_1, a_2, a_3, a_4) = (2014, 0, 0, 0)$ hoặc $(a_1, a_2, a_3, a_4) = (1007, 1007, 1007, 1007)$.
- Xét trường hợp $n \ge 5$. Sử dụng giả thiết $a_1 \ge a_2 \ge \dots \ge a_n \ge 0$ và $a_1 + a_2 \le 2014$, ta được $a_2(a_2 - a_1) + a_3(a_3 - a_2) + \dots + a_n(a_n - a_2) \le 0$ nên

$$\begin{aligned} A &\le (2014 - a_2)^2 + a_2^2 + a_3^2 + \dots + a_n^2 \\ &= 2014^2 - 4028 a_2 + 2a_2^2 + a_3^2 + \dots + a_n^2 \\ &\le 2014^2 - (a_1 + a_2 + \dots + a_n)a_2 + 2a_2^2 + a_3^2 + \dots + a_n^2 \\ &\le 2014^2 + a_2(a_2 - a_1) + a_3(a_3 - a_2) + \dots + a_n(a_n - a_2) \\ &\le 2014^2. \end{aligned}$$

Đẳng thức xảy ra khi

$$\begin{cases} a_1 = 2014 - a_2 \\ a_2(a_1 + a_2 + \dots + a_n) = 4028 a_2 \\ a_2(a_2 - a_1) = a_3(a_3 - a_2) = \dots = a_n(a_n - a_2) = 0 \end{cases}$$

$\Leftrightarrow (a_1, a_2, \dots, a_n) = (2014, 0, \dots, 0)$ hoặc $(a_1, a_2, a_3, a_4, a_5, \dots, a_n) = (1007, 1007, 1007, 1007, 0, \dots, 0)$.

Vậy $\max A = 2014^2$. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Có rất ít bài giải gửi về Tòa soạn. Hầu hết đều ngầm xét trường hợp $n \ge 5$ nên đáp số không phù hợp khi $n = 2, 3, 4$.

## Bài T8/THCS

*Cho tam giác $ABC$ cố định, nội tiếp đường tròn $(O)$. $P$ là một điểm di động trên cung $\widehat{BC}$ không chứa $A$ của $(O)$. Gọi $(K)$ là đường tròn qua $A, P$ đồng thời tiếp xúc với $AC$. $(K)$ cắt $PC$ tại $S$ khác $P$. Gọi $(L)$ là đường tròn qua $A, P$ đồng thời tiếp xúc với $AB$. $(L)$ cắt $PB$ tại $T$ khác $P$. Chứng minh rằng đường thẳng $ST$ luôn đi qua một điểm cố định khi $P$ di động.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/t8-thcs.svg' | relative_url }}" alt="Hình vẽ Bài T8/THCS">
  <figcaption>Hình vẽ Bài T8/THCS</figcaption>
</figure>

Gọi $D$ là điểm đối xứng của $A$ qua $BC$ (hình vẽ). Chú ý rằng $BA$ tiếp xúc với $(L)$, ta có

$$BD^2 = BA^2 = BP \cdot BT.$$

Do đó $\triangle BDT \sim \triangle BPD$. Vậy $\widehat{BDT} = \widehat{BPD}$. $(1)$

Tương tự, $\widehat{CDS} = \widehat{CPD}$. $(2)$

Từ $(1)$ và $(2)$, chú ý rằng $A$ và $D$ đối xứng với nhau qua $BC$ và tứ giác $ABPC$ nội tiếp, suy ra

$$\begin{aligned} \widehat{SDT} &= \widehat{BDT} + \widehat{SDC} - \widehat{BDC} \\ &= \widehat{BPD} + \widehat{CPD} - \widehat{BAC} \\ &= \widehat{BPD} + \widehat{CPD} - (180^\circ - \widehat{BPC}) \\ &= \widehat{BPD} + \widehat{CPD} + \widehat{BPC} - 180^\circ = 360^\circ - 180^\circ = 180^\circ. \end{aligned}$$

Điều đó có nghĩa là $S, D, T$ thẳng hàng. Nói cách khác, $ST$ luôn đi qua một điểm cố định (đó là điểm $D$). $\square$

*Nhận xét (Nguyễn Minh Hà):* Bài toán này không khó nhưng chỉ có ba bạn tham gia giải: Lê Quang Dũng (9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa), Đặng Quang Anh (7A, THCS Nguyễn Chích, Đông Sơn, Thanh Hóa), Cao Hữu Đạt (9C, THCS Đặng Thai Mai, TP Vinh, Nghệ An).

## Bài T7/THPT

*Cho hai số thực $a$ và $b$ thỏa mãn $a + b > 0$. Xét dãy số $(u_n)$ có $u_1 = \alpha > \max\{a, b\}$ và $u_{n+1} = \dfrac{u_n^2 + ab}{a + b}$ với mọi $n \in \mathbb{N}^*$. Đặt $S_n = \displaystyle\sum_{i=1}^n \dfrac{u_i - a}{u_{i+1} - b}$. Tính $\displaystyle\lim_{n \to +\infty} S_n$.*

**Lời giải.** Ta có

$$u_{n+1} - u_n = \frac{u_n^2 + ab}{a + b} - u_n = \frac{u_n^2 + ab - u_n(a + b)}{a + b} = \frac{(u_n - a)(u_n - b)}{a + b}. \tag{1}$$

Kết hợp với $u_1 = \alpha > \max\{a, b\}$, chứng minh bằng quy nạp theo $n$ ta nhận được $u_{n+1} - u_n > 0$ với mọi $n \ge 1$, tức là $u_1 < u_2 < u_3 < \dots$

Ta nhận thấy $\lim\limits_{n \to +\infty} u_n = +\infty$ vì nếu $\lim\limits_{n \to +\infty} u_n = u < +\infty$ thì từ công thức $(1)$ ta suy ra $u - u = \dfrac{(u - a)(u - b)}{a + b} \Rightarrow (u - a)(u - b) = 0$, mâu thuẫn với $\max\{a, b\} < u_1 < u_2 < \dots$

Cũng từ công thức $(1)$ ta suy ra

$$(u_{n+1} - b) - (u_n - b) = \frac{(u_n - a)(u_n - b)}{a + b} \Rightarrow \frac{a + b}{u_n - b} - \frac{a + b}{u_{n+1} - b} = \frac{u_n - a}{u_{n+1} - b} \quad \forall n \in \mathbb{N}^*$$

(công thức tách). Do đó

$$S_n = \sum_{i=1}^n \frac{u_i - a}{u_{i+1} - b} = \sum_{i=1}^n \left(\frac{a + b}{u_i - b} - \frac{a + b}{u_{i+1} - b}\right) = \frac{a + b}{u_1 - b} - \frac{a + b}{u_{n+1} - b} = \frac{a + b}{\alpha - b} - \frac{a + b}{u_{n+1} - b} \to \frac{a + b}{\alpha - b}$$

khi $n \to +\infty$, vì $\lim\limits_{n \to +\infty} u_n = +\infty$. Vậy $\lim\limits_{n \to +\infty} S_n = \dfrac{a + b}{\alpha - b}$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Đây là bài toán dãy số dạng cơ bản, không quá khó. Tuyên dương nhiều bạn ở Hòa Bình, Hà Nội, Hưng Yên, Nam Định, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Quảng Nam, Gia Lai có lời giải tốt.

## Bài T8/THPT

*Cho $100$ điểm $A_1, A_2, \dots, A_{100}$ nằm trong hình vuông $ABCD$ có cạnh bằng $1$. Chứng minh rằng luôn tồn tại một tập con $X$ của $E = \{1, 2, \dots, 100\}$ gồm $50$ phần tử sao cho*

$$\left|\sum_{i \in X} \overrightarrow{AA_i} - \sum_{i \in E \setminus X} \overrightarrow{AA_i}\right| \le \sqrt{2}.$$

**Lời giải.** Đặt hình vuông $ABCD$ vào hệ trục tọa độ vuông góc sao cho tọa độ của $A, B, C, D$ tương ứng là $(0, 0); (1, 0); (1, 1); (0, 1)$. Giả sử $A_i$ có tọa độ $(a_i, b_i)$. Không giảm tổng quát, ta giả sử $a_1 \ge a_2 \ge \dots \ge a_{100}$.

Ta gọi các cặp $(A_{2k-1}, A_{2k})$ là một *bộ đôi*. Ta phân các điểm của *bộ đôi* vào hai nhóm tùy ý. Gọi $X$ là tập chỉ số của nhóm thứ nhất và $Y = E \setminus X$ là tập chỉ số của nhóm thứ hai. Không giảm tổng quát, ta giả sử $\sum\limits_{i \in X} b_i \ge \sum\limits_{i \in Y} b_i$. Đặt $b^* = \max\{b_i\} \le 1$.

a) Nếu $\sum\limits_{i \in X} b_i - \sum\limits_{i \in Y} b_i = c \le b^*$ thì ta có ngay $X$ là tập con cần tìm vì

$$\left|\sum_{i \in X} a_i - \sum_{i \in Y} a_i\right| \le (a_1 - a_2) + (a_3 - a_4) + \dots + (a_{99} - a_{100}) \le a_1 \le 1$$

và

$$\left|\sum_{i \in X} \overrightarrow{AA_i} - \sum_{i \in Y} \overrightarrow{AA_i}\right| = \sqrt{\left(\sum_{i \in X} a_i - \sum_{i \in Y} a_i\right)^2 + \left(\sum_{i \in X} b_i - \sum_{i \in Y} b_i\right)^2} \le \sqrt{2}.$$

b) Nếu trái lại $\sum\limits_{i \in X} b_i - \sum\limits_{i \in Y} b_i = c > b^*$ thì khi đó tồn tại $k \in X, j \in Y$ sao cho $(A_k, A_j)$ là một bộ đôi và $b_k \ge b_j$. Đặt $X' = (X \setminus \{k\}) \cup \{j\}$ và $Y' = (Y \setminus \{j\}) \cup \{k\}$ (tức là chuyển $A_k$ sang nhóm $2$ và $A_j$ sang nhóm $1$) thì ta có:

$$\left|\sum_{i \in X'} b_i - \sum_{i \in Y'} b_i\right| = |c - 2(b_k - b_j)| < c.$$

*(Quá trình hoán đổi này làm giảm dần độ chênh lệch tuyệt đối theo tung độ cho đến khi $\le b^* \le 1$.)* Lại có $\left|\sum\limits_{i \in X'} a_i - \sum\limits_{i \in Y'} a_i\right| \le (a_1 - a_2) + \dots + (a_{99} - a_{100}) \le a_1 \le 1$. Thành thử khi đó $X'$ là tập cần tìm. $\square$

*Nhận xét (Đặng Hùng Thắng):* Bài toán này chỉ có ba bạn tham gia giải và giải đúng là: Hồ Xuân Hùng (10T1, THPT Đô Lương I, Nghệ An), Đỗ Nguyễn Vĩnh Huy (10T, PTNK ĐHQG TP. Hồ Chí Minh), Lê Văn Trường Nhật (10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh).
