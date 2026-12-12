---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh lớp 10 chuyên Toán – Tin trường Đại học Sư phạm Hà Nội 2003"
slug: "06-huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-toan-tin-dhsp-ha-noi-2003"
section: "Các kì thi toán"
author: "Tòa soạn THTT"
issue: 322
month: "04"
year: 2004
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/322/06-huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-toan-tin-dhsp-ha-noi-2003/
---

*(Đề thi đã đăng trên THTT số 321, tháng 3 năm 2004)*

### VÒNG 1

**Câu 1.** Để ý rằng:
$$\sqrt[3]{2 - \sqrt{3}} = \sqrt[6]{(2 - \sqrt{3})^2} = \sqrt[6]{7 - 4\sqrt{3}},$$
$$\sqrt{2 + \sqrt{5}} = \sqrt[4]{(2 + \sqrt{5})^2} = \sqrt[4]{9 + 4\sqrt{5}},$$
suy ra $A = 1$.

**Câu 2.**
1. Ta có $P_k = k \cdot P_{k-1} = P_{k-1} + (k - 1)P_{k-1}$ nên
   $$P_1 = 1,\ P_2 = P_1 + 1\cdot P_1,\ P_3 = P_2 + 2P_2,\ \dots,\ P_{n+1} = P_n + nP_n.$$
   Cộng theo từng vế $(n + 1)$ đẳng thức trên và rút gọn ta được hệ thức cần CM.
2. Nhận xét rằng $\dfrac{k - 1}{P_k} = \dfrac{k}{P_k} - \dfrac{1}{P_k} = \dfrac{1}{P_{k-1}} - \dfrac{1}{P_k}$. Cho $k = 2, 3, \dots, n$ rồi cộng theo từng vế $(n - 1)$ đẳng thức tương ứng ta được:
   $$\frac{1}{P_2} + \frac{2}{P_3} + \dots + \frac{n - 1}{P_n} = \frac{1}{P_1} - \frac{1}{P_n} = 1 - \frac{1}{1 \cdot 2 \cdots n} < 1.$$

**Câu 3.** Giả sử $2n + 2003 = a^2$ và $3n + 2005 = b^2$ ($a, b$ nguyên dương). Khi đó $3a^2 - 2b^2 = 1999$ $(1)$. Suy ra $a$ lẻ. Đặt $a = 2a_1 + 1$ ($a_1$ nguyên), thế vào $(1)$ ta có:
$$2b^2 = 3 \cdot 4a_1(a_1 + 1) - 1996 = 3 \cdot 4a_1(a_1 + 1) - 2000 + 4.$$
Từ đó suy ra $b^2 \equiv 2 \pmod{4}$. Điều này không xảy ra dù $b$ chẵn hay lẻ. Vậy không tồn tại số nguyên dương $n$ nào thỏa mãn đề bài.

**Câu 4.** Đặt $|x - 1| = t$ ($t \ge 0$), PT đã cho trở thành:
$$(2t^2 + a + 3)(t^2 + a - 1)(t - a - 1) = 0 \qquad (1)$$
1. Với $a = -1$, PT $(1)$ có các nghiệm $t = 0$, $t = \pm\sqrt{2}$. Suy ra PT ban đầu có nghiệm $x = 1$, $x = 1 \pm \sqrt{2}$.
2. Nếu $t$ là nghiệm nào đó của $(1)$ thì do $|x - 1| = t$ nên $t \ge 0$. Nếu $t = 0$ thì PT ẩn $x$ có nghiệm duy nhất $x = 1$. Nếu $t > 0$ thì PT ẩn $x$ có một số chẵn nghiệm do $x = 1 \pm t$. Vì vậy nếu PT ẩn $x$ có đúng 3 nghiệm phân biệt thì $t = 0$ phải là một nghiệm của PT $(1)$, tức là $(a + 3)(a - 1)(-a - 1) = 0$, suy ra $a = -3$ hoặc $a = \pm 1$. Thử lại ta thấy với các giá trị này PT ẩn $x$ có đúng 3 nghiệm phân biệt.

**Câu 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/dhsp-2003-cau5-hinh-thang.svg' | relative_url }}" alt="Hình vẽ Câu 5: Hình thang ABCD">
  <figcaption>Hình vẽ Câu 5</figcaption>
</figure>

1. Có:
   $$\frac{FI}{IE} = \frac{FP}{PM} = \frac{DO}{OB} \qquad (1)$$
   $$\frac{EJ}{FJ} = \frac{EQ}{QM} = \frac{CO}{OA} \qquad (2)$$
   $$\frac{DO}{OB} = \frac{CO}{OA} \qquad (3)$$
   Từ $(1), (2), (3)$ suy ra $\dfrac{FI}{IE} = \dfrac{EJ}{FJ}$ hay $FI \cdot FJ = EI \cdot EJ$ $(4)$.

   Nếu $H$ là trung điểm của $IJ$ thì từ $(4)$ có:
   $$\left(FH - \frac{IJ}{2}\right)\left(FH + \frac{IJ}{2}\right) = \left(EH - \frac{IJ}{2}\right)\left(EH + \frac{IJ}{2}\right) \implies FH = EH.$$
2. Nếu $AB = 2CD$ thì $\dfrac{DO}{OB} = \dfrac{CO}{OA} = \dfrac{1}{2}$ nên theo $(1)$ có $\dfrac{FI}{IE} = \dfrac{1}{2}$, suy ra $EF = FI + IE = 3FI$.

   Tương tự, từ $(3), (2)$ suy ra $EF = 3EJ$. Do đó $FI = EJ = IJ = \dfrac{EF}{3}$ với $M$ là điểm bất kì nằm trong đoạn $AB$.

### VÒNG 2

**Câu 6.** Đặt $x = 2003$. Tử thức của $P$ bằng:
$$[x^2(x + 10) + 31(x + 1) - 1][x(x + 5) + 4] = (x^3 + 10x^2 + 31x + 30)(x^2 + 5x + 4).$$
Mẫu thức của biểu thức $P$ bằng:
$$(x + 1)(x + 2)(x + 3)(x + 4)(x + 5) = [(x + 2)(x + 3)(x + 5)](x^2 + 5x + 4).$$
Suy ra $P = 1$.

**Câu 7.** Vì $x_1, x_2, x_3$ khác $0$ nên $b \ne 0$. Ta có:
$$\frac{ab}{b^2} = \frac{a}{b} = \frac{1}{x_1 x_2} + \frac{1}{x_2 x_3} + \frac{1}{x_3 x_1} = \frac{1}{2}\left[\left(\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3}\right)^2 - \left(\frac{1}{x_1^2} + \frac{1}{x_2^2} + \frac{1}{x_3^2}\right)\right]$$
$$= -\frac{1}{2}\left(\frac{1}{x_1^2} + \frac{1}{x_2^2} + \frac{1}{x_3^2}\right) < 0.$$
Vậy $a \cdot b < 0$.

**Câu 8.** Không mất tính tổng quát ta có thể giả sử $x_1 = (\sqrt{2} + 1)^2 = 3 + 2\sqrt{2}$ là một nghiệm của PT $ax^2 + bx + c = 0$ $(1)$ và $x_2$ là nghiệm thứ hai của PT này. Ta có $3 + 2\sqrt{2} = \dfrac{-b + e\sqrt{\Delta}}{2a}$ với $e$ bằng $1$ hoặc $-1$. Từ đó $6a + b = e\sqrt{\Delta} - 4a\sqrt{2}$. Suy ra $\sqrt{\Delta}$ không thể là số hữu tỉ và $6a + b = 0$. Từ đó và $x_1 + x_2 = \dfrac{-b}{a}$ có $x_2 = 3 - 2\sqrt{2}$.

Vậy PT $(1)$ có 2 nghiệm $x_1, x_2$ thỏa mãn $\dfrac{c}{a} = x_1 x_2 = (3 - 2\sqrt{2})(3 + 2\sqrt{2}) = 1 \implies c = a$. Do đó PT đã cho trở thành $(x^2 - 6x + 1)^2 = 0$ có hai nghiệm kép $x_1 = 3 + 2\sqrt{2}$ và $x_2 = 3 - 2\sqrt{2}$.

**Câu 9.** Sử dụng PP hệ số bất định, tách:
$$\frac{(t - x)(t - y)}{(t - a)(t - b)(t - c)} = \frac{A}{t - a} + \frac{B}{t - b} + \frac{C}{t - c} \qquad (1)$$
khi đó $(t - x)(t - y) = A(t - b)(t - c) + B(t - a)(t - c) + C(t - a)(t - b)$.

Lần lượt cho $t = a, t = b, t = c$, suy ra:
$$A = \frac{(a - x)(a - y)}{(a - b)(a - c)},\quad B = \frac{(b - x)(b - y)}{(b - c)(b - a)},\quad C = \frac{(c - x)(c - y)}{(c - a)(c - b)}.$$
Thay vào $(1)$ được:
$$\frac{(a - x)(a - y)}{(t - a)(a - b)(a - c)} + \frac{(b - x)(b - y)}{(t - b)(b - c)(b - a)} + \frac{(c - x)(c - y)}{(t - c)(c - a)(c - b)} = \frac{(t - x)(t - y)}{(t - a)(t - b)(t - c)}.$$
Cho $t = 0$, suy ra $P = \dfrac{xy}{abc}$.

Vì $xy \le \left(\dfrac{x + y}{2}\right)^2 = \dfrac{1}{4}$ nên $P \le \dfrac{1}{4abc}$. Dấu đẳng thức xảy ra $\iff x = y = \dfrac{1}{2}$. Vậy $\max P = \dfrac{1}{4abc}$.

**Câu 10.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/dhsp-2003-cau10-duong-tron.svg' | relative_url }}" alt="Hình vẽ Câu 10: Đường tròn (O), dây AB và điểm M">
  <figcaption>Hình vẽ Câu 10</figcaption>
</figure>

1. Gọi $H$ là trung điểm đoạn $AB$, đặt $OH = x$. Ta có $OM \le OH + HM = x + \sqrt{1 - x^2}$, suy ra:
   $$OM^2 \le \left(x + \sqrt{1 - x^2}\right)^2 = 1 + 2\sqrt{x^2(1 - x^2)} \le 1 + (x^2 + 1 - x^2) = 2 \implies OM \le \sqrt{2}.$$
2. Ta thấy $OM = \sqrt{2} \iff x = \dfrac{\sqrt{2}}{2} = OH = HA$ và $H$ thuộc đoạn $OM$
   $$\iff \begin{cases} OA \perp OB \\ M \text{ đối xứng với } O \text{ qua } AB \end{cases}$$
   Dây $AB$ trương cung $1/4$ đường tròn.
