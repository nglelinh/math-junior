---
layout: thtt_article
title: "Đề thi môn Toán tuyển sinh vào trường Đại học Xây dựng năm 1999"
slug: "07-de-thi-mon-toan-tuyen-sinh-dh-xay-dung-1999"
section: "Dành cho các bạn chuẩn bị thi đại học"
author: "Doãn Tam Hòe (Đại học Xây dựng Hà Nội)"
issue: 267
month: "09"
year: 1999
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/267/07-de-thi-mon-toan-tuyen-sinh-dh-xay-dung-1999/
---

## Đề thi

**Câu I.** Cho hàm số $f(x) = \dfrac{x^2}{\sqrt{x^2 - 1}}$.

1. Tìm tập xác định và tìm các khoảng đồng biến, nghịch biến của $f(x)$;

2. Tìm các đường tiệm cận của đồ thị $y = f(x)$;

3. *Chưa phân ban:* Chứng minh rằng:
$$2{,}5 < \int_2^3 f(x)\,dx < \frac{9\sqrt{2}}{4}.$$

   *Chuyên ban:* Tính $\displaystyle\int_{\sqrt{3}/2}^{\sqrt{8}/3} f\!\left(\frac{1}{x}\right)\,dx$.

**Câu II.**

1. Giải phương trình:
$$\log_x(\cos x - \sin x) + \log_{1/x}(\cos x + \cos 2x) = 0;$$

2. Giải bất phương trình:
$$(x^3 + 1) + (x^2 + 1) + 3x\sqrt{x + 1} > 0.$$

**Câu III.**

1. Tìm $\displaystyle\int \frac{\sin(\alpha + x)}{\cos^2 x}\,dx$ ($\alpha$ là hằng số);

2. Tìm giá trị lớn nhất và bé nhất của biểu thức $A = 2x - y - 2$, với $x, y$ thỏa mãn phương trình $\dfrac{x^2}{4} + \dfrac{y^2}{9} = 1$.

**Câu IV.** Trong hệ tọa độ Đềcác trực chuẩn $Oxyz$ cho $O(0, 0, 0)$; $B(a, 0, 0)$; $D(0, 1, 0)$; $O'(0, 0, a)$ là $4$ đỉnh của hình hộp chữ nhật $OBCD.O'B'C'D'$.

1. Tìm $a$ để hai vectơ $\overrightarrow{BD}, \overrightarrow{O'C}$ vuông góc với nhau;

2. *Chưa phân ban:* Cho $a = 2$, viết phương trình đường vuông góc chung của hai đường thẳng $BD$ và $CD'$;

   *Chuyên ban:* Cho $a = 2$, viết phương trình hình chiếu vuông góc của đường thẳng $BD'$ lên mặt phẳng $OCB'$;

3. Cho $a = 2$, tìm tọa độ hai đỉnh $M, N$ của tam giác $EMN$, biết $E(1, 0, 1)$ và hai đường cao của tam giác đó nằm trên các đường thẳng $BD$ và $DO'$.

## Hướng dẫn giải

**Câu I.**

1. Hàm xác định với $x$ thuộc một trong hai khoảng $(-\infty; -1)$; $(1; +\infty)$. Đạo hàm
$$f'(x) = \frac{(x^2 - 2)x}{(x^2 - 1)^{3/2}};$$
do đó hàm số nghịch biến trong các khoảng $(-\infty; -\sqrt{2})$; $(1, \sqrt{2})$; đồng biến trong các khoảng $(-\sqrt{2}, -1)$; $(\sqrt{2}, +\infty)$.

2. Hai tiệm cận đứng là $x = -1$ và $x = 1$; Hai tiệm cận xiên là $y = -x$ và $y = x$.

3. *Chưa phân ban:* Vì trong đoạn $[2, 3]$ hàm $f(x)$ đồng biến (thực sự), nên
$$\int_2^3 f(x)\,dx < \int_2^3 f(3)\,dx = \frac{9\sqrt{2}}{4};$$
vì trong đoạn $[2, 3]$ có $x < f(x)$, nên
$$2{,}5 = \int_2^3 x\,dx < \int_2^3 f(x)\,dx.$$

   *Chuyên ban:*
$$I = \int_{\sqrt{3}/2}^{\sqrt{8}/3} f\!\left(\frac{1}{x}\right)\,dx = \int_{\sqrt{3}/2}^{\sqrt{8}/3} \frac{1}{x^2\sqrt{\dfrac{1}{x^2} - 1}}\,dx = \int_{\sqrt{3}/2}^{\sqrt{8}/3} \frac{-x}{\big[(1 - x^2) - 1\big]\sqrt{1 - x^2}}\,dx.$$
Đặt $t = \sqrt{1 - x^2}$. Khi đó $x = \dfrac{\sqrt{3}}{2} \implies t = \dfrac{1}{2}$; $x = \dfrac{\sqrt{8}}{3} \implies t = \dfrac{1}{3}$ và
$$I = \int_{1/2}^{1/3} \frac{dt}{t^2 - 1} = \frac{1}{2}\ln\left|\frac{\dfrac{1}{3} - 1}{\dfrac{1}{3} + 1} \times \frac{\dfrac{1}{2} + 1}{\dfrac{1}{2} - 1}\right| = \frac{1}{2}\ln\frac{3}{2}.$$

**Câu II.**

1. Phương trình tương đương với $\log_x(\cos x - \sin x) - \log_x(\cos x + \cos 2x) = 0$ và do đó tương đương với hệ:
$$\begin{cases} x > 0;\; x \ne 1 \\ \cos x - \sin x > 0 \\ \cos 2x = -\sin x. \end{cases}$$
Giải phương trình $\cos 2x = -\sin x$ hay $\cos 2x = \cos\!\left(\dfrac{\pi}{2} + x\right)$ được kết quả là $x = -\dfrac{\pi}{6} + \dfrac{2}{3}k\pi$ ($k \in \mathbb{Z}$). Đối chiếu với điều kiện $\begin{cases} x > 0 \\ x \ne 1 \\ \cos x - \sin x > 0 \end{cases}$ được đáp số của bài toán là $x = -\dfrac{\pi}{6} + 2k\pi$ ($k \in \mathbb{N}^*$).

2. Đặt $t = x\sqrt{x + 1}$, đưa bất phương trình về dạng $t^2 + 3t + 2 > 0$ và giải ra được: $t < -2$ hoặc $t > -1$. Với $x \in [-1, 0]$ giá trị của $t$ thuộc $(-1, 0]$; khi $x$ không âm giá trị của $t$ cũng không âm. Vậy $t > -1$ được thỏa mãn với mọi $x \ge -1$. Đáp số $x \ge -1$.

**Câu III.**

1. Phân tích $I = \displaystyle\int \frac{\sin(\alpha + x)}{\cos^2 x}\,dx$ thành tổng $I = I_1\sin\alpha + I_2\cos\alpha$, trong đó
$$I_1 = \int \frac{dx}{\cos x}; \qquad I_2 = \int \frac{\sin x\,dx}{\cos^2 x}.$$
Do đó:
$$I = \sin\alpha \cdot \ln\left|\operatorname{tg}\!\left(\frac{\pi}{4} + \frac{x}{2}\right)\right| + \cos\alpha \cdot \frac{1}{\cos x} + C.$$

2. Đặt $x = 2\cos t$; $y = 3\sin t$ ta có $A = 4\cos t - 3\sin t - 2$. Có $A = 5\cos(t + \varphi) - 2$, với $\varphi$ là góc mà $\cos\varphi = 0{,}8$ và $\sin\varphi = 0{,}6$. Do đó giá trị lớn nhất của $A$ là $3$, giá trị nhỏ nhất của $A$ là $-7$.

**Câu IV.**

1. Hai vectơ $\overrightarrow{BD}, \overrightarrow{O'C}$ có tọa độ tương ứng là $(-a, 1, 0)$ và $(a, 1, -a)$. Hai vectơ đó vuông góc với nhau khi và chỉ khi tích vô hướng của chúng bằng $0$, tức là
$$(-a)\cdot a + 1\cdot 1 + 0\cdot(-a) = 0 \quad \text{hay} \quad a^2 - 1 = 0,$$
suy ra $a = \pm 1$.

2. *Chưa phân ban:* Phương trình tham số của hai đường thẳng $BD$ và $CD'$ tương ứng là
$$\begin{cases} x = 2 - 2u \\ y = u \\ z = 0 \end{cases} \quad \text{và} \quad \begin{cases} x = 2 - 2v \\ y = 1 \\ z = 2v. \end{cases}$$
Tìm $u, v$ để $M(2 - 2u, u, 0)$ và $N(2 - 2v, 1, 2v)$ là giao điểm của đường vuông góc chung với $BD$ và $CD'$ tương ứng, khi đó vectơ $\overrightarrow{MN}$ có tọa độ là $(-2v + 2u, 1 - u, 2v)$ và nó vuông góc với các vectơ $\overrightarrow{BD}, \overrightarrow{CD'}$. Đi đến hệ phương trình:
$$\begin{cases} (4v - 4u) + (1 - u) = 0 \\ (4v - 4u) + 4v = 0, \end{cases} \quad \text{giải ra được} \quad \begin{cases} u = 1/3 \\ v = 1/6. \end{cases}$$
Điểm $M$ có tọa độ $(4/3, 1/3, 0)$ và vectơ $\overrightarrow{MN}$ có tọa độ $(1/3, 2/3, 1/3)$. Phương trình đường vuông góc chung cần tìm:
$$\begin{cases} x = t + 4/3 \\ y = 2t + 1/3 \\ z = t. \end{cases}$$

   *Chuyên ban:* Phương trình mặt phẳng qua $BD'$ vuông góc với $OCB'$ là
$$\begin{cases} x = 2 - 2u + 1v \\ y = 0 + 1u - 2v \\ z = 0 + 2u - 1v \end{cases} \quad \text{hay} \quad x + z = 2.$$
Phương trình mặt phẳng $OCB'$:
$$\begin{cases} x = 0 + 2u + 2v \\ y = 0 + 1u + 0v \\ z = 0 + 0u + 2v \end{cases} \quad \text{hay} \quad x - 2y - z = 0.$$
Phương trình hình chiếu là $\begin{cases} x + z = 2 \\ x - 2y - z = 0. \end{cases}$

3. Vì $E$ là trung điểm của đoạn thẳng $BO'$ nên $E$ nằm trong mặt phẳng xác định bởi hai đường thẳng $BD$ và $DO'$. Tọa độ hai vectơ $\overrightarrow{BD}, \overrightarrow{DO'}$ tương ứng là $(-2, 1, 0)$ và $(0, -1, 2)$. Mặt phẳng $P$ qua $E$ vuông góc với $BD$ cắt $DO'$ tại một đỉnh tam giác, chẳng hạn là đỉnh $M$. Phương trình mặt phẳng $P$: $-2x + y + 2 = 0$; Phương trình đường thẳng $DO'$: $\begin{cases} x = 0 \\ y = 1 - t \\ z = 2t. \end{cases}$ Do đó tọa độ điểm $M$ là $(0, -2, 6)$. Tương tự (hoặc áp dụng tính đối xứng), có đỉnh thứ hai là $N$ có tọa độ $(6, -2, 0)$.

## Đón đọc số 268 (10/99)

Một tháng nữa, các bạn lại có trên tay số tạp chí đầu quí IV với những bài viết bổ ích:

- Đa thức hệ số nguyên
- Đề thi Olympic toán của Ucraina
- Đề thi tuyển sinh môn toán của trường Đại học Mỏ – Địa chất Hà Nội năm 1999 cùng hướng dẫn giải.
- Kỉ niệm cuối cùng với Erdös

Ở số tạp chí này, các bạn sẽ biết kết quả Cuộc thi Vui hè 99 và những chuyên mục thường kì. Để chuẩn bị mọi mặt đầy đủ hơn, trong năm 1999 tạp chí chưa tăng trang, tăng giá. Các bạn hãy đặt mua báo quí IV gấp kẻo lỡ hạn.

*TH&TT*
