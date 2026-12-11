---
layout: thtt_article
title: "Hướng dẫn giải Đề thi tuyển sinh lớp 10 THPT chuyên Toán Tin Trường ĐHSP Hà Nội năm 2004"
slug: "04-huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-toan-tin-dhsp-ha-noi-2004"
section: "Đề thi tuyển sinh"
author: "Doãn Minh Cường (GV khối PTCTT ĐHSP Hà Nội)"
issue: 335
month: "05"
year: 2005
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/335/04-huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-toan-tin-dhsp-ha-noi-2004/
---

*(Đề thi đã đăng trên THTT số 334, tháng 4 năm 2005)*

### Ngày thứ nhất

**Câu 1.** Đặt $\begin{cases} x + y = u \\ xy = v \end{cases}$, hệ trở thành:
$$\begin{cases} u^2 - 3v = 19 \\ (u^2 - 2v)^2 - v^2 = 931 \end{cases} \Leftrightarrow \begin{cases} u^2 = 3v + 19 \\ (3v + 19 - 2v)^2 - v^2 = 931 \end{cases} \Leftrightarrow \begin{cases} v = 15 \\ u^2 = 64. \end{cases}$$
Suy ra các nghiệm $(x, y)$ là $(3; 5)$, $(5; 3)$, $(-3; -5)$, $(-5; -3)$.

**Câu 2.** Giả sử PT có nghiệm $x = x_0$, khi đó
$$(x_0 + 2)\sqrt{x_0 + 1} = 2x_0 + 1. \tag{1}$$
Vì $x_0 + 1 \ge 0$ nên $(x_0 + 2)\sqrt{x_0 + 1} \ge 0 \Rightarrow 2x_0 + 1 \ge 0 \Rightarrow x_0 \ge -\dfrac{1}{2}$.

Từ đó bình phương hai vế của PT được:
$$(x_0^2 + 4x_0 + 4)(x_0 + 1) = 4x_0^2 + 4x_0 + 1 \Rightarrow x_0^3 + x_0^2 + 4x_0 + 3 = 0,$$
vô lí vì $x_0^3 + x_0^2 + 4x_0 + 3 = x_0^2(x_0 + 1) + 2(2x_0 + 1) + 1 \ge 1$ với mọi $x_0 \ge -\dfrac{1}{2}$. Vậy PT đã cho vô nghiệm.

**Câu 3.** Đặt $a = x + y$ với $x = \sqrt[3]{3 + 2\sqrt{2}}$, $y = \sqrt[3]{3 - 2\sqrt{2}}$ thì cần chứng minh $a^8 > 3^6$.
Ta có $x^3 + y^3 = 6$ và $xy = 1$ nên:
$$a^3 = (x^3 + y^3) + 3xy(x + y) = 6 + 3a = 3(1 + 1 + a) > 3\left(3\sqrt[3]{1 \cdot 1 \cdot a}\right)$$
(vì $x > 1, y > 0$ nên $a > 1$). Do đó:
$$a^9 > (3^2)^3 \cdot a \Rightarrow a^8 > 3^6.$$

**Câu 4.** Ta có
$$S = p + (p+1) + (p+2) + \dots + q = \frac{(p+q)(q-p+1)}{2}.$$
Ta tìm $p, q$ nguyên dương sao cho:
$$\begin{cases} 0 < p < q < n & (1) \\ S \mathbin{\vdots} n & (2) \end{cases}$$

1) Với $n = 18^{6^{2004}}$, từ (2) có $(q + 1 - p)(p + q) \mathbin{\vdots} 2 \cdot 2^{6^{2004}} \cdot 9^{6^{2004}}$.
Chú ý $q + 1 - p < p + q$ và $(q + 1 - p), (p + q)$ khác tính chẵn lẻ, đồng thời $2 \cdot 2^{6^{2004}} < 9^{6^{2004}}$ nên chọn được $p, q$ sao cho:
$$\begin{cases} q + 1 - p = 2 \cdot 2^{6^{2004}} \\ p + q = 9^{6^{2004}} \end{cases} \Leftrightarrow \begin{cases} p = \dfrac{9^{6^{2004}} - 2 \cdot 2^{6^{2004}} + 1}{2} \\ q = \dfrac{9^{6^{2004}} + 2 \cdot 2^{6^{2004}} - 1}{2} \end{cases}$$
nghĩa là $p, q$ thỏa mãn (1) và (2).

2) Giả sử có $p, q$ nguyên dương thỏa mãn (1), (2) với $n = 16^{6^{2004}}$ thì từ (2) suy ra
$$(q - p + 1)(p + q) \mathbin{\vdots} 2n = 2 \cdot 16^{6^{2004}}.$$
Chú ý rằng hai số $(q - p + 1)$ và $(q + p)$ khác tính chẵn lẻ nên chỉ có thể xảy ra một trong hai khả năng sau:
- a) Nếu $(q - p + 1)$ lẻ và $(q + p)$ chẵn: Từ (2) có $(q + p) \mathbin{\vdots} 2n \Rightarrow p + q \ge 2n \Rightarrow p \ge n$ hoặc $q \ge n$, trái với (1).
- b) Nếu $(q - p + 1)$ chẵn và $(q + p)$ lẻ: Từ (2) có $(q - p + 1) \mathbin{\vdots} 2n \Rightarrow q - p + 1 \ge 2n \Rightarrow p + q \ge 2n \Rightarrow p \ge n$ hoặc $q \ge n$, trái với (1).

Vậy số $n = 16^{6^{2004}}$ không có tính chất đã nêu.

**Câu 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/dhsp-cau5.svg' | relative_url }}" alt="Hình minh họa Câu 5">
</figure>

1) Từ giả thiết có $\widehat{CAB} = \widehat{PAC} + \widehat{PAB} = 40^\circ = \widehat{ABC}$ nên $\triangle CAB$ cân ở đỉnh $C$ với góc $\widehat{ACB} = 100^\circ$.
Dựng $CH \perp AB$ thì $CH$ là trục đối xứng của tam giác $CAB$ và tam giác $CPQ$, do đó tam giác $CPQ$ cân ở đỉnh $C$.
Mặt khác tam giác $PCA$ đối xứng với tam giác $QCB$ qua trục $CH$ nên $\widehat{QCB} = \widehat{PCA} = 20^\circ \Rightarrow \widehat{PCQ} = 60^\circ$, suy ra $\triangle CPQ$ là tam giác đều.

2) Ta có $\widehat{CQB} = \widehat{CPA} = 150^\circ$ mà $\widehat{CQP} = 60^\circ$ nên $\widehat{PQB} = 150^\circ$. Do đó $\triangle QCB = \triangle QPB$ (c.g.c), suy ra $\widehat{QPB} = \widehat{QCB} = \widehat{PCA} = 20^\circ$, vậy $\widehat{CPB} = 80^\circ$.

### Ngày thứ hai

**Câu 6.** Đặt $a = \sqrt{x}, b = \sqrt{y}, c = \sqrt{z}$ ($a, b, c$ đều dương) và áp dụng các BĐT $(a+b+c)^2 \le 3(a^2+b^2+c^2)$ và $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{9}{a+b+c}$ ($\forall a, b, c > 0$) ta được:
$$P = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a+b+c} \ge \frac{9}{\sqrt{3(a^2+b^2+c^2)}} = \frac{9}{3} = 3.$$
Đẳng thức xảy ra khi $x = y = z = \dfrac{x+y+z}{3} = 1$. Vậy $\min P = 3$.

**Câu 7.** Giả sử $(x, y, z)$ là một bộ ba số dương thỏa mãn hệ PT đã cho. Không mất tổng quát, giả sử $0 < x \le y \le z$. Như vậy:
$$\begin{cases} 2x^{2004} = y^6 + z^6 \ge x^6 + x^6 \\ 2z^{2004} = x^6 + y^6 \le z^6 + z^6 \end{cases} \Rightarrow \begin{cases} x^{2004} \ge x^6 \\ z^{2004} \le z^6 \end{cases} \Rightarrow \begin{cases} x \ge 1 \\ z \le 1 \end{cases}$$
$\Rightarrow x = y = z = 1$. Đảo lại, dễ thấy $x = y = z = 1$ là một bộ ba số dương thỏa mãn hệ PT đã cho.

**Câu 8.** Vế trái PT là một tam thức bậc hai $ax^2 + bx + c$. Cho $x$ lần lượt nhận các giá trị $1, \sqrt{2}, \sqrt{3}$ ta được hệ PT:
$$\begin{cases} a + b + c = 2 \\ 2a + \sqrt{2}b + c = 3 \\ 3a + \sqrt{3}b + c = 4 \end{cases}$$
Giải hệ này tìm được $a = c = 1, b = 0$. Phương trình đã cho viết lại thành:
$$x^2 + 1 = 3x - 1.$$
Giải PT này ta được $x_1 = 1$; $x_2 = 2$.

**Câu 9.** 1) Kí hiệu PT đã cho là (1). Dễ thấy $(1; 1; 1)$ là một nghiệm nguyên dương của (1). Để tìm các nghiệm nguyên dương dạng $(x; 1; 1)$, ta cho $y = z = 1$ thì (1) trở thành: $x^2 + 2 = 3x$. Giải ra hai nghiệm $x = 1, x = 2$. Ta nhận được hai nghiệm $(1; 1; 1)$ và $(2; 1; 1)$.
Vì PT (1) đối xứng đối với $x, y, z$ nên $(1; 2; 1)$ và $(1; 1; 2)$ cũng là nghiệm của (1).
Vậy $(1; 1; 1)$, $(2; 1; 1)$, $(1; 2; 1)$, $(1; 1; 2)$ là bốn nghiệm nguyên dương khác nhau của PT đã cho.

2) Bộ ba số $(x = x_0; y = y_0; z = z_0)$ là một nghiệm nguyên dương của (1) thì $x = x_0$ là một nghiệm nguyên dương của:
$$x^2 - 3y_0 z_0 x + y_0^2 + z_0^2 = 0. \tag{2}$$
Khi đó, theo định lí Vi-ét, nghiệm còn lại của (2) là $x = 3y_0 z_0 - x_0$ cũng là số nguyên. Hơn nữa, nếu $1 \le x_0 \le y_0 \le z_0$ thì $x = 3y_0 z_0 - x_0 > (y_0 z_0 - x_0) + y_0 z_0 + y_0 z_0 > z_0$.
Do tính đối xứng của PT (1) thì $x_1 = y_0; y_1 = z_0; z_1 = 3y_0 z_0 - x_0$ cũng là nghiệm nguyên dương của PT (1) với $x_1 \le y_1 < z_1$. Do đó từ một nghiệm $(x_0; y_0; z_0)$ thỏa mãn ĐK $1 \le x_0 \le y_0 \le z_0$ ta tìm được một nghiệm nguyên dương $(x_1, y_1, z_1)$ cũng thỏa mãn ĐK $1 \le x_1 \le y_1 \le z_1$ mà $z_1 > z_0$. Tiếp tục như thế thì PT (1) có vô số nghiệm nguyên dương.

**Câu 10.** 1) Từ giả thiết có: $\widehat{ABM} = \widehat{ACB} = \widehat{ABC} = \widehat{ACN} = \widehat{BAC} = 60^\circ$, suy ra $AC \parallel MB$ và $CN \parallel BA$. Ta có $\widehat{NMB} = \widehat{NAC}$, do đó $\triangle ACN \backsim \triangle MBA$, suy ra $\dfrac{AC}{MB} = \dfrac{CN}{BA}$ mà $AC = BA = BC$ nên $\dfrac{BC}{MB} = \dfrac{CN}{BC}$, hơn nữa $\widehat{MBC} = \widehat{BCN} = 120^\circ$, suy ra $\triangle MBC \backsim \triangle BCN \quad (1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/dhsp-cau10.svg' | relative_url }}" alt="Hình minh họa Câu 10">
</figure>

2) Từ (1) có: $\widehat{BMC} = \widehat{CBN}$, do đó $\widehat{BFM} = \widehat{BCM} + \widehat{FBC} = \widehat{BCM} + \widehat{CMB} = 180^\circ - \widehat{MBC} = 60^\circ$.
Mặt khác $\widehat{BEM} = \widehat{BCA} = 60^\circ$, do đó $\widehat{BEM} = \widehat{BFM} \Rightarrow BMEF$ là tứ giác nội tiếp.

3) Gọi $I$ là giao điểm của $BC$ và $EF$, ta có $\widehat{IBF} = \widehat{CBN} = \widehat{BMC} = \widehat{BEF} \Rightarrow \triangle IBF \backsim \triangle IEB \Rightarrow \dfrac{IB}{IE} = \dfrac{IF}{IB} \Rightarrow IB^2 = IE \cdot IF$.
Tương tự $CNEF$ là tứ giác nội tiếp và $\triangle ICE \backsim \triangle IFC$ nên $IC^2 = IE \cdot IF$. Từ đó $IB = IC$. Vậy đường thẳng $EF$ luôn đi qua điểm $I$ cố định là trung điểm của $BC$.

---

### Thông báo về cuộc thi giải toán bằng máy tính bỏ túi

Cuộc thi dự định sẽ tổng kết vào tháng 5.2005. Do thời gian này nhiều bạn còn bận ôn thi cuối năm nên chưa tham gia được. Cuộc thi được gia hạn nhận bài giải thêm 1 tháng so với trước đây. Các bạn hãy đón đọc đáp án của đợt 3.2005 và kết quả các bạn đoạt giải năm học 2004–2005 trên số 336 ra tháng 6.2005.

Cảm ơn các bạn. — **THTT**
