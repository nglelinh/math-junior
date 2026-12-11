---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 351)"
slug: "10-giai-bai-ky-truoc-351"
section: "Giải bài kì trước"
author: "THTT"
issue: 355
month: "01"
year: 2007
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/355/10-giai-bai-ky-truoc-351/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/351 (Lớp 6)

*Xét tích gồm $11$ thừa số*

$$T = (5a + 2006b)(6a + 2005b)(7a + 2004b) \dots (15a + 1996b)$$

*với $a, b$ là các số nguyên. Chứng minh rằng nếu $T$ chia hết cho $2011$ thì $T$ cũng chia hết cho $2011^{11}$.*

**Lời giải** *(Theo bạn Nguyễn Bảo Trang, 6C, THCS Lập Thạch, Vĩnh Phúc).* Các thừa số của $T$ đều có dạng

$$na + (2011 - n)b = 2011b + n(a - b) \quad \text{với } n = 5, 6, \dots, 15. \qquad (*)$$

Nếu $T$ chia hết cho số nguyên tố $2011$ thì tồn tại ít nhất một thừa số của $T$ chia hết cho $2011$, đó là $ma + (2011 - m)b = 2011b + m(a - b)$ với $m$ thỏa mãn $5 \le m \le 15$.

Từ đó suy ra $m(a - b)$ chia hết cho $2011$ mà $5 \le m \le 15$ nên $a - b$ chia hết cho $2011$. Suy ra các số $n(a - b)$, ứng với $n = 5, 6, \dots, 15$ đều chia hết cho $2011$, do đó theo $(*)$ tất cả $11$ thừa số của $T$ đều chia hết cho $2011$.

Vậy nếu $T$ chia hết cho $2011$ thì $T$ cũng chia hết cho $2011^{11}$. $\square$

**Nhận xét.** 1) Từ khẳng định "tồn tại một thừa số của $T$ chia hết cho $2011$" không thể "giả sử đó là một số cụ thể" được, nhiều bạn cho $m = 5$ là sai. 2) Ngoài bạn Trang, có nhiều bạn giải đúng đến từ Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh và Khánh Hòa.

*VIỆT HẢI*

### Bài T2/351 (Lớp 7)

*Tính tổng gồm $2006$ số hạng*

$$S = \frac{3^3 + 1^3}{2^3 - 1^3} + \frac{5^3 + 2^3}{3^3 - 2^3} + \frac{7^3 + 3^3}{4^3 - 3^3} + \dots + \frac{4013^3 + 2006^3}{2007^3 - 2006^3}.$$

**Lời giải.** Trước hết ta tính biểu thức dạng tổng quát với $a \in \mathbb{N}$:

$$\frac{(2a + 1)^3 + a^3}{(a + 1)^3 - a^3} = \frac{(3a + 1)(3a^2 + 3a + 1)}{3a^2 + 3a + 1} = 3a + 1.$$

Lần lượt thay $a$ từ $1$ đến $2006$ ta được

$$S = 3(1 + 2 + \dots + 2006) + 2006 = 3 \cdot 2007 \cdot 1003 + 2006 = 6041069. \quad \square$$

**Nhận xét.** 1) Nhiều bạn tham gia giải bài và đều cho đáp số đúng. Bạn *Nguyễn Bảo Nhi* (lớp 6/5, THCS Nguyễn Văn Trỗi, Cam Ranh, Khánh Hòa) nêu được kết quả tổng quát $T = \dfrac{3^3+1^3}{2^3-1^3} + \dots + \dfrac{(2n+1)^3+n^3}{(n+1)^3-n^3} = \dfrac{n(3n+5)}{2}$ ($n \in \mathbb{N}^*$). 2) Nhiều bạn ở Yên Bái, Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi và Quảng Bình có lời giải tốt.

*NGUYỄN XUÂN BÌNH*

### Bài T3/351

*Tìm số nguyên tố $p$ sao cho $2005^{2005} - p^{2006}$ chia hết cho $2005 + p$.*

**Lời giải.** Ta có

$$2005^{2005} - p^{2006} = (2005^{2005} + p^{2005}) - (p^{2005} + p^{2006}). \qquad (1)$$

Vì $2005^{2005} + p^{2005} = (2005 + p)(2005^{2004} - p \cdot 2005^{2003} + p^2 \cdot 2005^{2002} - \dots + p^{2004})$ chia hết cho $2005 + p$ nên từ (1), ta có

$$(2005^{2005} - p^{2006}) \mathbin{\vdots} (2005 + p) \Leftrightarrow (p^{2005} + p^{2006}) \mathbin{\vdots} (2005 + p) \Leftrightarrow p^{2005}(1 + p) \mathbin{\vdots} (2005 + p). \qquad (2)$$

Ta xét hai trường hợp:

1) $p$ là ước nguyên tố của $2005$, hay $p = 5$ hoặc $p = 401$.
   - Nếu $p = 5$ thì $p^{2005}(1 + p) = 6 \cdot 5^{2005}$ không chia hết cho $4$ và do đó không chia hết cho $2005 + p = 2010$ *(bản in gốc ghi nhầm là $3000$; với $2010 = 6 \cdot 5 \cdot 67$, $6 \cdot 5^{2005}$ không chia hết cho $67$ nên cũng không chia hết cho $2010$)*.
   - Nếu $p = 401$ thì $p^{2005}(1 + p) = 402 \cdot 401^{2005}$ chia hết cho $2005 + p = 2406 = 6 \cdot 401$. Do đó $p = 401$ thỏa mãn bài toán.
2) Nếu $p \ne 5$ và $p \ne 401$ thì $(p, 5) = 1$ và $(p, 401) = 1 \Rightarrow (p^{2005}, 2005 + p) = 1$ và $1 + p < 2005 + p$ nên (2) không thể thỏa mãn.

Vậy chỉ có một số nguyên tố thỏa mãn bài toán là $p = 401$. $\square$

**Nhận xét.** 1) Từ (2) có thể lí luận theo cách khác để bỏ qua trường hợp 2 như sau: $p^{2005}(1 + p) = p^{2005}(2005 + p - 2004) \mathbin{\vdots} (2005 + p) \Leftrightarrow 2004 \cdot p^{2005} \mathbin{\vdots} (2005 + p)$. Vì $2004 < 2005 + p$ nên $p^{2005}$ và $2005 + p$ phải có ước chung khác $1$. Do đó $p$ là ước của $2005$. 2) Lưu ý $2005 + p$ không phải là một số nguyên tố nên không thể suy ra $p^{2005}$ hoặc $p + 1$ chia hết cho $2005 + p$. 3) Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Phòng, Thanh Hóa và Nghệ An có lời giải tốt.

*NGUYỄN ANH DŨNG*

### Bài T4/351

*Giải hệ phương trình*

$$\begin{cases} x + y + z + t = 12 \\ x^2 + y^2 + z^2 + t^2 = 50 \\ x^3 + y^3 + z^3 + t^3 = 252 \\ x^2t^2 + y^2z^2 = 2xyzt. \end{cases}$$

**Lời giải** *(Theo đa số các bạn).* Viết lại hệ đã cho dưới dạng

$$\begin{cases} x + t + y + z = 12 \\ (x + t)^2 + (y + z)^2 - 2xt - 2yz = 50 \\ (x + t)[(x + t)^2 - 3xt] + (y + z)[(y + z)^2 - 3yz] = 252 \\ (xt - yz)^2 = 0 \qquad (*). \end{cases}$$

Từ $(*)$ có $xt = yz$. Đặt $x + t = a$, $y + z = b$, $xt = yz = c$. Khi đó ta có hệ

$$\begin{cases} a + b = 12 \\ a^2 + b^2 - 4c = 50 \\ a(a^2 - 3c) + b(b^2 - 3c) = 252 \end{cases} \Leftrightarrow \begin{cases} a + b = 12 \\ (a + b)^2 - 2ab - 4c = 50 \\ a^3 + b^3 - 3c(a + b) = 252 \end{cases}$$

$$\Leftrightarrow \begin{cases} a + b = 12 \\ ab + 2c = 47 \\ (a + b)[(a + b)^2 - 3ab] - 36c = 252 \end{cases} \Leftrightarrow \begin{cases} a + b = 12 \\ ab + 2c = 47 \\ ab + c = 41 \end{cases} \Leftrightarrow \begin{cases} a = 5 \\ b = 7 \\ c = 6 \end{cases} \text{ hoặc } \begin{cases} a = 7 \\ b = 5 \\ c = 6. \end{cases}$$

Vậy ta có các hệ:

$$\begin{cases} x + t = 5 \\ y + z = 7 \\ xt = yz = 6 \end{cases}, \qquad \begin{cases} x + t = 7 \\ y + z = 5 \\ xt = yz = 6. \end{cases}$$

Giải hai hệ trên ta được các nghiệm của hệ đã cho là: $(2, 1, 6, 3)$, $(2, 6, 1, 3)$, $(3, 1, 6, 2)$, $(3, 6, 1, 2)$, $(1, 2, 3, 6)$, $(1, 3, 2, 6)$, $(6, 2, 3, 1)$, $(6, 3, 2, 1)$. $\square$

**Nhận xét.** Ngoài cách giải trên, sử dụng tính chất của các tỉ số bằng nhau, một số bạn cũng cho kết quả tương tự. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Thái Bình, Hà Nội, Nghệ An và Hà Tĩnh.

*TRẦN HỮU NAM*

### Bài T5/351

*Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{ab + bc + ca}{a^2 + b^2 + c^2} + \frac{(a + b + c)^3}{abc}$$

*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.** Nhận thấy với $x, y, z$ là các số thực dương, ta có:

i) $(x - y)^2 \ge 0 \Leftrightarrow x^2 + y^2 \ge 2xy \Leftrightarrow \dfrac{x}{y} + \dfrac{y}{x} \ge 2 \qquad (1)$

ii) $\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)(x + y + z) = 3 + \left(\dfrac{x}{y} + \dfrac{y}{x}\right) + \left(\dfrac{x}{z} + \dfrac{z}{x}\right) + \left(\dfrac{y}{z} + \dfrac{z}{y}\right) \ge 9 \Leftrightarrow \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge \dfrac{9}{x + y + z} \qquad (2)$

iii) $(x - y)^2 + (y - z)^2 + (z - x)^2 \ge 0 \Leftrightarrow x^2 + y^2 + z^2 \ge xy + yz + zx \qquad (3)$

Dấu bằng xảy ra ở (1), (2), (3) khi và chỉ khi $x = y = z$.

Áp dụng các BĐT (1), (2), (3) vào bài toán, ta có

$$P = \frac{ab + bc + ca}{a^2 + b^2 + c^2} + (a + b + c)^2\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right)$$

$$\ge \frac{ab + bc + ca}{a^2 + b^2 + c^2} + (a^2 + b^2 + c^2) \cdot \frac{9}{ab + bc + ca} + 18$$

$$= \left(\frac{ab + bc + ca}{a^2 + b^2 + c^2} + \frac{a^2 + b^2 + c^2}{ab + bc + ca}\right) + \frac{8(a^2 + b^2 + c^2)}{ab + bc + ca} + 18 \ge 2 + 8 + 18 = 28.$$

$$P = 28 \Leftrightarrow \begin{cases} a^2 + b^2 + c^2 = ab + bc + ca \\ ab = bc = ca \end{cases} \Leftrightarrow a = b = c.$$

Vậy giá trị nhỏ nhất của $P$ bằng $28$, đạt được khi và chỉ khi $a = b = c$. $\square$

**Nhận xét.** Một số bạn đưa ra nhận xét sai từ $a^2 + b^2 + c^2 \ge ab + bc + ca$ dẫn đến $\dfrac{ab + bc + ca}{a^2 + b^2 + c^2} \ge 1$ (!). Nhiều bạn ở Hà Nội, Hà Tây, Vĩnh Phúc, Nam Định, Thanh Hóa, Nghệ An và Kiên Giang có lời giải tốt.

*PHẠM THỊ BẠCH NGỌC*

### Bài T6/351

*Cho tam giác $ABC$ không tù có các đường cao $AA_1, BB_1, CC_1$ và trực tâm $H$. Chứng minh rằng*

$$HA^2 + HA_1^2 + HB^2 + HB_1^2 + HC^2 + HC_1^2 \ge \frac{5}{2}(HA \cdot HA_1 + HB \cdot HB_1 + HC \cdot HC_1). \qquad (1)$$

**Lời giải.** *(Các bạn tự vẽ hình).*

1) Nếu tam giác $ABC$ vuông, chẳng hạn tại $A$, ta có $A \equiv H \equiv B_1 \equiv C_1$ và (1) trở thành $AA_1^2 + AB^2 + AC^2 \ge 0$, điều này luôn đúng.
2) Trường hợp tam giác $ABC$ nhọn. Ta có $2(HA - 2HA_1)^2 \ge 0$ nên

$$2(HA^2 + 4HA_1^2) \ge 8HA \cdot HA_1. \qquad (2)$$

Mặt khác $\triangle BA_1H \sim \triangle AA_1C$ nên $HA_1 \cdot AA_1 = A_1B \cdot A_1C$. Do đó

$$HB^2 + HC^2 = (A_1B^2 + A_1C^2) + 2HA_1^2 \ge 2A_1B \cdot A_1C + 2HA_1^2 = 2HA_1 \cdot AA_1 + 2HA_1^2 = 4HA_1^2 + 2HA \cdot HA_1.$$

Vậy

$$HB^2 + HC^2 \ge 4HA_1^2 + 2HA \cdot HA_1. \qquad (3)$$

Cộng từng vế của (2) và (3) thu được

$$2HA^2 + HB^2 + HC^2 + 4HA_1^2 \ge 10HA \cdot HA_1. \qquad (4)$$

Tương tự:

$$2HB^2 + HC^2 + HA^2 + 4HB_1^2 \ge 10HB \cdot HB_1, \qquad (5)$$

$$2HC^2 + HA^2 + HB^2 + 4HC_1^2 \ge 10HC \cdot HC_1. \qquad (6)$$

Cộng từng vế của (4), (5) và (6) ta được

$$4(HA^2 + HB^2 + HC^2 + HA_1^2 + HB_1^2 + HC_1^2) \ge 10(HA \cdot HA_1 + HB \cdot HB_1 + HC \cdot HC_1).$$

Từ đó suy ra BĐT (1). Đẳng thức xảy ra khi và chỉ khi $H$ vừa là trực tâm vừa là trọng tâm của tam giác $ABC$, tức là tam giác $ABC$ đều. $\square$

**Nhận xét.** Các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Nam Định và TP. Hồ Chí Minh.

*VŨ KIM THỦY*

### Bài T7/351

*Cho năm điểm $A, B, C, D$ và $E$ cùng nằm trên một đường tròn. Gọi $M, N, P$ và $Q$ lần lượt là hình chiếu vuông góc của $E$ xuống các đường thẳng $AB, BC, CD$ và $DA$. Chứng minh rằng hình chiếu vuông góc của $E$ xuống các đường thẳng $MN, NP, PQ$ và $QM$ cùng nằm trên một đường thẳng.*

**Lời giải.** Trước tiên chúng ta nêu một kết quả quen thuộc sau: *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và $E$ là một điểm bất kì trên đường tròn đó. Khi đó chân các đường vuông góc kẻ từ $E$ lên ba đường thẳng $BC, CA, AB$ thẳng hàng (đường thẳng Simson ứng với điểm $E$ của tam giác $ABC$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/giai-351-t7.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/351 — đường thẳng Simson của năm điểm trên đường tròn">
  <figcaption>Hình vẽ Bài T7/351</figcaption>
</figure>

Trở lại bài toán: Gọi $I, J, R, S, T$ và $U$ lần lượt là hình chiếu vuông góc của $E$ xuống các đường thẳng $AC, BD, MN, NP, PQ$ và $QM$.

Theo kết quả trên ta thấy $M, N, I$ thẳng hàng (đường thẳng Simson ứng với điểm $E$ của tam giác $ABC$); do đó $R$ thuộc đường thẳng $MI$; $N, P, J$ thẳng hàng (đường thẳng Simson ứng với điểm $E$ của tam giác $BCD$), do đó $S$ thuộc đường thẳng $NP$.

Mặt khác ta thấy $M, I, Q, E$ cùng nằm trên đường tròn đường kính $AE$, nên từ kết quả trên ta có $R, U, T$ thẳng hàng (đường thẳng Simson ứng với điểm $E$ của tam giác $MIQ$) *(1)*.

Lại có $I, N, P, E$ cùng nằm trên đường tròn đường kính $CE$, nên $R, S, T$ thẳng hàng (đường thẳng Simson ứng với điểm $E$ của tam giác $NPI$) *(2)*.

Từ (1), (2) suy ra $R, S, T, U$ thẳng hàng. $\square$

**Nhận xét.** 1) Bài toán có thể mở rộng cho $n$ điểm cùng nằm trên một đường tròn. 2) Các bạn có lời giải tốt hơn cả đến từ Hà Nội, Hưng Yên, Nghệ An, Phú Yên và Cần Thơ.

*HỒ QUANG VINH*

### Bài T8/351

*Chứng minh rằng $(2n + 1)^{n+1} \le (2n + 1)!! \pi^n$ với mọi $n \in \mathbb{N}$, trong đó $(2n + 1)!!$ là tích các số nguyên dương lẻ từ $1$ đến $2n + 1$.*

**Lời giải** *(Dựa trên lời giải của bạn Bùi Trần Minh Thành, 10T, THPT chuyên Rạch Giá, Kiên Giang).* Trước hết ta chứng minh

$$\left(1 + \frac{2}{2n + 1}\right)^{n+1} < \pi. \qquad (1)$$

Xét dãy $b_n = \left(1 + \dfrac{1}{n}\right)^{n+1}$. Ta có

$$\frac{b_n}{b_{n-1}} = \left(1 - \frac{1}{n^2}\right)^n \left(1 + \frac{1}{n}\right). \qquad (2)$$

Theo bất đẳng thức Bernoulli $\left(1 + \dfrac{1}{n^2}\right)^n > 1 + \dfrac{1}{n}$ *(3)*.

Do đó từ (2) và (3) suy ra $\dfrac{b_n}{b_{n-1}} < \left(1 - \dfrac{1}{n^4}\right)^n < 1$. Vậy $(b_n)$ là dãy giảm.

Do đó $\left(1 + \dfrac{1}{n}\right)^{n+1} \le b_4 = \dfrac{5^5}{4^5} < 3{,}06 < \pi$, với $n \ge 4$.

Vậy $\left(1 + \dfrac{2}{2n + 1}\right)^{n+1} < \left(1 + \dfrac{1}{n}\right)^{n+1} < \pi, \forall n \ge 4$.

Với $n = 1, 2, 3$, thử trực tiếp có (1) thỏa mãn.

Trở lại bài toán. Ta chứng minh bằng quy nạp. Với $n = 1$ ta có $3^2 < 3!! \pi^1$ *(bản in gốc ghi $3^3 < 3!! \pi^3$)* luôn đúng. Giả sử bất đẳng thức đúng với $n$, tức là

$$(2n + 1)^{n+1} \le (2n + 1)!! \pi^n. \qquad (4)$$

Theo (1) ta có $\pi > \left(\dfrac{2n + 3}{2n + 1}\right)^{n+1}$, hay

$$\pi (2n + 1)^{n+1} > (2n + 3)^{n+1}. \qquad (5)$$

Vậy áp dụng giả thiết quy nạp và (5) ta có

$$(2n + 3)!! \pi^{n+1} = (2n + 1)!! \pi^n \cdot (2n + 3)\pi \ge (2n + 1)^{n+1}\pi(2n + 3) > (2n + 3)^{n+2}.$$

Vậy bất đẳng thức đúng với $n + 1$. $\square$

**Nhận xét.** Bất đẳng thức (1) (bước then chốt để chứng minh bài toán) có thể giải bằng nhiều cách; đa số các bạn sử dụng phương pháp đạo hàm. Nhiều bạn ở Kiên Giang, Vĩnh Phúc, Bắc Giang, Đắk Lắk, Hà Tĩnh, Hòa Bình và Nghệ An có lời giải tốt.

*ĐẶNG HÙNG THẮNG*

### Bài T9/351

*Giải phương trình $x^3 - 3x = \sqrt{x + 2}$ $(1)$.*

**Lời giải.** Nếu $x < -2$ thì PT (1) không xác định. Để ý với $x > 2$ ta có

$$x^3 - 3x = x + x(x^2 - 4) > x > \sqrt{2x} > \sqrt{x + 2}.$$

Vậy để giải PT (1) ta chỉ cần xét với $-2 \le x \le 2$. Đặt $x = 2\cos\alpha$, $0 \le \alpha \le \pi$. Khi đó $x^3 - 3x = 2(4\cos^3\alpha - 3\cos\alpha) = 2\cos 3\alpha$, $\sqrt{x + 2} = \sqrt{2\cos\alpha + 2} = \sqrt{4\cos^2\dfrac{\alpha}{2}} = 2\cos\dfrac{\alpha}{2}$.

Do đó phương trình (1) tương đương với phương trình

$$\cos 3\alpha = \cos\frac{\alpha}{2} \Leftrightarrow 3\alpha = \pm \frac{\alpha}{2} + 2k\pi \quad (k \in \mathbb{Z}).$$

1) $3\alpha = \dfrac{\alpha}{2} + 2k\pi \Leftrightarrow \alpha = \dfrac{4k\pi}{5}$ ($k \in \mathbb{Z}$). Kết hợp với $0 \le \alpha \le \pi$, ta suy ra $k \in \{0; 1\}$.
2) $3\alpha = -\dfrac{\alpha}{2} + 2k\pi \Leftrightarrow \alpha = \dfrac{4k\pi}{7}$ ($k \in \mathbb{Z}$). Kết hợp với $0 < \alpha \le \pi$ ($\alpha = 0$ đã được tính ở trên), ta suy ra $k = 1$.

Vậy phương trình (1) có ba nghiệm $x = 2$, $x = 2\cos\dfrac{4\pi}{7}$, $x = 2\cos\dfrac{4\pi}{5}$. $\square$

**Nhận xét.** Đây là bài toán đại số giải bằng phương pháp lượng giác, bài toán này không khó nhưng hơn một nửa số lời giải gửi tới tòa soạn bị sai (lí luận sai và thiếu nghiệm). Nhiều bạn ở Hà Nội, Hải Dương, Hải Phòng, Thanh Hóa, Hà Tĩnh, Quảng Trị, Đắk Lắk, Đồng Tháp, Bình Định, Kiên Giang và An Giang có lời giải tốt.

*NGUYỄN MINH ĐỨC*

### Bài T10/351

*Cho hàm số $f(x)$ liên tục trên $[0; 1]$ thỏa mãn $f(0) = 0; f(1) = 1$; $6f\left(\dfrac{2x + y}{3}\right) = 5f(x) + f(y)$ với $x \ge y$; $x, y \in [0; 1]$. Hãy tính $f\left(\dfrac{8}{23}\right)$.*

**Lời giải** *(Theo bạn Trần Văn Thăng, 11A1, THPT Lý Thái Tổ, Từ Sơn, Bắc Ninh và đa số các bạn).* Ta có

$$6f\left(\frac{8}{23}\right) = 6f\left[\frac{1}{3}\left(2 \cdot \frac{12}{23} + 0\right)\right] = 5f\left(\frac{12}{23}\right) + f(0) = 5f\left(\frac{12}{23}\right) \qquad (1)$$

và

$$6f\left(\frac{12}{23}\right) = 6f\left[\frac{1}{3}\left(2 \cdot \frac{18}{23} + 0\right)\right] = 5f\left(\frac{18}{23}\right) + f(0) = 5f\left(\frac{18}{23}\right). \qquad (2)$$

Mặt khác, từ giả thiết ta lại có

$$6f\left(\frac{18}{23}\right) = 6f\left[\frac{1}{3}\left(2 \cdot \frac{23}{23} + \frac{8}{23}\right)\right] = 5f(1) + f\left(\frac{8}{23}\right) = 5 + f\left(\frac{8}{23}\right). \qquad (3)$$

Từ (1), (2) và (3), ta thu được

$$6f\left(\frac{8}{23}\right) = \frac{25}{36}\left[5 + f\left(\frac{8}{23}\right)\right].$$

Từ đây suy ra $f\left(\dfrac{8}{23}\right) = \dfrac{125}{191}$. $\square$

**Nhận xét.** Giả thiết về tính liên tục trong bài ra không được sử dụng đến. Bài toán trên là trường hợp riêng của bài toán tổng quát: *Cho $m, n$ là các số tự nhiên, $\alpha \in [0; 1]$ và cho hàm số $f(x)$ xác định trên $[0; 1]$ thỏa mãn $f(0) = 0; f(1) = 1; f\left(\dfrac{mx + ny}{m + n}\right) = \alpha f(x) + (1 - \alpha)f(y)$ với $x \ge y; x, y \in [0; 1]$. Chứng minh đẳng thức $f\left(\dfrac{m^3}{(m + n)^3 - nm^2}\right) = \dfrac{\alpha^3}{1 - \alpha^2 + \alpha^3}$.* Ngoài bạn Thăng, các bạn ở Hà Nội, Thanh Hóa, Nghệ An, Bình Định và Kiên Giang có lời giải tốt.

*NGUYỄN VĂN MẬU*

### Bài T11/351

*Tính các góc của tam giác $ABC$, biết rằng $\dfrac{h_a}{m_b} + \dfrac{h_b}{m_a} = \dfrac{4}{\sqrt{3}}$, trong đó $m_a, m_b$ theo thứ tự là độ dài các đường trung tuyến; $h_a, h_b$ theo thứ tự là độ dài các đường cao thuộc các đỉnh $A, B$ của tam giác $ABC$.*

**Lời giải** *(Theo bạn Nguyễn Thị Cẩm Hằng, 11T, THPT chuyên Hà Tĩnh).* Gọi $AA', BB'$ theo thứ tự là trung tuyến xuất phát từ $A, B$ của $\triangle ABC$; $G$ là trọng tâm $\triangle ABC$. Đặt $\alpha = \widehat{A'AC}$; $\beta = \widehat{B'BC}$. Gọi $H, K$ thứ tự là hình chiếu của $A, B'$ trên $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/giai-351-t11.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T11/351 — tam giác ABC với trung tuyến AA', BB'">
  <figcaption>Hình vẽ Bài T11/351</figcaption>
</figure>

Ta có $\dfrac{h_a}{m_b} = \dfrac{AH}{BB'} = \dfrac{2B'K}{BB'} = 2\sin\beta$. Tương tự $\dfrac{h_b}{m_a} = 2\sin\alpha$. Từ đó và giả thiết $\dfrac{h_a}{m_b} + \dfrac{h_b}{m_a} = \dfrac{4}{\sqrt{3}}$, ta có

$$\sin\alpha + \sin\beta = \frac{2}{\sqrt{3}}. \qquad (1)$$

Mặt khác, áp dụng định lí sin cho các tam giác $AGB', BGA'$, ta có

$$\frac{\sin\alpha}{\sin(\beta + C)} \cdot \frac{\sin\beta}{\sin(\alpha + C)} = \frac{GB'}{GA} \cdot \frac{GA'}{GB} = \frac{GA'}{GA} \cdot \frac{GB'}{GB} = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}.$$

$$\Rightarrow 8\sin\alpha\sin\beta = 2\sin(\alpha + C)\sin(\beta + C)$$

$$\Rightarrow 4(\cos(\alpha - \beta) - \cos(\alpha + \beta)) = \cos(\alpha - \beta) - \cos(2C + \alpha + \beta)$$

$$\Rightarrow 3\cos(\alpha - \beta) - 4\cos(\alpha + \beta) \le 1$$

$$\Rightarrow 3\left(2\cos^2\frac{\alpha - \beta}{2} - 1\right) - 4\left(1 - 2\sin^2\frac{\alpha + \beta}{2}\right) \le 1$$

$$\Rightarrow 4\sin^2\frac{\alpha + \beta}{2} + 3\cos^2\frac{\alpha - \beta}{2} \le 4 \Rightarrow 4\sqrt{3}\sin\frac{\alpha + \beta}{2}\cos\frac{\alpha - \beta}{2} \le 4 \quad (\text{BĐT Cauchy})$$

$$\Rightarrow \sin\alpha + \sin\beta \le \frac{2}{\sqrt{3}}. \qquad (2)$$

Đẳng thức xảy ra ở (2) (do (1)) nên

$$\begin{cases} \cos(2C + \alpha + \beta) = -1 & (3) \\ 2\sin\dfrac{\alpha + \beta}{2} = \sqrt{3}\cos\dfrac{\alpha - \beta}{2} & (4) \end{cases}$$

Từ (3) suy ra $2C + \alpha + \beta = \pi$ *(5)*. Từ (4) suy ra

$$4\sin^2\frac{\alpha + \beta}{2} = 2\sqrt{3}\sin\frac{\alpha + \beta}{2}\cos\frac{\alpha - \beta}{2} \Rightarrow 2(1 - \cos(\alpha + \beta)) = \sqrt{3}(\sin\alpha + \sin\beta) = 2$$

$$\Rightarrow \cos(\alpha + \beta) = 0 \Rightarrow \alpha + \beta = \frac{\pi}{2} \Rightarrow C = \frac{\pi}{4} \quad (\text{theo (5)}).$$

Chú ý rằng $\widehat{AB'G} + \widehat{BA'G} = \beta + C + \alpha + C = 2C + \alpha + \beta = \pi$ (theo (5)), nên tứ giác $A'GB'C$ nội tiếp

$$\Rightarrow AG \cdot AA' = AB' \cdot AC \Rightarrow \frac{2}{3}m_a^2 = \frac{1}{2}b^2 \Rightarrow 4m_a^2 = 3b^2 \Rightarrow 2(b^2 + c^2) - a^2 = 3b^2$$

$$\Rightarrow a^2 + b^2 = 2c^2 \Rightarrow \sin^2 A + \sin^2 B = 2\sin^2 C = 1 \quad \left(\text{vì } C = \frac{\pi}{4}\right)$$

$$\Rightarrow \frac{1 - \cos 2A}{2} + \frac{1 - \cos 2B}{2} = 1 \Rightarrow \cos 2A + \cos 2B = 0 \Rightarrow \cos(A + B)\cos(A - B) = 0.$$

Vì $A + B = \dfrac{3\pi}{4}$ nên $\cos(A - B) = 0 \Rightarrow A - B = \pm \dfrac{\pi}{2}$. Do đó $A = \dfrac{5\pi}{8}, B = \dfrac{\pi}{8}, C = \dfrac{\pi}{4}$ hoặc $A = \dfrac{\pi}{8}, B = \dfrac{5\pi}{8}, C = \dfrac{\pi}{4}$ *(bản in gốc ghi nhầm $B = \dfrac{3\pi}{8}$ ở bộ thứ hai)*. $\square$

**Nhận xét.** Đây là bài toán khó, chỉ có 5 bạn có kết quả đúng (gồm bạn Hằng và các bạn ở Hà Tĩnh, Nam Định, Hà Nội).

*NGUYỄN MINH HÀ*

### Bài T12/351

*Cho tứ diện gần đều $ABCD$ ($AB = CD, AC = BD, BC = AD$). Gọi $V, R, r$ theo thứ tự là thể tích, bán kính mặt cầu ngoại tiếp, bán kính mặt cầu nội tiếp tứ diện đó. Chứng minh rằng*

$$\frac{243V^2}{512R^6} \le \cos A \cos B \cos C \le \frac{9}{8}\left(\frac{r}{R}\right)^2 \qquad (*)$$

*trong đó $A, B, C$ là ba góc trong của tam giác $ABC$. Dấu bằng ở các bất đẳng thức trên xảy ra khi nào?*

**Lời giải.** Đặt $BC = DA = a, CA = DB = b, AB = DC = c$. Dựng hình hộp $AB'CD'.C'DA'B$ ngoại tiếp tứ diện $ABCD$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/giai-351-t12.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/351 — tứ diện gần đều ABCD ngoại tiếp bởi hình hộp chữ nhật">
  <figcaption>Hình vẽ Bài T12/351</figcaption>
</figure>

Dễ thấy rằng nó là một *hình hộp chữ nhật* có các kích thước $D'A = x, D'B = y, D'C = z$ được tính theo $a, b$ và $c$ bởi các phương trình: $y^2 + z^2 = a^2$, $z^2 + x^2 = b^2$, $x^2 + y^2 = c^2$. Từ đó suy ra

$$V = \frac{\sqrt{2}}{12}\sqrt{(b^2 + c^2 - a^2)(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)}.$$

Sau đó, áp dụng định lí cosin vào tam giác $ABC$ thì được

$$V = \frac{1}{3}abc\sqrt{\cos A \cos B \cos C}. \qquad (1)$$

Ngoài ra, vì mặt cầu $\mathscr{C}(O; R)$ ngoại tiếp tứ diện gần đều $ABCD$ cũng là mặt cầu ngoại tiếp hình hộp chữ nhật nói trên (có các đường kính là các đường chéo $AA', BB', CC'$ và $DD'$ của hình hộp này) nên cũng dễ dàng suy ra

$$8R^2 = a^2 + b^2 + c^2. \qquad (2)$$

Từ (2) và áp dụng BĐT giữa trung bình cộng và trung bình nhân của ba số dương $a^2, b^2, c^2$ ta thu được

$$512R^6 = (a^2 + b^2 + c^2)^3 \ge 27a^2b^2c^2 \implies a^2b^2c^2 \le \frac{512}{27}R^6. \qquad (3)$$

Lại từ (1) ta được $\cos A \cos B \cos C = \dfrac{9V^2}{a^2b^2c^2}$ *(4)*. Từ (3) và (4) ta thu được BĐT bên trái của $(*)$:

$$\frac{243V^2}{512R^6} \le \cos A \cos B \cos C. \qquad (5)$$

Dấu "$=$" xảy ra ở (5) khi và chỉ khi dấu "$=$" xảy ra ở (3), tức là khi và chỉ khi $a = b = c$.

Sau cùng, ta chứng minh BĐT ở bên phải của BĐT kép $(*)$. Gọi $\rho, s, h$ và $S$ theo thứ tự là bán kính đường tròn ngoại tiếp mỗi mặt, diện tích mỗi mặt, chiều cao và diện tích toàn phần của hình tứ diện gần đều $ABCD$, thế thì ta có

$$\begin{cases} \rho^2 = R^2 - r^2 & (6) \\ \rho = \dfrac{abc}{4s} = \dfrac{abc}{S}, \text{ hay } S = \dfrac{abc}{\rho} & (7) \\ V = \dfrac{1}{3}Sr = \dfrac{1}{3}sh. & (8) \end{cases}$$

Từ (8) có $h = 4r$, hơn nữa $R + r \ge h$, suy ra $R \ge 3r$ *(9)*. Từ (4), (6), (7), (8) và BĐT (9) ta có $R^2 \ge 9r^2 \Rightarrow 9R^2 \ge 8R^2 + 9r^2 \Rightarrow 9(R^2 - r^2)r^2 \ge 8R^2r^2$ *(bản in gốc in nhầm thành $9(R^2-r^2)r^2 \ge 8R^2r^2$, thực chất là $9(R^2 - r^2) \ge 8R^2$)*, rồi từ đó suy ra

$$\cos A \cos B \cos C = \frac{9V^2}{a^2b^2c^2} = \frac{r^2}{\rho^2} = \frac{r^2}{R^2 - r^2} \le \frac{9}{8}\left(\frac{r}{R}\right)^2. \quad \square$$

**Nhận xét.** Sử dụng hình hộp ngoại tiếp tứ diện ta thiết lập dễ dàng và nhanh chóng các hệ thức hình học cần thiết. Bạn *Lý Trần Đức Anh* (11 Toán, THPT năng khiếu Trần Phú, Hải Phòng) có lời giải tốt hơn cả; ngoài ra hai bạn *Tạ Hải Yến* (Vĩnh Phúc) và *Cao Trường Quân* (Thanh Hóa) cũng có lời giải tương đối gọn gàng.

*NGUYỄN ĐĂNG PHẤT*

### Bài L1/351

*Hai vật I và II có khối lượng lần lượt $m_1$ và $m_2$ được buộc vào hai sợi dây dài bằng nhau và được treo sát bên nhau như hình vẽ. Người ta kéo vật I sang một bên tới độ cao so với vật II là $0{,}2\text{ m}$ rồi thả không vận tốc ban đầu. Sau đó vật I va chạm đàn hồi với vật II.*

*a) Hỏi sau khi va chạm lần thứ nhất, cả hai vật cùng lên đến độ cao bao nhiêu mét?*

*b) Hai vật lại chuyển động đi xuống và va chạm vào nhau lần thứ hai. Hãy mô tả điều gì xảy ra sau đó. (Coi rằng hai sợi dây có khối lượng không đáng kể).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/giai-351-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/351 — hai con lắc treo sát nhau">
  <figcaption>Hình vẽ Bài L1/351</figcaption>
</figure>

**Lời giải.** a) Sau va chạm lần thứ nhất, hai vật chuyển động ngược chiều (nếu cùng chiều thì thành va chạm mềm!). Áp dụng định luật bảo toàn động lượng và bảo toàn cơ năng ta có:

$$m_1v_1 = m_2v - m_1v, \quad \text{với } v_1 = \sqrt{2gh_1}, \; v = \sqrt{2gh}$$

hay

$$m_1\sqrt{h_1} = (m_2 - m_1)\sqrt{h} \qquad (1)$$

và

$$(m_1 + m_2)gh = m_1gh_1. \qquad (2)$$

Từ (1) và (2) tìm được $m_2 = 3m_1$ và $h = \dfrac{h_1}{4} = 0{,}05\text{ (m)}$.

b) Chọn chiều dương là chiều chuyển động của vật II. Áp dụng định luật bảo toàn động lượng (đặt $m_1 = m$ thì $m_2 = 3m$):

$$3mv_2 - mv_1' = 3mv - mv \Rightarrow 3v_2 - v_1' = 2v. \qquad (3)$$

Áp dụng định luật bảo toàn cơ năng:

$$\frac{1}{2} \cdot 3mv_2^2 + \frac{1}{2}mv_1'^2 = \frac{1}{2}(3m + m)v^2 \Rightarrow 3v_2^2 + v_1'^2 = 4v^2. \qquad (4)$$

Từ (3) và (4) rút ra $v_2(v_2 - v) = 0$ *(tạp chí in $v_2(v_2 - v_1) = 0$)*. Có hai trường hợp: $v_2 = v$ (vô lí) hay $v_2 = 0$: Vật II đứng yên, và do đó vật I lại lên đến độ cao ban đầu ($h = 0{,}2\text{ m}$). $\square$

**Nhận xét.** Các bạn có lời giải tốt đến từ Sơn La, Bắc Giang, Hà Nội và Bình Định.

*MAI ANH*

### Bài L2/351

*Cho mạch điện như hình vẽ: $R_1 = R; R_2 = 2R; R_3 = 3R; R_4 = 4R; R_5 = 5R; R_A = R$. Hiệu điện thế $U_0$ không đổi. Biết rằng khi khóa $K$ ngắt thì số chỉ của ampe kế là $I$; khi khóa $K$ đóng thì số chỉ của ampe kế là $I'$. Xác định tỉ số $\dfrac{I}{I'}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/giai-351-l2-de.svg' | relative_url }}" alt="Mạch điện đề Bài L2/351">
  <figcaption>Mạch điện Bài L2/351</figcaption>
</figure>

**Lời giải.**

- **Khi khóa $K$ ngắt:** Giả sử dòng điện có chiều như hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/giai-351-l2-h1.svg' | relative_url }}" alt="Hình 1 — Mạch điện Bài L2/351 khi khóa K ngắt">
  <figcaption>Hình 1</figcaption>
</figure>

Chọn điện thế tại nút $D$ bằng $0\text{ (V)}$. Ta có

$$I = I_1 - I_2 \Rightarrow \frac{V_M - V_N}{R_A} = \frac{V_C - V_M}{R_1} - \frac{V_M}{R_2} \Rightarrow 5V_M - 2V_N = 2V_C \qquad (1)$$

$$I = I_4 - I_3 \Rightarrow \frac{V_M - V_N}{R_A} = \frac{V_N}{R_4} - \frac{V_C - V_N}{R_3} \Rightarrow -12V_M + 19V_N = 4V_C. \qquad (2)$$

Từ (1) và (2) suy ra $V_M = \dfrac{46}{71}V_C$; $V_N = \dfrac{44}{71}V_C$. Dễ dàng tìm được

$$I = \frac{2V_C}{71R}, \qquad I_1 = \frac{25V_C}{71R}, \qquad I_3 = \frac{9V_C}{71R}. \qquad (3)$$

Mặt khác $U_0 = I_5R_5 + V_C = (I_1 + I_3)R_5 + V_C$, suy ra

$$U_0 = \frac{241}{71}V_C. \qquad (4)$$

Từ (3) và (4) ta có

$$I = \frac{2U_0}{241R}. \qquad (5)$$

- **Khi khóa $K$ đóng:** Mạch điện có dạng như hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/giai-351-l2-h2.svg' | relative_url }}" alt="Hình 2 — Mạch điện Bài L2/351 khi khóa K đóng">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có

$$I'R_A = I'_2R_2 \Rightarrow I'_2 = \frac{I'}{2} \qquad (6)$$

$$I'R_A + (I' + I'_2)R_1 = I'_3R_3 \Rightarrow I'R_A + \frac{3}{2}I'R_1 = I'_3R_3 \implies I'_3 = \frac{5}{6}I'. \qquad (7)$$

Mặt khác $I'_5R_5 + I'_3R_3 = U_0$, hay

$$(I' + I'_2 + I'_3)R_5 + I'_3R_3 = U_0. \qquad (8)$$

Thay (6), (7) vào (8) ta có $I' = \dfrac{6U_0}{85R}$ *(9)*.

Từ (5) và (9) suy ra $\dfrac{I}{I'} = \dfrac{85}{723}$. $\square$

**Nhận xét.** Rất nhiều bạn đến từ Yên Bái, Thanh Hóa, Hà Tĩnh, Hà Nội, Thái Bình, Tiền Giang, Hà Nam, Hưng Yên, Hải Phòng, Hà Tây, Nghệ An và Vĩnh Phúc có lời giải tốt.

*NGUYỄN VĂN THUẬN*
