---
layout: thtt_article
title: "Đề thi tuyển sinh vào các lớp chuyên Toán - Tin Trường Đại học Sư phạm Hà Nội I (Năm học 1997–1998)"
slug: "05-de-thi-tuyen-sinh-chuyen-toan-tin-dhsp-ha-noi-i-1997-1998"
section: "Các kì thi toán"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 252
month: "06"
year: 1998
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/252/05-de-thi-tuyen-sinh-chuyen-toan-tin-dhsp-ha-noi-i-1997-1998/
---

## I. Đề thi

### Ngày thi thứ nhất *(thời gian 180')*

**Câu 1.** Chứng minh rằng với mọi $n$ nguyên dương đều có:
$$5^n(5^n + 1) - 6^n(3^n + 2^n) \vdots 91.$$

**Câu 2.** Cho $x, y$ là hai số dương thay đổi luôn thỏa mãn điều kiện $xy = 1$. Tìm giá trị lớn nhất của biểu thức:
$$A = \frac{x}{x^4 + y^2} + \frac{y}{x^2 + y^4}.$$

**Câu 3.** Giải phương trình:
$$\sqrt{x + 1} + 2(x + 1) = x - 1 + \sqrt{1 - x} + 3\sqrt{1 - x^2}.$$

**Câu 4.** Xét một hình vuông và một hình tam giác. Nếu hai hình có diện tích bằng nhau thì hình nào có chu vi lớn hơn?

**Câu 5.** Cho tam giác $ABC$ có $\widehat{A} = 45^\circ$, $BC = a$; $O$ là tâm đường tròn ngoại tiếp; $B'$ và $C'$ là chân các đường cao hạ từ $B$ và $C$ xuống các cạnh $AC$ và $AB$ tương ứng. Gọi $O'$ là điểm đối xứng của điểm $O$ qua đường thẳng $B'C'$.
1. Chứng minh rằng $A, B', O', C'$ cùng nằm trên một đường tròn.
2. Tính $B'C'$ theo $a$.

### Ngày thi thứ hai *(thời gian 180')*

**Câu 6.** Với giá trị nào của tham số $a$, phương trình sau có nghiệm duy nhất:
$$|2x - a| + 1 = |x + 3|.$$

**Câu 7.** Giải hệ phương trình $4$ ẩn sau đây:
$$\begin{cases} x + y = 3 & (1) \\ xz + yt = 4 & (2) \\ xz^2 + yt^2 = 6 & (3) \\ xz^3 + yt^3 = 10 & (4) \end{cases}$$

**Câu 8.** Tìm các cặp số nguyên tố $p, q$ thỏa mãn phương trình sau:
$$5^{2p} + 1997 = 5^{2q^2} + q^2.$$

**Câu 9.** Trong tất cả tứ giác lồi với hai đường chéo có độ dài đã cho và góc giữa hai đường chéo có độ lớn đã cho, xác định tứ giác có chu vi nhỏ nhất.

**Câu 10.** Hãy xét xem khẳng định sau đây đúng hay sai?
> "Với mọi $m, n$ nguyên dương đều có $\left|\dfrac{m}{n} - \sqrt{2}\right| \ge \dfrac{1}{n^2(\sqrt{3} + \sqrt{2})}$."

## II. Đáp án

**Câu 1.**
$$\begin{aligned}
A &= 5^n(5^n + 1) - 6^n(3^n + 2^n) \\
&= (25^n - 18^n) - (12^n - 5^n) \vdots 7 \\
&= (25^n - 12^n) - (18^n - 5^n) \vdots 13.
\end{aligned}$$
Suy ra $A \vdots 91$ *(bản in gốc in nhầm $A \vdots 9$; áp dụng $a^n - b^n = (a - b)(a^{n-1} + a^{n-2}b + \dots + b^{n-1})$ và $(7, 13) = 1$)*.

**Câu 2.**

*Cách 1:* $(x^2 - y)^2 \ge 0 \implies x^4 + y^2 \ge 2x^2 y$, suy ra:
$$\frac{x}{x^4 + y^2} \le \frac{x}{2x^2 y} = \frac{1}{2xy} = \frac{1}{2}.$$
Tương tự $\dfrac{y}{x^2 + y^4} \le \dfrac{1}{2} \implies A \le 1$ *(bản in gốc in nhầm $A \ge 1$)*.
Đẳng thức xảy ra $\iff \begin{cases} x^2 = y \\ y^2 = x \\ xy = 1 \end{cases} \iff x = y = 1$. Suy ra $\max A = 1$.

*Cách 2:* Do $xy = 1$ nên:
$$\frac{x}{x^4 + y^2} = \frac{x^3}{x^6 + y^2 x^2} = \frac{x^3}{x^6 + 1}, \qquad \frac{y}{x^2 + y^4} = \frac{yx^4}{x^6 + y^4 x^4} = \frac{x^3}{x^6 + 1}.$$
Do đó:
$$A = \frac{2x^3}{x^6 + 1} = 1 - \frac{(x^3 - 1)^2}{x^6 + 1} \le 1.$$
$\max A = 1$ đạt khi và chỉ khi $\begin{cases} x = 1 \\ xy = 1 \end{cases} \iff x = y = 1$.

**Câu 3.** Đặt $u = \sqrt{x + 1} \ge 0$, $v = \sqrt{1 - x} \ge 0$. Phương trình trở thành:
$$\begin{aligned}
u + 2u^2 &= -v^2 + v + 3uv \\
\iff u^2 - 2uv + v^2 + u^2 - uv + u - v &= 0 \quad (\text{chú ý: } u - v \text{ dấu cộng}) \\
\iff (u - v)(2u - v + 1) &= 0
\end{aligned}$$
$$\iff \left[\begin{aligned} & u - v = 0 \\ & 2u - v + 1 = 0 \end{aligned}\right. \iff \left[\begin{aligned} & \sqrt{x + 1} - \sqrt{1 - x} = 0 \implies x = 0 \\ & 2\sqrt{x + 1} - \sqrt{1 - x} + 1 = 0 \implies x = -\frac{24}{25} \end{aligned}\right.$$
*(Mỗi phương trình có không quá một nghiệm.)*

**Câu 4.** Kí hiệu $a, b, c$ là $3$ cạnh tam giác đã cho; $h_a$ là đường cao thuộc cạnh $a$; $x$ là cạnh hình vuông đã cho. Ta có $b \ge h_a$, $c \ge h_a \implies b + c > 2h_a$ (đẳng thức không đồng thời xảy ra vì $b, c$ không thể cùng vuông góc với $a$). Suy ra:
$$a + b + c > a + 2h_a \ge 2\sqrt{a \cdot 2h_a} = 2\sqrt{4S} = 4\sqrt{S} = 4\sqrt{x^2} = 4x.$$
Vậy chu vi tam giác lớn hơn chu vi hình vuông.

**Câu 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-05-cau5-dhsp.svg' | relative_url }}" alt="Tam giác ABC có góc A = 45 độ, tâm ngoại tiếp O và chân đường cao B', C'">
  <figcaption>Hình câu 5.</figcaption>
</figure>

a) $O$ là tâm đường tròn ngoại tiếp tam giác $ABC \implies \widehat{BOC} = 2\widehat{A} = 2 \cdot 45^\circ = 90^\circ \implies B, C', O, B', C$ cùng nằm trên đường tròn đường kính $BC$. Do đó $\widehat{C'OB'} = 180^\circ - \widehat{C'CA} = 180^\circ - 45^\circ = 135^\circ$.
Mà $O'$ đối xứng với $O$ qua $B'C'$ nên $\widehat{C'O'B'} = \widehat{C'OB'} = 135^\circ = 180^\circ - \widehat{A} \implies A, C', O', B'$ nằm trên cùng một đường tròn.

b) Ta có $\triangle AB'C' \sim \triangle ABC$ với tỉ số đồng dạng $\cos A = \cos 45^\circ = \dfrac{\sqrt{2}}{2}$, hoặc xét $B'C'$ là dây cung chắn cung $90^\circ$ trên đường tròn đường kính $BC$ có bán kính $\dfrac{a}{2}$ *(bản in gốc viết $B'C' = OC = \dfrac{a\sqrt{2}}{2}$)*:
$$B'C' = \frac{a\sqrt{2}}{2}.$$

**Câu 6.**

*Cách 1:* Phương trình $\iff |2x - a| = |x + 3| - 1$. Đồ thị $y = |2x - a|$ và đồ thị $y = |x + 3| - 1$ có dạng như hình vẽ:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-05-cau6-dhsp.svg' | relative_url }}" alt="Đồ thị y = |x + 3| - 1 và y = |2x - a|">
  <figcaption>Đồ thị minh họa câu 6 (Cách 1).</figcaption>
</figure>

Phương trình có nghiệm duy nhất $\iff$ hai đồ thị có điểm chung duy nhất $\iff \dfrac{a}{2} = -4$ hoặc $\dfrac{a}{2} = -2 \implies a = -8$ hoặc $a = -4$.

*Cách 2:* Phương trình tương đương với $4$ hệ sau đây:

- **(I)** $\begin{cases} 2x - a \ge 0 \\ x + 3 \ge 0 \\ 2x - a + 1 = x + 3 \end{cases} \iff \begin{cases} x = a + 2 \\ 2(a + 2) - a \ge 0 \\ a + 2 + 3 \ge 0 \end{cases} \iff \begin{cases} x = a + 2 \\ a \ge -4 \end{cases}$ *(bản in gốc in nhầm $a \ge 4$)*.
- **(II)** $\begin{cases} 2x - a \le 0 \\ x + 3 \le 0 \\ a - 2x + 1 = -x - 3 \end{cases} \iff \begin{cases} x = a + 4 \\ 2(a + 4) - a \le 0 \\ a + 4 + 3 \le 0 \end{cases} \iff \begin{cases} x = a + 4 \\ a \le -8 \end{cases}$.
- **(III)** $\begin{cases} 2x - a \ge 0 \\ x + 3 \le 0 \\ 2x - a + 1 = -x - 3 \end{cases} \iff \begin{cases} x = \dfrac{a - 4}{3} \\ 2\dfrac{a - 4}{3} - a \ge 0 \\ \dfrac{a - 4}{3} + 3 \le 0 \end{cases} \iff \begin{cases} x = \dfrac{a - 4}{3} \\ a \le -8 \end{cases}$ *(bản in gốc in nhầm $a \le 8$)*.
- **(IV)** $\begin{cases} 2x - a \le 0 \\ x + 3 \ge 0 \\ a - 2x + 1 = x + 3 \end{cases} \iff \begin{cases} x = \dfrac{a - 2}{3} \\ 2\dfrac{a - 2}{3} - a \le 0 \\ \dfrac{a - 2}{3} + 3 \ge 0 \end{cases} \iff \begin{cases} x = \dfrac{a - 2}{3} \\ a \ge -4 \end{cases}$.

Vậy phương trình có nghiệm duy nhất chỉ trong $2$ trường hợp:
$$\left[\begin{aligned} & \begin{cases} a \ge -4 \\ a + 2 = \dfrac{a - 2}{3} \end{cases} \\ & \begin{cases} a \le -8 \\ a + 4 = \dfrac{a - 4}{3} \end{cases} \end{aligned}\right. \iff \left[\begin{aligned} & a = -4 \\ & a = -8. \end{aligned}\right.$$
*Đáp số:* $a = -4$; $a = -8$.

**Câu 7.**

*Cách 1:* Nhân hai vế của $(2)$ với $(z + t)$ ta có:
$$(xz^2 + yt^2) + zt(x + y) = 4(z + t) \implies 6 + 3zt = 4(z + t).$$
Nhân hai vế của $(3)$ với $(z + t)$ ta có:
$$(xz^3 + yt^3) + zt(xz + yt) = 6(z + t) \implies 10 + 4zt = 6(z + t).$$
Ta được hệ:
$$\begin{cases} 6 + 3zt = 4(z + t) \\ 5 + 2zt = 3(z + t) \end{cases} \implies \begin{cases} z + t = 3 \\ zt = 2 \end{cases} \iff \left[\begin{aligned} & z = 1;\; t = 2 \\ & z = 2;\; t = 1. \end{aligned}\right.$$
- Thế $z = 1, t = 2$ trở lại hệ ta được $x = 2, y = 1$.
- Thế $z = 2, t = 1$ trở lại hệ ta được $x = 1, y = 2$.

*Đáp số:* $(x, y, z, t) \in \{(2, 1, 1, 2),\; (1, 2, 2, 1)\}$.

*Cách 2:* Đặt $u = z + t$, $v = zt$ thì $z, t$ là hai nghiệm của phương trình $X^2 - uX + v = 0$. Do đó:
$$\begin{cases} z^2 - uz + v = 0 \\ t^2 - ut + v = 0 \end{cases} \implies \begin{cases} xz^2 - uxz + vx = 0 \\ yt^2 - uyt + vy = 0 \end{cases} \implies 6 - 4u + 3v = 0.$$
Và:
$$\begin{cases} z^3 - uz^2 + vz = 0 \\ t^3 - ut^2 + vt = 0 \end{cases} \implies \begin{cases} xz^3 - uxz^2 + vxz = 0 \\ yt^3 - uyt^2 + vyt = 0 \end{cases} \implies 10 - 6u + 4v = 0.$$
Từ đó tính được $u = 3, v = 2$. Giải tiếp như cũ.

**Câu 8.**

*Cách 1:*
- Nếu $q = 2$ thì vế trái chẵn, vế phải lẻ, vô lí.
- Nếu $q = 3$ thì phương trình trở thành $5^{2p} + 1997 = 5^{18} + 9 \implies 5^{18} - 5^{2p} = 1988$, vô lí vì $1988$ không chia hết cho $5$ *(bản in gốc in nhầm thành $1997 - 9 = 1998 \vdots 5$)*.
- Nếu $q > 3$ *(bản in gốc in nhầm $q > 8$)* thì $q^2 \equiv 1 \pmod{3}$; $5^2 \equiv 1 \pmod{3} \implies 5^{2p} \equiv 1 \pmod{3}$, $5^{2q^2} \equiv 1 \pmod{3}$; $1997 \equiv 2 \pmod{3}$. Suy ra vế trái chia hết cho $3$, còn vế phải đồng dư $2 \pmod{3}$ nên không chia hết cho $3$, vô lí.

*Kết luận:* Không có $p, q$ nguyên tố thỏa mãn phương trình.

*Cách 2:* $5^{2p} + 1997 = 5^{2q^2} + q^2 \iff 5^{2p} - 5^{2q^2} + 1995 = q^2 - 2 \implies q^2 - 2 \vdots 5 \implies q^2 \equiv 2 \pmod{5}$. Vô lí vì $\forall q \in \mathbb{Z}$, $q^2 \not\equiv 2 \pmod{5}$. Vậy không tồn tại $p, q$.

*Cách 3:* $5^{2p} - 1 + 1996 = (5^{2q^2} - 1) + q^2 - 1$. Nếu $q > 3$ nguyên tố thì $(q^2 - 1) \vdots 3$; $5^{2p} - 1 \vdots 24$; $5^{2q^2} - 1 \vdots 24 \implies 1996 \vdots 3$, vô lí. Nếu $q = 2$ hoặc $q = 3$ xét trực tiếp, phương trình vô nghiệm.

**Câu 9.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-05-cau9-dhsp.svg' | relative_url }}" alt="Tứ giác lồi ABCD và hình bình hành AA'C'C">
  <figcaption>Hình câu 9.</figcaption>
</figure>

Dựng hình bình hành $AA'C'C$ *(với $\overrightarrow{AA'} = \overrightarrow{CC'} = \overrightarrow{DB}$)* thì $BC' = DC$, $BA' = DA$, nên chu vi tứ giác $ABCD$ là:
$$(BA + BC') + (BC + BA') \ge AC' + CA'.$$
Tứ giác $AA'C'C$ là hình bình hành xác định với $2$ cạnh có độ dài đã cho ($AC$ và $AA' = BD$) và góc giữa $2$ cạnh đã cho (bằng góc giữa hai đường chéo của $ABCD$), suy ra $AC' + CA'$ xác định.

Chu vi $ABCD$ bé nhất khi và chỉ khi:
$$\begin{cases} A, B, C' \text{ thẳng hàng} \\ A', B, C \text{ thẳng hàng} \end{cases} \iff \begin{cases} DC \parallel AB \;(\parallel BC') \\ AD \parallel BC \;(\parallel BA') \end{cases} \iff ABCD \text{ là hình bình hành.}$$

**Câu 10.** Đặt $\alpha = \sqrt{3} + \sqrt{2}$. Ta sẽ chứng tỏ khẳng định là đúng, tức là:
$$\left|\frac{m}{n} - \sqrt{2}\right| \ge \frac{1}{\alpha n^2} \quad (1) \quad \forall m, n \text{ nguyên dương.}$$

Thật vậy, nếu $(1)$ không đúng thì suy ra $\left|\dfrac{m}{n} - \sqrt{2}\right| < \dfrac{1}{\alpha n^2}$.
$$\implies m < n\sqrt{2} + \frac{1}{\alpha n} \implies m + n\sqrt{2} < 2n\sqrt{2} + \frac{1}{\alpha n}.$$
$$\begin{aligned}
\implies n(m + n\sqrt{2}) &< n\left(2n\sqrt{2} + \frac{1}{\alpha n}\right) = 2n^2\sqrt{2} + \frac{1}{\sqrt{3} + \sqrt{2}} \\
&= 2n^2\sqrt{2} + \sqrt{3} - \sqrt{2} \\
&= n^2(\sqrt{2} + \sqrt{3}) + n^2(\sqrt{2} - \sqrt{3}) + \sqrt{3} - \sqrt{2} \\
&= n^2(\sqrt{2} + \sqrt{3}) - (\sqrt{3} - \sqrt{2})(n^2 - 1) \\
&\le n^2(\sqrt{2} + \sqrt{3}) = \alpha n^2.
\end{aligned}$$
$$\implies n(m + n\sqrt{2}) < \alpha n^2 \implies \frac{1}{n(m + n\sqrt{2})} > \frac{1}{\alpha n^2}. \quad (2)$$

Mặt khác vì $m^2 \ne 2n^2$ với mọi $m, n$ nguyên dương nên $|m^2 - 2n^2| \ge 1$, do đó:
$$\left|\frac{m}{n} - \sqrt{2}\right| = \left|\frac{m - n\sqrt{2}}{n}\right| = \frac{|m^2 - 2n^2|}{n(m + n\sqrt{2})} \ge \frac{1}{n(m + n\sqrt{2})}. \quad (3)$$
Từ $(2)$ và $(3)$ suy ra $(1)$ đúng, trái với giả thiết phản chứng. Vậy $(1)$ đúng với mọi $m, n$ nguyên dương.
