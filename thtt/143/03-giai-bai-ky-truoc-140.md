---
layout: thtt_article
title: "Giải các bài toán số 140 (Bài 1/140 – Bài 10/140)"
slug: "03-giai-bai-ky-truoc-140"
section: "Giải bài kỳ trước"
author: "Tòa soạn & Bạn đọc"
issue: 143
month: "5–6"
year: 1985
magazine_pages: "6–11"
lang: vi
permalink: /thtt/143/03-giai-bai-ky-truoc-140/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/140

*Với mỗi số tự nhiên $n$ ký hiệu $f(n)$ là tổng các chữ số của nó và đặt $f_1(n) = f(n)$, $f_2(n) = f(f_1(n)), \dots, f_{k+1}(n) = f(f_k(n))$ với $k = 1, 2, 3, \dots$*

*1) Chứng minh rằng với mỗi số tự nhiên $n$ cho trước tồn tại một số tự nhiên $d$ sao cho đẳng thức $f_k(n) = f_d(n)$ thỏa mãn với mọi $k \ge d$.*

*2) Tìm giá trị nhỏ nhất và lớn nhất (nếu có) của $n$ sao cho số $d$ nhỏ nhất thỏa mãn điều kiện trên bằng $3$.*

**Lời giải** *(của Nguyễn Quang Thái, lớp 11CT, ĐHSPHN).*

1) Xét $n = \overline{a_1 a_2 \dots a_k}$ với $a_1 \ne 0$, ta có

$$n = a_1 \cdot 10^{k-1} + a_2 \cdot 10^{k-2} + \dots + a_{k-1} \cdot 10 + a_k \ge a_1 + a_2 + \dots + a_{k-1} + a_k = f(n)$$

và chỉ có dấu bằng khi $k = 1$.

Do đó dãy số $n, f_1(n), f_2(n), \dots$ giảm (thực sự) cho đến khi nó là một số có một chữ số thì dừng. Vậy có $d$ để nếu $k \ge d$ thì $f_k(n) = f_d(n)$.

2) Ký hiệu $S_k = \{x \mid f(x) = k\}$ là tập hợp các số $x$ mà $f(x) = k$. Dễ thấy rằng số có $k$ chữ số $1$ liên tiếp là thuộc $S_k$. Trong mỗi $S_k$ đều có một số nhỏ nhất. Ta sẽ chứng minh rằng nếu $k < l$ thì $\min S_k < \min S_l$. Quả vậy, nếu $n = \overline{a_1 a_2 \dots a_m}$ thuộc $S_l$ (nghĩa là $a_1 + a_2 + \dots + a_m = l$) thì giảm một số các chữ số $a_1, a_2, \dots, a_m$ ta được số $\overline{b_1 b_2 \dots b_m}$ thuộc $S_k$ (nghĩa là $b_1 + b_2 + \dots + b_m = k$).

Những số $n$ có số $d$ nhỏ nhất tương ứng (trong câu 1) bằng $0$ là $1, 2, 3, \dots, 9$. Do đó những số $n$ có số $d$ tương ứng bằng $1$ là những số trong các số thuộc $S_1, S_2, S_3, \dots, S_9$. Do đó số $n$ nhỏ nhất có số $d$ tương ứng bằng $1$ là $\min S_1 = 10$, số $n$ nhỏ nhất có số $d$ tương ứng bằng $2$ là $\min S_{10} = 19$, số $n$ nhỏ nhất có số $d$ tương ứng bằng $3$ là $\min S_{19} = 199, \dots$

Do số $1990\dots 0$ cũng có số $d$ tương ứng bằng $3$ nên không có số $n$ nào lớn nhất để số $d$ nhỏ nhất tương ứng bằng $3$.

Như vậy có thể xét cho các số $d$ bất kỳ.

*N.Q.T*

---

## Bài 2/140

*Cho dãy số $x_0 = 65$, $x_{k+1} = x_k + \dfrac{1}{x_k}$, $k = 0, 1, 2, \dots$ Chứng minh rằng:*

$$1985 < x_{1968.000} < 1985{,}01.$$

**Lời giải** *(Dựa theo Vũ Quý Dương, lớp $H_2$ khoa Đông Âu ĐHNN Hà Nội và Lê Thanh Nam, lớp 10 CT ĐHTH Hà Nội).*

Từ điều kiện của đề bài dễ dàng suy ra:

$$0 < x_0 < x_1 < \dots < x_k < \dots \tag{1}$$

Do đó ta có $\forall\, k \ge 0$, $x_{k+1} - x_k = 1/x_k > 0 \Rightarrow (x_{k+1} + x_k)(x_{k+1} - x_k) > 2x_k \cdot \frac{1}{x_k} = 2$

hay $x_{k+1}^2 - x_k^2 > 2 \Rightarrow \sum_{k=0}^{n-1} (x_{k+1}^2 - x_k^2) > 2n$

hay $x_n^2 - x_0^2 > 2n \Rightarrow x_n^2 > x_0^2 + 2n \Rightarrow x_n > \sqrt{x_0^2 + 2n}$.

Do vậy, với $n = 1968.000$ và $x_0 = 65$, ta có:

$$x_{1968.000} > \sqrt{65^2 + 2 \cdot 1968000} = \sqrt{3940225} = 1985. \tag{2}$$

Từ (1) ta cũng có $\forall\, k \ge 0$:

$$x_{k+1} - x_k = \frac{1}{x_k} \le \frac{1}{x_0} \Rightarrow x_{k+1} + x_k - \frac{1}{x_0} \le 2x_k.$$

Để ý rằng $2 = 2x_k \cdot \frac{1}{x_k}$, ta được:

$$2 \ge \left(x_{k+1} + x_k - \frac{1}{x_0}\right)(x_{k+1} - x_k)$$

hay $2 \ge (x_{k+1}^2 - x_k^2) - \frac{1}{x_0}(x_{k+1} - x_k)$

$$\Rightarrow 2n \ge \sum_{k=0}^{n-1}(x_{k+1}^2 - x_k^2) - \frac{1}{x_0}\sum_{k=0}^{n-1}(x_{k+1} - x_k) = (x_n^2 - x_0^2) - \frac{1}{x_0}(x_n - x_0)$$

$$\Rightarrow x_n^2 - \frac{1}{x_0} x_n - (x_0^2 + 2n - 1) \le 0.$$

Từ đó suy ra:

$$x_n \le \frac{1}{2x_0} + \frac{1}{2}\sqrt{\frac{1}{x_0^2} + 4(x_0^2 + 2n - 1)} < \frac{1}{2x_0} + \sqrt{x_0^2 + 2n}.$$

Do vậy với $n = 1968.000$ và $x_0 = 65$ ta có:

$$x_{1968.000} < \frac{1}{130} + \sqrt{65^2 + 2 \cdot 1968.000} = \frac{1}{130} + 1985 < 1985{,}01. \tag{3}$$

Kết hợp (2) và (3) ta được: $1985 < x_{1968.000} < 1985{,}01$. (đpcm)

*Nhận xét:* Đại đa số các bạn không hề nhắc tới hoặc chứng minh bất đẳng thức (1) trong lời giải của mình — một điều làm mất tính chặt chẽ của lời giải. Một số bạn sử dụng bất đẳng thức Côsi – Bunhiacốpxki cũng cho lời giải tốt.

*N.K.M.*

---

## Bài 3/140

*Tìm số dương lớn nhất trong ba số dương $x, y, z$ thỏa mãn hệ phương trình sau:*

$$\begin{cases} x = 1 - |1 - 2y| \\ y = 1 - |1 - 2z| \\ z = 1 - |1 - 2x| \end{cases} \tag{1}$$

**Lời giải.** Do vai trò của $x, y, z$ bình đẳng nên không mất tính tổng quát ta giả sử $x \ge y \ge z > 0$ và để tìm số dương lớn nhất theo đề bài, ta chỉ cần xét các trường hợp sau:

- Nếu $\frac{1}{2} \ge x \ge y \ge z > 0$ thì hệ (1) $\Leftrightarrow x = 2y;\; y = 2z;\; z = 2x \Leftrightarrow x = y = z = 0$ (vô nghiệm).
- Nếu $x \ge \frac{1}{2} \ge y \ge z > 0$ thì hệ (1) $\Leftrightarrow x = 2y;\; y = 2z;\; z = 2 - 2x \Leftrightarrow x = 8/9;\; y = 4/9;\; z = 2/9$.
- Nếu $x \ge y \ge \frac{1}{2} \ge z > 0$ thì hệ (1) tương đương với $x = 2 - 2y;\; y = 2z;\; z = 2 - 2x \Leftrightarrow x = 6/7;\; y = 4/7;\; z = 2/7$.
- Nếu $x \ge y \ge z \ge \frac{1}{2}$ thì hệ (1) $\Leftrightarrow x = 2 - 2y;\; y = 2 - 2z;\; z = 2 - 2x \Leftrightarrow x = y = z = 2/3$.

Vậy số dương lớn nhất thỏa mãn hệ đã cho là $8/9$.

*Nhận xét:* Nhiều bạn giải bài này thiếu chính xác hoặc dài. Bạn Nguyễn Ngọc Văn Khoa (11 CT, Phan Chu Trinh, Đà Nẵng) có lời giải gần giống trên. Các bạn Nguyễn Xuân Hà, Nguyễn Phương Tuấn, Hà Anh Vũ (11 CT, ĐHSP, Hà Nội 1) và Phạm Triều Dương (10 I, Chu Văn An, Hà Nội) giải bằng phương pháp hình học cũng cho lời giải tốt.

*T. V. T.*

---

## Bài 4/140

*Cho số nguyên dương bất kỳ $k$. Chứng minh rằng luôn tồn tại số $r > 1$ không nguyên sao cho với mọi $n$ tự nhiên ta có $[r^n] \;\vdots\; k$ ($[r^n]$ là số nguyên lớn nhất không vượt quá $r^n$).*

**Lời giải.**

*Cách 1* *(của nhiều bạn).* Xét phương trình $X^2 - (2k + 1)X + k = 0$ có 2 nghiệm là

$$X_1 = k + \frac{1}{2} + \sqrt{k^2 + \frac{1}{4}}; \qquad X_2 = k + \frac{1}{2} - \sqrt{k^2 + \frac{1}{4}}.$$

Ta nhận thấy $0 < X_2 < 1$. Đặt $u_n = X_1^n + X_2^n$, ta dễ dàng kiểm tra được rằng:

$$u_{n+2} = (2k + 1)u_{n+1} - k u_n.$$

Nhưng $u_0 = 2$ và $u_1 = 2k + 1$ nên theo quy nạp toán học ta suy ra với mọi $n$ tự nhiên, $u_n$ nguyên dương và $\equiv 1 \pmod{k}$. Nhưng vì $0 < X_2^n < 1$ nên $[X_1^n] = u_n - 1 \;\vdots\; k$ với mọi $n$.

Vậy số $r = X_1 = k + 1/2 + \sqrt{k^2 + 1/4}$ thỏa mãn điều kiện đầu bài.

*Cách 2* *(của bạn Nguyễn Tiến Dũng, lớp 11 CT, ĐHTH Hà Nội và bạn Trương Quỳnh Hòa, lớp 11 I Chu Văn An Hà Nội).*

Đặt $x_1 = 2k$, $y_1 = 2k + 1$. Vì $y_1^2 - x_1^2 = 4k + 1 > k + 1 \Rightarrow \exists t_1 \in \mathbb{N} : t_1 \;\vdots\; k$ và $x_1^2 < t_1 < y_1^2 - 1$.

Đặt $x_2 = \sqrt{t_1}$, $y_2 = \sqrt{t_1 + 1} \Rightarrow x_1 < x_2 < y_2 < y_1$; $x_2^2 \;\vdots\; k$.

$\dots$

Giả sử ta đã có $2n - 2$ số $2k = x_1 < x_2 < \dots < x_{n-1} < y_{n-1} < y_{n-2} < \dots < y_1 = 2k + 1$ thỏa mãn:

1) $x_i^i$ là nguyên và chia hết cho $k$ ($i = \overline{1, n-1}$);
2) $y_i^i = x_i^i + 1$ ($i = \overline{1, n-1}$).

Khi đó, vì $y_{n-1}^n - x_{n-1}^n > y_{n-1}^n - x_{n-1}^{n-1} y_{n-1} = y_{n-1} > 2k > k + 1 \Rightarrow \exists t_{n-1} \in \mathbb{N} : t_{n-1} \;\vdots\; k$ và $x_{n-1}^n < t_{n-1} < y_{n-1}^n - 1$. Đặt $x_n = \sqrt[n]{t_{n-1}}$, $y_n = \sqrt[n]{t_{n-1} + 1}$, ta lại có

$$x_n^n \;\vdots\; k \quad \text{và} \quad x_1 < x_2 < \dots < x_n < y_n < \dots < y_1.$$

Tiếp tục như vậy, ta được hai dãy $x_1, x_2, \dots, x_n, \dots$ và $y_1, y_2, \dots, y_n, \dots$ thỏa mãn:

1) $x_i^i$ là nguyên và chia hết cho $k$;
2) $y_i^i = x_i^i + 1$;
3) $2k = x_1 < x_2 < \dots < x_n < \dots$
4) $2k + 1 = y_1 > y_2 > \dots > y_n > \dots$
5) $\forall i, j \in \mathbb{N} : x_i < y_j$.

Vì $x_i < y_1 = 2k + 1\;\forall i$ nên từ (3) $\Rightarrow \exists r = \lim_{i\to\infty} x_i$.

Từ (3) và (5) suy ra $\forall n \in \mathbb{N} : x_n < r < y_n$

$$\Rightarrow x_n^n < r^n < y_n^n = x_n^n + 1 \quad (\text{theo } (2))$$

$$\Rightarrow [r^n] = x_n^n \;\vdots\; k \quad (\text{theo } (1)).$$

Vậy $r$ là số thỏa mãn điều kiện đầu bài.

*Đ. B. K.*

---

## Bài 5/140

*$A, B, C$ là ba góc của một tam giác. Tìm giá trị lớn nhất của biểu thức*

$$\frac{\operatorname{tg}^2 A \operatorname{tg}^2 B \operatorname{tg}^2 C}{\operatorname{tg}^2 A + \operatorname{tg}^2 B + \operatorname{tg}^2 C}$$

*khi $\triangle ABC$ biến thiên.*

**Lời giải** *(của các bạn: Nguyễn Quảng Cường, Nguyễn Hữu Tuấn, Nguyễn Tuấn Trung, Phùng Hồ Hải, Nguyễn Xuân Hà, Nguyễn Bá Tùng…)*

Trước hết ta chứng minh

$$\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C = \operatorname{tg} A \operatorname{tg} B \operatorname{tg} C. \tag{1}$$

Thật vậy,

$$\begin{aligned}
\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C &= \operatorname{tg}(A + B)(1 - \operatorname{tg} A \operatorname{tg} B) + \operatorname{tg} C \\
&= -\operatorname{tg} C(1 - \operatorname{tg} A \operatorname{tg} B) + \operatorname{tg} C = \operatorname{tg} A \operatorname{tg} B \operatorname{tg} C.
\end{aligned}$$

Mặt khác:

$$(\operatorname{tg} A - \operatorname{tg} B)^2 + (\operatorname{tg} B - \operatorname{tg} C)^2 + (\operatorname{tg} C - \operatorname{tg} A)^2 \ge 0$$

Hay

$$\operatorname{tg} A \operatorname{tg} B + \operatorname{tg} B \operatorname{tg} C + \operatorname{tg} C \operatorname{tg} A \le \operatorname{tg}^2 A + \operatorname{tg}^2 B + \operatorname{tg}^2 C. \tag{2}$$

Từ (1) và (2) ta suy ra

$$\begin{aligned}
\operatorname{tg}^2 A + \operatorname{tg}^2 B + \operatorname{tg}^2 C &= (\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C)^2 - 2(\operatorname{tg} A \operatorname{tg} B + \operatorname{tg} B \operatorname{tg} C + \operatorname{tg} C \operatorname{tg} A) \\
&\ge \operatorname{tg}^2 A \operatorname{tg}^2 B \operatorname{tg}^2 C - 2(\operatorname{tg}^2 A + \operatorname{tg}^2 B + \operatorname{tg}^2 C)
\end{aligned}$$

hay $3(\operatorname{tg}^2 A + \operatorname{tg}^2 B + \operatorname{tg}^2 C) \ge \operatorname{tg}^2 A \operatorname{tg}^2 B \operatorname{tg}^2 C$

hay

$$\frac{\operatorname{tg}^2 A \operatorname{tg}^2 B \operatorname{tg}^2 C}{\operatorname{tg}^2 A + \operatorname{tg}^2 B + \operatorname{tg}^2 C} \le 3.$$

Suy ra giá trị lớn nhất bằng $3$ khi $A = B = C$.

*Nhận xét:* Các bạn Lê Thanh Nam $A_0$ 11 ĐHTH Hà Nội, Nguyễn Thành Úc 12A5 Trường PTTH Nguyễn Thượng Hiền, Quận Tân Bình TP. HCM… đã mở rộng bài toán như sau: Tìm giá trị lớn nhất của $\operatorname{tg}^n A \operatorname{tg}^n B \operatorname{tg}^n C / (\operatorname{tg}^n A + \operatorname{tg}^n B + \operatorname{tg}^n C)$ khi $\triangle ABC$ biến thiên ($n \in \mathbb{N}$).

*N. V. M.*

---

## Bài 6/140

*Xét bảng số gồm $n$ dòng, $n$ cột:*

$$A_n = \begin{vmatrix} a_{11} & a_{12} & \dots & a_{1n} \\ a_{21} & a_{22} & \dots & a_{2n} \\ \dots & \dots & \dots & \dots \\ a_{n1} & a_{n2} & \dots & a_{nn} \end{vmatrix}$$

*trong đó $a_{ij}$ nhận một trong các giá trị $\{0, \pm 1, \pm 2, \pm 3\}$. Hãy xác định các giá trị của $n$ sao cho tồn tại bảng $A_n$ có tính chất như sau:*

*1) Ở mỗi dòng, mỗi cột đều có một số $1$ (hoặc $-1$), một số $2$ (hoặc $-2$), một số $3$ (hoặc $-3$), các số còn lại bằng $0$.*

*2) Ứng với mỗi bộ $(i, j, k)$ sao cho $a_{ik} a_{jk} \ne 0$, tồn tại duy nhất một cột $m$ sao cho $a_{im} a_{jm} = -a_{ik} a_{jk}$.*

*3) Ứng với mỗi bộ $(i, j, k)$ sao cho $a_{ki} a_{kj} \ne 0$, tồn tại duy nhất một dòng $m$ sao cho $a_{mi} a_{mj} = -a_{ki} a_{kj}$.*

**Lời giải** *(của các bạn Phùng Hồ Hải, Nguyễn Tuấn Trung, Nguyễn Khánh An, Cao Vi Ba, Nguyễn Xuân Hà…).*

Trước hết, nhận xét rằng với $n = 1, 2, 3$ thì không thể sắp xếp các số của $A_n$ thỏa mãn 1), 2), và 3).

Khi $n = 4$ thì có thể sắp xếp $A_4$ như sau:

$$A_4 = \begin{vmatrix} 1 & 2 & 0 & -3 \\ -2 & 1 & 3 & 0 \\ 0 & -3 & 1 & -2 \\ 3 & 0 & 2 & 1 \end{vmatrix}.$$

Khi $n = 4k$ thì tồn tại cách sắp xếp:

$$A_{4k} = \begin{vmatrix} A_4 & 0 & \dots & 0 \\ 0 & A_4 & \dots & 0 \\ \dots & \dots & \dots & \dots \\ 0 & 0 & \dots & A_4 \end{vmatrix}, \qquad \text{trong đó } 0 = \begin{vmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{vmatrix}.$$

Giả sử $n = 4k + r$; $0 < r < 4$. Trước hết, nhận xét rằng nếu bảng $A_n$ thỏa mãn các điều kiện 1), 2), và 3) thì khi đổi vị trí hai dòng, hai cột tùy ý thì các tính chất trên vẫn đúng. Vì vậy, ta có thể đổi vị trí để các số $1$ (hoặc $-1$), $2$ (hoặc $-2$), $3$ (hoặc $-3$) vào các vị trí $a_{11}, a_{12}, a_{13}$; cũng vậy, đối với các dòng $(\pm 1, \dots)$, $(\pm 2, \dots)$, $(\pm 3, \dots)$ được xếp theo thứ tự dòng 1, dòng 2, dòng 3 của bảng $A_n$. Tiếp theo, sắp xếp cột có phần tử thứ 2 (từ trên xuống) khác $0$ ở cột thứ 4 và dòng có phần tử thứ 2 (từ trái qua phải) khác $0$ ở dòng thứ 4. Vậy tất cả các phần tử còn lại ở 4 dòng và 4 cột trên đều bằng $0$. Nếu bảng $4 \times 4$ thu được theo cách trên không thỏa mãn 1), 2), 3) thì không tồn tại bảng $A_n$. Giả sử bảng đó thỏa mãn 1), 2) và 3). Sau khi gạch bỏ 4 dòng đầu và 4 cột đầu, ta được một bảng mới cũng có các tính chất 1), 2), 3) như bảng $A_n$. Đối với bảng mới này, ta tiếp tục thực hiện quá trình như trên, sau $k$ bước ta được bảng $r \times r$ có các tính chất 1), 2), 3). Điều đó không thể xảy ra (do nhận xét ở đầu bài giải).

Vậy khi $n$ không chia hết cho $4$ thì không tồn tại bảng $A_n$ có các tính chất 1), 2), và 3).

Suy ra, điều kiện cần và đủ để tồn tại bảng $A_n$ có các tính chất 1), 2) và 3) là $n$ chia hết cho $4$.

*N. V. M.*

---

## Bài 7/140

*Cho dãy số $y_0, y_1, \dots, y_n, \dots$ xác định theo công thức:*

$$y_p = (1 - x) y_{p-1} + \frac{Ax}{y_{p-1}^{(1-x)/x}}$$

*với $A > 0$, $0 < x < 1$ và $y_0 > 0$. Hãy chứng minh dãy số trên có giới hạn và tìm giới hạn đó.*

**Lời giải.** Xét hàm số $f(y) = (1 - x)y + Ax / y^{(1-x)/x}$ với $y > 0$; $A > 0$; $0 < x < 1$.

Đạo hàm theo $y$ ta có $f'(y) = (1 - x)\!\left(1 - A y^{-1/x}\right)$ và $f'(y) = 0 \Leftrightarrow y = A^x$. Dùng bảng biến thiên ta có $f(y) \ge A^x$ với $\forall y > 0$. Theo công thức của $y_p$, từ $y_0 > 0$ ta có $y_p > 0$ với $\forall p$. Mặt khác, $y_p = f(y_{p-1})$ với mọi $p \ge 1$ nên ta có $y_p \ge A^x$ với mọi $p \ge 1$.

Lại có

$$y_p - y_{p-1} = x \cdot y_{p-1}^{\frac{x-1}{x}}\!\left(A - y_{p-1}^{\frac{1}{x}}\right) \le 0$$

với mọi $p \ge 2$.

Vậy dãy số $\{y_p\}$ giảm kể từ $y_1$ và bị chặn dưới bởi $A^x$ nên tồn tại giới hạn. Gọi $a = \lim_{p\to\infty} y_p$.

Qua giới hạn hai vế $y_p = (1 - x)y_{p-1} + A \cdot x \cdot y_{p-1}^{\frac{x-1}{x}}$ ta có $a = (1 - x)a + A \cdot x \cdot a^{\frac{x-1}{x}}$, từ đó ta có $a = A^x$.

*Nhận xét:* Đa số các bạn dùng bất đẳng thức Côsi tổng quát để chứng minh $y_p \ge A^x$ và cho lời giải khá ngắn gọn. Các bạn Nguyễn Tiến Dũng (A), Phùng Hồ Hải (CT, ĐHTH, Hà Nội), Nguyễn Quang Thái, Ngô Hoàng Huy (11 CT, ĐHSP Hà Nội 1), Hoàng Như Hợi (11 I, Chu Văn An, Hà Nội), Nguyễn Khánh An (11 CT, Quốc Học Huế), và Trang Lâm Bằng, Nguyễn Gia Bảo (11 CT, PTTH Lê Hồng Phong, T.P. Hồ Chí Minh) có lời giải tốt.

*T. V. T.*

---

## Bài 8/140

*Cho một mặt phẳng $P$ cố định, một hình chóp đều $SA_1 A_2 \dots A_{84}$ biến thiên, biết đỉnh $S$ luôn luôn nằm ở một phía của mặt phẳng $P$, đáy nằm trên $P$, $A_1$ cố định và luôn luôn thỏa mãn hệ thức:*

$$a \operatorname{tg}(\alpha / 2) = 1 \quad \text{(đơn vị độ dài)},$$

*ở đây $a$ là ký hiệu độ dài cạnh đáy, $\alpha$ là góc nhị diện kề cạnh đáy.*

*Chứng minh rằng mỗi mặt phẳng chứa mặt bên của hình chóp mà không qua $A_1$ đều tiếp xúc với một mặt cầu cố định.*

**Lời giải** *(Dựa theo Đặng Vũ Sơn, 11 CT, ĐHTH Hà Nội).*

Gọi $O$ là tâm đường tròn ngoại tiếp $84$-giác đều. Xét mặt bên $SA_i A_{i+1}$ bất kỳ ($i = \overline{2, 83}$). Từ $A_1$ hạ $A_1 K \perp A_i A_{i+1}$. Ta có:

$$\widehat{A_1 A_{i+1} A_i} = \frac{(i - 1)\pi}{84}; \qquad \widehat{A_1 A_i A_{i+1}} = \frac{(84 - i)\pi}{84};$$

$$\widehat{A_1 O A_{i+1}} = \left(2 - \frac{2i}{84}\right)\pi \quad \text{và} \quad OA_1 = \frac{a}{2\sin(\pi / 84)}.$$

Từ đó suy ra:

$$\begin{aligned}
A_1 K &= A_1 A_{i+1} \sin \widehat{A_1 A_{i+1} A_i} = 2OA_1 \sin\widehat{A_1 A_i A_{i+1}} \sin\widehat{A_1 A_{i+1} A_i} \\
&= a \sin\frac{(84 - i)\pi}{84} \sin\frac{(i - 1)\pi}{84} \Big/ \sin\!\left(\frac{\pi}{84}\right) \\
&= a \sin\frac{i\pi}{84} \sin\frac{(i - 1)\pi}{84} \Big/ \sin\!\left(\frac{\pi}{84}\right). \tag{1}
\end{aligned}$$

Từ $A_1$ dựng $A_1 x \perp (P)$. Gọi $O_i$ là giao điểm của $A_1 x$ và mặt phẳng phân giác góc nhị diện cạnh $A_i A_{i+1}$. Khi đó, do $O_i A_1 \perp A_i A_{i+1}$ và $A_1 K \perp A_i A_{i+1}$ nên suy ra $O_i K \perp A_i A_{i+1}$. Bởi vậy $\widehat{A_1 K O_i} = \alpha / 2$. Suy ra $O_i A_1 = A_1 K \operatorname{tg}(\alpha / 2)$ (2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-03-bai8.svg' | relative_url }}" alt="Bài 8/140: Hình chóp đều SA1...A84 trên mặt phẳng P và mặt cầu tâm Oi tiếp xúc mặt bên SAiAi+1">
  <figcaption>Hình vẽ Bài 8/140</figcaption>
</figure>

Thay (1) vào (2) với lưu ý $a \operatorname{tg}(\alpha / 2) = 1$ ta được:

$$O_i A_1 = \sin\frac{i\pi}{84} \sin\frac{(i - 1)\pi}{84} \Big/ \sin\!\left(\frac{\pi}{84}\right) = R_i = \text{const}. \tag{3}$$

Từ $O_i$ hạ $O_i H_i \perp (SA_i A_{i+1})$ ta có: $O_i A_1 = O_i H_i = R_i = \text{const}$ (4).

Từ (3) suy ra khi mặt $SA_i A_{i+1}$ biến thiên và $A_1$ cố định thì điểm $O_i$ cũng cố định; và do (4) nên ta có mặt phẳng đó luôn tiếp xúc với mặt cầu cố định tâm $O_i$, bán kính

$$R_i = \sin\frac{i\pi}{84} \sin\frac{(i - 1)\pi}{84} \Big/ \sin\!\left(\frac{\pi}{84}\right). \quad (\text{đpcm})$$

*Nhận xét:* Bạn Nguyễn Xuân Hà (12 CT ĐHSP Hà Nội 1) cũng có cách giải tương tự lời giải trên, song rất đáng tiếc do trình bày thiếu cẩn thận nên lời giải không hoàn chỉnh.

---

## Bài 9/140

*Cho hai tam giác $ABC$, $A'B'C'$ đồng dạng với tỷ số $k \ne 1$ và có cùng hướng. Chứng minh rằng*

$$\begin{aligned}
AA' \cdot BC &\le BB' \cdot CA + CC' \cdot AB \\
BB' \cdot CA &\le CC' \cdot AB + AA' \cdot BC \\
CC' \cdot AB &\le AA' \cdot BC + BB' \cdot CA.
\end{aligned}$$

**Lời giải** *(Cao Vi Ba (nữ), lớp 11 CT, ĐHTH Hà Nội và Nguyễn Ngọc Văn Khoa, lớp 11 CT, Phan Châu Trinh Đà Nẵng).*

Do hai tam giác $ABC$ và $A'B'C'$ đồng dạng với tỷ số $k \ne 1$ và có cùng hướng nên tam giác $A'B'C'$ là ảnh của tam giác $ABC$ sau một phép quay vị tự tâm $O$, góc $\alpha$, tỷ số $k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-03-bai9.svg' | relative_url }}" alt="Bài 9/140: Hai tam giác đồng dạng cùng hướng ABC và A'B'C' qua phép quay vị tự tâm O">
  <figcaption>Hình vẽ Bài 9/140</figcaption>
</figure>

Khi đó các tam giác $OAA'$, $OBB'$, $OCC'$ đồng dạng và ta có $AA'/BB' = OA/OB$; $AA'/CC' = OA/OC$. Vậy $BB' \cdot CA + CC' \cdot AB = (AA'/OA)(OB \cdot CA + OC \cdot AB)$. Do bất đẳng thức Ptôlêmê $OB \cdot CA + OC \cdot AB \ge OA \cdot BC$ nên ta có

$$BB' \cdot CA + CC' \cdot AB \ge AA' \cdot BC.$$

Tương tự ta có hai bất đẳng thức kia.

Ta có đẳng thức chỉ khi $OABC$ là tứ giác nội tiếp được.

*N.Q.T*

---

## Bài 10/140

*Mặt phẳng đi qua một cạnh và chia đôi cạnh đối diện của 1 hình tứ diện gọi là một mặt trung diện của hình tứ diện đó. Mặt phẳng đi qua một cạnh và chia đôi góc nhị diện thuộc cạnh đó gọi là một mặt phân giác (trong) của hình tứ diện đó.*

*Hãy tìm tất cả các hình tứ diện đặc trưng bởi tính chất là mỗi mặt phân giác của một nhị diện trùng với mặt trung diện xuất phát từ cạnh của nhị diện đó.*

**Lời giải** *(của nhiều bạn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-03-bai10-h1.svg' | relative_url }}" alt="Bài 10/140 (Hình 1): Tứ diện ABCD với mặt phân giác P=(ABN) và các hình chiếu I, J, H, K, M">
  <figcaption>Hình 1 (Bài 10/140)</figcaption>
</figure>

Xét một tứ diện $ABCD$ có các mặt phân giác trùng với các mặt trung diện. Giả sử $P$ là mặt phân giác qua cạnh $AB$. Khi đó $P$ đi qua trung điểm $N$ của $CD$. Gọi $I, J$ là hình chiếu của $C, D$ trên $P$; $H, K, M$ là hình chiếu của $I, J, N$ trên $AB$. Vì $N$ là trung điểm $CD \Rightarrow N$ là trung điểm $IJ$ và $CI = DJ$. Vì $P$ là mặt phân giác của tứ diện nên $\widehat{JKD} = \widehat{IHC} \Rightarrow CI/HI = DJ/KJ \Rightarrow HI = KJ \Rightarrow IJKH$ là hình chữ nhật $\Leftrightarrow IH \perp IJ$.

Vì $IH \perp IJ$ và $IH \perp CI \Rightarrow IH \perp \text{mp}(CIJ) \Leftrightarrow IH \perp CD$. Vì $IH \perp CD$ mà $MN \parallel IH$ (do cùng nằm trên $P$ và cùng vuông góc với $AB$) nên $MN \perp CD \Rightarrow MN$ là đường vuông góc chung của $AB$ và $CD \Rightarrow$ đường vuông góc chung của $AB$ và $CD$ đi qua trung điểm $N$ của $CD$. Chứng minh tương tự, ta có $M$ là trung điểm $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-03-bai10-h2.svg' | relative_url }}" alt="Bài 10/140 (Hình 2): Đường vuông góc chung MN đi qua trung điểm hai cạnh đối AB và CD">
  <figcaption>Hình 2 (Bài 10/140)</figcaption>
</figure>

Xét phép đối xứng qua trục $MN$. Qua phép đối xứng đó thì $C \to D$, $A \to B$, đoạn $AC \to$ đoạn $BD \Rightarrow AC = BD$. Chứng minh tương tự, $AB = CD$ và $AD = BC$. Như vậy tứ diện có các mặt trung diện trùng với các mặt phân giác là tứ diện gần đều.

Ngược lại, giả sử $ABCD$ là tứ diện gần đều. Xét một mặt trung diện nào đó của tứ diện, chẳng hạn mặt $ABN$ ($M, N$ là trung điểm $AB, CD$). Do $AB = CD$, $AC = BD$, $AD = BC \Rightarrow \triangle BCD = \triangle ADC \Rightarrow AN = BN \Rightarrow MN \perp AB$. Tương tự $MN \perp CD \Rightarrow$ tứ diện $ABDN$ là ảnh của tứ diện $BACN$ qua phép đối xứng qua trục $MN \Rightarrow ((ABN), (ABD)) = ((ABN), (ABC)) \Rightarrow ABN$ cũng chính là mặt phân giác của tứ diện.

Vậy những tứ diện gần đều và chỉ những tứ diện đó có các mặt trung diện trùng với các mặt phân giác.

*Nhận xét:* Nhiều bạn giải được đúng bài này, tuy vậy còn một số bạn không xét phần đảo nên lời giải chưa đầy đủ. Bạn Phùng Hồ Hải 10 CT, ĐHTH Hà Nội có lời giải lượng giác tốt.

*Đ.B.K*
