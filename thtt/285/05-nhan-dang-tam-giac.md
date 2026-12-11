---
layout: thtt_article
title: "Nhận dạng tam giác"
slug: "05-nhan-dang-tam-giac"
section: "Dành cho thi vào đại học"
author: "Nguyễn Thanh Giang (GV trường THPT năng khiếu tỉnh Hưng Yên)"
issue: 285
month: "03"
year: 2001
magazine_pages: "6–7, 5"
pages: "6–7, 5"
lang: vi
permalink: /thtt/285/05-nhan-dang-tam-giac/
---

Bài toán về nhận dạng tam giác thường là bài toán khó trong các kì thi, đặc biệt là các kì thi tuyển sinh. Bài viết này đề cập đến một số hướng biến đổi để nhận dạng tam giác trong các đề thi như thế.

## 1. Xác định quan hệ giữa các cạnh hoặc các góc của tam giác

**Ví dụ 1.** *Xác định dạng của tam giác $ABC$ biết các góc của tam giác thỏa mãn phương trình:*
$$\sin 2x + \sin x - \cos x = \frac{1}{2}. \qquad (1)$$

**Giải.** Ta có:
$$(1) \iff 2\sin x(2\cos x + 1) - (2\cos x + 1) = 0 \iff (2\cos x + 1)(2\sin x - 1) = 0$$
$$\iff \begin{cases} \cos x = -\dfrac{1}{2} \\ \text{hoặc } \sin x = \dfrac{1}{2} \end{cases} \iff \left[\begin{aligned} x &= \frac{2\pi}{3} + 2k\pi \\ x &= -\frac{2\pi}{3} + 2k\pi \\ x &= \frac{\pi}{6} + 2n\pi \\ x &= \frac{5\pi}{6} + 2n\pi. \end{aligned}\right.$$
Với $0 < x < \pi$ ta có $x = \dfrac{2\pi}{3};\; \dfrac{\pi}{6};\; \dfrac{5\pi}{6}$, do đó tam giác $ABC$ chỉ có thể có 2 góc $\dfrac{\pi}{6}$ và 1 góc $\dfrac{2\pi}{3}$.

Vậy tam giác $ABC$ cân, góc ở đỉnh có số đo $\dfrac{2\pi}{3}$.

**Ví dụ 2.** *Tam giác $ABC$ thỏa mãn $r : r_a : R = 2 : 6 : 5$. Nhận dạng tam giác $ABC$?*

**Lời giải.** Ta có $r = \dfrac{S}{p}$; $r_a = \dfrac{S}{p-a}$; $\dfrac{r}{r_a} = \dfrac{1}{3} \implies \dfrac{p-a}{p} = \dfrac{1}{3} \implies p = \dfrac{3a}{2} \implies b + c = 2a$. $\qquad (2)$

Lại có $S = \dfrac{abc}{4R}$; $\dfrac{r}{R} = \dfrac{2}{5} \implies \dfrac{4S^2}{abcp} = \dfrac{2}{5} \implies 10(p-a)(p-b)(p-c) = abc \implies 5[p^2 - p(b+c) + bc] = bc$.

Thay $p = \dfrac{3a}{2}$ ta có $bc = \dfrac{15a^2}{16}$. $\qquad (3)$

Từ $(2)$ và $(3)$ ta có $b, c$ là nghiệm của phương trình:
$$x^2 - 2ax + \frac{15a^2}{16} = 0 \implies x = \frac{3a}{4};\; \frac{5a}{4}.$$
Do đó tam giác $ABC$ vuông tại $B$ hoặc $C$.

## 2. Sử dụng các phép biến đổi lượng giác để tính góc

**Ví dụ 3.** *Tam giác $ABC$ thỏa mãn:*
$$r + r_a + r_b + r_c = a + b + c.$$
*Nhận dạng tam giác $ABC$?*

**Lời giải.** Sử dụng kết quả:
$$r = 4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}; \quad p = 4R\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2};$$
$$r_a = 4R\sin\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}; \quad r_b = 4R\sin\frac{B}{2}\cos\frac{A}{2}\cos\frac{C}{2}; \quad r_c = 4R\sin\frac{C}{2}\cos\frac{A}{2}\cos\frac{B}{2};$$
$$\sin A + \sin B + \sin C = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}$$
và biến đổi đẳng thức đề bài đưa về:
$$\left(\sin\frac{A}{2} - \cos\frac{A}{2}\right)\left(\cos\frac{B-C}{2} - \cos\frac{A}{2}\right) = 0 \iff \left[\begin{aligned} \sin\frac{A}{2} &= \cos\frac{A}{2} \\ \cos\frac{B-C}{2} &= \cos\frac{A}{2} \end{aligned}\right. \implies \left[\begin{aligned} A &= \frac{\pi}{2} \\ B;\, C &= \frac{\pi}{2}. \end{aligned}\right.$$
Vậy tam giác $ABC$ là tam giác vuông.

**Ví dụ 4.** *Tam giác $ABC$ thỏa mãn:*
$$2\cos A\sin B\sin C + \sqrt{3}(\sin A + \cos B + \cos C) = \frac{17}{4}. \qquad (4)$$
*(Nguyên bản đề in nhầm $\sin A + \sin B + \sin C$, trong lời giải là $\sin A + \cos B + \cos C$.)*
*Nhận dạng tam giác $ABC$?*

**Lời giải.** Sử dụng định lí hàm số cosin ta có:
$$\cos A = \frac{b^2 + c^2 - a^2}{2bc} = \frac{\sin^2 B + \sin^2 C - \sin^2 A}{2\sin B\sin C} \implies 2\cos A\sin B\sin C = \sin^2 B + \sin^2 C - \sin^2 A.$$
Do đó:
$$\begin{aligned}
(4) &\iff \sin^2 B + \sin^2 C - \sin^2 A + \sqrt{3}\sin A + \sqrt{3}\cos B + \sqrt{3}\cos C = \frac{17}{4} \\
&\iff 2 - (\cos^2 C - \sqrt{3}\cos C) - (\cos^2 B - \sqrt{3}\cos B) - (\sin^2 A - \sqrt{3}\sin A) = \frac{17}{4} \\
&\iff \left(\cos C - \frac{\sqrt{3}}{2}\right)^2 + \left(\cos B - \frac{\sqrt{3}}{2}\right)^2 + \left(\sin A - \frac{\sqrt{3}}{2}\right)^2 = 0 \\
&\iff \begin{cases} \cos B = \cos C = \dfrac{\sqrt{3}}{2} \\ \sin A = \dfrac{\sqrt{3}}{2} \end{cases} \iff \begin{cases} B = C = \dfrac{\pi}{6} \\ A = \dfrac{2\pi}{3}. \end{cases}
\end{aligned}$$
Vậy tam giác $ABC$ cân tại $A$ và $A = \dfrac{2\pi}{3}$.

## 3. Sử dụng bất đẳng thức cơ bản trong tam giác và các bất đẳng thức đại số

**Ví dụ 5.** *Tam giác $ABC$ thỏa mãn:*
$$\sqrt{\operatorname{tg}^8 A + \operatorname{tg}^8 B + \operatorname{tg}^8 C} = 3\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C. \qquad (5)$$

**Lời giải.** Từ giả thiết ta có $\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C > 0 \implies \operatorname{tg} A > 0;\; \operatorname{tg} B > 0;\; \operatorname{tg} C > 0 \implies \triangle ABC$ nhọn.

Với $\triangle ABC$ bất kì ta chứng minh được:
$$\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C = \operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C.$$
Sử dụng bất đẳng thức Côsi ta có:
$$\begin{aligned}
\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C &= \operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C \ge 3\sqrt[3]{\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C} \\
&\iff (\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C)^2 \ge 27 \\
&\iff (\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C)^8 \ge 27(\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C)^6 \\
&\iff \left(\sqrt[3]{\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C}\right)^8 \ge 3\left(\sqrt[3]{\operatorname{tg} A\operatorname{tg} B\operatorname{tg} C}\right)^6 \\
&\iff 9\operatorname{tg}^2 A\operatorname{tg}^2 B\operatorname{tg}^2 C \le 3\sqrt[3]{\operatorname{tg}^8 A\operatorname{tg}^8 B\operatorname{tg}^8 C} \le \operatorname{tg}^8 A + \operatorname{tg}^8 B + \operatorname{tg}^8 C. \qquad (6)
\end{aligned}$$
Khi đó $(5)$ thỏa mãn $\iff (6)$ trở thành đẳng thức $\iff \operatorname{tg} A = \operatorname{tg} B = \operatorname{tg} C \iff \triangle ABC$ đều.

**Ví dụ 6.** *Tam giác $ABC$ nhọn thỏa mãn:*
$$P = \frac{\operatorname{tg}^2 A}{\sin\dfrac{A}{2}} + \frac{\operatorname{tg}^2 B}{\sin\dfrac{B}{2}} + \frac{\operatorname{tg}^2 C}{\sin\dfrac{C}{2}} = 18. \qquad (7)$$

**Lời giải.** Sử dụng bất đẳng thức Bunhiacôpski cho $\dfrac{\operatorname{tg} A}{\sqrt{\sin\frac{A}{2}}};\; \dfrac{\operatorname{tg} B}{\sqrt{\sin\frac{B}{2}}};\; \dfrac{\operatorname{tg} C}{\sqrt{\sin\frac{C}{2}}}$ và $\sqrt{\sin\frac{A}{2}},\; \sqrt{\sin\frac{B}{2}},\; \sqrt{\sin\frac{C}{2}}$ ta có:
$$\left(\frac{\operatorname{tg}^2 A}{\sin\frac{A}{2}} + \frac{\operatorname{tg}^2 B}{\sin\frac{B}{2}} + \frac{\operatorname{tg}^2 C}{\sin\frac{C}{2}}\right)\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right) \ge (\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C)^2. \qquad (a)$$
Do đó:
$$P \ge \frac{(\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C)^2}{\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}} = Q.$$
Với tam giác $ABC$ nhọn ta luôn có:
$$\begin{cases} \operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C \ge 3\sqrt{3} \\ \sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le \dfrac{3}{2}. \end{cases} \qquad (b)$$
Từ đó suy ra $Q \ge 18 \implies P \ge 18$. $\qquad (8)$

Tam giác $ABC$ nhọn thỏa mãn $(7) \iff (8)$ trở thành đẳng thức $\iff (a), (b)$ trở thành đẳng thức $\iff \triangle ABC$ là tam giác đều.

## 4. Sử dụng các bất đẳng thức chứa tham số

**Ví dụ 7.**
1. Chứng minh rằng:
$$x^\alpha \ge \alpha x - \alpha + 1; \quad \forall \alpha > 1;\; \forall x > 0.$$
2. Tam giác $ABC$ thỏa mãn:
$$\left(\operatorname{tg}\frac{A}{2}\right)^{2\sqrt{2}} + \left(\operatorname{tg}\frac{B}{2}\right)^{2\sqrt{2}} + \left(\operatorname{tg}\frac{C}{2}\right)^{2\sqrt{2}} = 3^{1-\sqrt{2}}. \qquad (9)$$
Nhận dạng tam giác $ABC$?

**Lời giải.**
1. Bằng cách sử dụng đạo hàm ta chứng minh được:
$$x^\alpha \ge \alpha x - \alpha + 1; \quad \forall \alpha > 1;\; \forall x > 0.$$
Dấu bằng xảy ra khi $x = 1$.
2. *Nhận xét:* Liên hệ với câu 1. Dễ thấy đẳng thức ở $(9)$ xảy ra khi tam giác $ABC$ đều do đó phải điều chỉnh hệ số của $\operatorname{tg}\dfrac{A}{2}$ để có được điều này.

Liên hệ với bất đẳng thức trong tam giác bất kì:
$$\operatorname{tg}^2\frac{A}{2} + \operatorname{tg}^2\frac{B}{2} + \operatorname{tg}^2\frac{C}{2} \ge 1.$$
Do đó lấy $x = 3\operatorname{tg}^2\dfrac{A}{2}$ và $\alpha = \sqrt{2}$ ta có:
$$\left(3\operatorname{tg}^2\frac{A}{2}\right)^{\sqrt{2}} \ge 3\sqrt{2}\operatorname{tg}^2\frac{A}{2} - \sqrt{2} + 1;$$
$$\left(3\operatorname{tg}^2\frac{B}{2}\right)^{\sqrt{2}} \ge 3\sqrt{2}\operatorname{tg}^2\frac{B}{2} - \sqrt{2} + 1;$$
$$\left(3\operatorname{tg}^2\frac{C}{2}\right)^{\sqrt{2}} \ge 3\sqrt{2}\operatorname{tg}^2\frac{C}{2} - \sqrt{2} + 1.$$
Từ đó bài toán sẽ được giải quyết.

## Bài tập tự luyện

Cuối cùng mời các bạn làm một số bài tập sau:

**Bài 1.** Tam giác $ABC$ thỏa mãn:
$$\begin{cases} \sin B + \sin C = 2\sin A \\ \operatorname{tg} B + \operatorname{tg} C = 2\operatorname{tg} A. \end{cases}$$
Nhận dạng tam giác $ABC$.

**Bài 2.** Tam giác $ABC$ thỏa mãn:
$$\frac{4\sin A\sin B\sin C}{ab + bc + ca} = \frac{a + b + c}{18R^3}.$$
Nhận dạng tam giác $ABC$.

**Bài 3.** Tam giác $ABC$ thỏa mãn:
$$\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C} - (\operatorname{cotg} A + \operatorname{cotg} B + \operatorname{cotg} C) = \sqrt{3}.$$
Nhận dạng tam giác $ABC$.

**Bài 4.** Tam giác $ABC$ thỏa mãn:
$$\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} = \frac{1}{8}\cos A\cos B\cos C.$$
Nhận dạng tam giác $ABC$.

> **Đón đọc THTT số 286 (4-2001):**
> - *Ước lượng khoảng cách giữa các điểm đặc biệt trong tam giác*.
> - Dành cho THCS: *Đề thi tuyển sinh lớp 10 chuyên Toán trường ĐHSP Hà Nội* và *Vẽ hình phụ trong chứng minh*.
> - Dành cho thi vào Đại học: *Đề thi tuyển sinh môn Toán vào ĐH Thương Mại* và *Kết hợp các hệ thức lượng giác đơn giản khi giải các đề thi tuyển sinh Đại học*.
> - *Phương pháp đơn giản giải bài toán quân mã đi tuần*.
> - Các chuyên mục: *Toán học muôn màu*, *Giải trí toán học*, *Sai lầm ở đâu*, và cuộc chơi *Đoán tuổi, biết ai qua ảnh*. — *THTT*
