---
layout: thtt_article
title: "Khai thác hằng đẳng thức bình phương để giải một số dạng phương trình vô tỷ"
slug: "01-khai-thac-hang-dang-thuc-binh-phuong-giai-phuong-trinh-vo-ty"
section: "Dành cho Trung học cơ sở"
author: "Lê Viết Ân (GV THPTNK, ĐHQG TP. Hồ Chí Minh)"
issue: 537
month: 3
year: 2022
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/537/01-khai-thac-hang-dang-thuc-binh-phuong-giai-phuong-trinh-vo-ty/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Ta đã biết hai hằng đẳng thức bình phương quen thuộc sau:
$$a^2 + 2ab + b^2 = (a + b)^2 \quad (*)$$
$$a^2 - 2ab + b^2 = (a - b)^2 \quad (**).$$

Sử dụng $(*)$, $(**)$ chúng ta sẽ quy phương trình (PT) vô tỉ về một trong ba trường hợp sau:
- (i) $[f(x)]^2 = 0 \Leftrightarrow f(x) = 0$.
- (ii) $[f(x)]^2 = [g(x)]^2 \Leftrightarrow f(x) = \pm g(x)$.
- (iii) $[f(x)]^2 + [g(x)]^2 + \dots + [h(x)]^2 = 0 \Leftrightarrow f(x) = g(x) = \dots = h(x) = 0$.

Bài viết này giới thiệu tới bạn đọc một số kĩ năng để biến đổi một PT vô tỉ về một trong ba trường hợp trên.

## 1. Phương pháp sử dụng tham số

Sử dụng tham số hay còn gọi là tham số hóa là một kĩ năng suy luận có lí chưa biết đúng hay sai, nhưng khả năng đúng rất lớn. Nếu sử dụng tham số thường dẫn đến một PT hay một hệ PT (ẩn là tham số) đơn giản để có thể suy ra giá trị của tham số cần chọn, rồi từ đó ta đi đến được lời giải bài toán.

Trước hết ta có mệnh đề sau:

**Mệnh đề.** *Nếu tam thức bậc hai $f(x) = ax^2 + bx + c$ (với $a \ne 0$) có $\Delta = b^2 - 4ac = 0$ (hoặc $\Delta' = b'^2 - ac = 0$ với $b' = \dfrac{b}{2}$) thì $f(x) = a\left(x + \dfrac{b}{2a}\right)^2$.*

Để chứng minh mệnh đề này, chỉ cần dựa vào đẳng thức $f(x) = a\left(x + \dfrac{b}{2a}\right)^2 - \dfrac{\Delta}{a}$ và $\Delta' = \dfrac{\Delta}{4}$.

Bây giờ sử dụng mệnh đề này, ta xét một số dạng toán PT vô tỉ thường gặp.

### Dạng 1. $ax^2 + bx + c = (kx + h)\sqrt{px^2 + qx + r}$ $(\text{I}^*)$
trong đó $a, b, c, k, h, p, q, r \in \mathbb{R}$.

**Cách giải.** Nhân cả hai vế của PT$(\text{I}^*)$ cho $2$ thì ta thu được PT:
$$2ax^2 + 2bx + 2c = 2(kx + h)\sqrt{px^2 + qx + r}$$
rồi sau đó cộng cả hai vế PT này cho $\dfrac{(kx+h)^2}{m} + m(px^2 + qx + r)$ (với $m$ là một tham số mà ta sẽ chọn) và sử dụng hằng đẳng thức bình phương để biến đổi thì PT$(\text{I}^*)$ trở thành:
$$\left(2a + mp + \frac{k^2}{m}\right)x^2 + \left(2b + mq + \frac{2kh}{m}\right)x + \left(2c + mr + \frac{h^2}{m}\right) = m\left(\frac{kx+h}{m} + \sqrt{px^2 + qx + r}\right)^2 \quad (\text{I}^{**})$$

Nếu xem vế trái của PT$(\text{I}^{**})$ là một tam thức bậc hai theo biến $x$ thì sử dụng mệnh đề ở đầu bài viết, ta sẽ chọn $m \ne 0$ sao cho:
$$\Delta = \left(2b + mq + \frac{2kh}{m}\right)^2 - 4\left(2a + mp + \frac{k^2}{m}\right)\left(2c + mr + \frac{h^2}{m}\right) = 0 \quad (\text{I}^{***})$$

Quy đồng và biến đổi $(\text{I}^{***})$ ta được một PT đa thức bậc ba (ẩn $m$):
$$(q^2 - 4pr)m^3 + 4(bq - 2ar - 2cp)m^2 + 4(b^2 + khq - 4ac - k^2 r - h^2 p)m + 8(bkh - ah^2 - ck^2) = 0 \quad (\text{I})$$

Đến đây, ta có nhận xét sau:

Nếu $(q^2 - 4pr)(bkh - ah^2 - ck^2) \ne 0$ thì PT$(\text{I})$ không nhận $m = 0$ làm nghiệm hay PT$(\text{I})$ luôn có nghiệm khác $0$ là $m = m_0$.

Như vậy, ta có kết quả: PT$(\text{I}^*)$ có thể đưa về được một trong ba dạng (i), (ii), (iii).

Để thuận tiện trong trình bày, ta gọi PT$(\text{I})$ là PT tham số (PTTS) của PT$(\text{I}^*)$.

**Chú ý.** Vì PT$(\text{I})$ là một PT bậc ba nên có khả năng có ba nghiệm phân biệt, tuy nhiên trong thực hành thì chúng ta chỉ cần chọn một nghiệm khác $0$ là $m = m_0$ đẹp nhất để trình bày lời giải và hơn nữa nếu không nhân hai vế của PT$(\text{I}^*)$ cho $2$ thì ta cộng cả hai vế của PT$(\text{I}^*)$ với $\dfrac{(kx+h)^2}{2m_0} + \dfrac{m_0}{2}(px^2 + qx + r)$ với $m_0$ là nghiệm của PTTS của PT$(\text{I}^*)$.

**Thí dụ 1.** *Giải phương trình*
$$x^2 + 5\sqrt{5x - 2} + 2 = 0 \quad (1).$$

*Phân tích.* Viết lại PT$(1)$: $x^2 + 2 = -5\sqrt{5x - 2}$, ở đây $a = 1, b = 0, c = 2, k = 0, h = -5, p = 0, q = 5$ và $r = -2$ nên PTTS của PT$(1)$ là
$$25m^3 + 16m^2 - 32m - 200 = 0 \Leftrightarrow (m - 2)(25m^2 + 66m + 100) = 0 \Leftrightarrow m = 2.$$
Do đó PT$(1)$ có thể đưa về (i) hoặc (ii) hoặc (iii).

*Lời giải.* ĐK: $x \ge \dfrac{2}{5}$. Khi đó nhân cả hai vế của PT$(1)$ với $2$ ta thu được PT: $2x^2 + 4 = -10\sqrt{5x - 2}$; sau đó cộng cả hai vế của PT này cho $\dfrac{25}{2} + 2(5x - 2)$ thì ta được:
$$(1) \Leftrightarrow 2x^2 + 10x + \frac{25}{2} = \frac{25}{2} - 10\sqrt{5x - 2} + 2(5x - 2)$$
$$\Leftrightarrow 2\left(x + \frac{5}{2}\right)^2 = 2\left(\sqrt{5x - 2} - \frac{5}{2}\right)^2$$
$$\Leftrightarrow \begin{cases} x + \dfrac{5}{2} = \sqrt{5x - 2} - \dfrac{5}{2} \\ \text{hoặc } x + \dfrac{5}{2} = \dfrac{5}{2} - \sqrt{5x - 2}. \end{cases}$$
Giải các PT này ta thấy PT$(1)$ vô nghiệm.

**Thí dụ 2.** *Giải phương trình*
$$x^4 - 3 = 2\sqrt{2x^2 + 3} \quad (2).$$

*Phân tích.* Nếu đặt $t = x^2$ thì PT$(2)$ có dạng $(\text{I}^*)$ và ở đây $a = 1, b = 0, c = -3, k = 0, h = 2, p = 0, q = 2$ và $r = 3$ nên PTTS của PT$(2)$ là
$$4m^3 - 24m^2 + 48m - 32 = 0 \Leftrightarrow 4(m - 2)^3 = 0 \Leftrightarrow m = 2.$$
Hơn nữa ở trước biểu thức chứa căn là số chẵn nên ta không cần nhân hai vế PT$(2)$ cho $2$.

*Lời giải.* Cộng $1 + (2x^2 + 3)$ vào hai vế của PT$(2)$, ta có:
$$(2) \Leftrightarrow x^4 + 2x^2 + 1 = 2x^2 + 3 + 1 + 2\sqrt{2x^2 + 3}$$
$$\Leftrightarrow (x^2 + 1)^2 = \left(\sqrt{2x^2 + 3} + 1\right)^2 \Leftrightarrow \left[\begin{aligned} &x^2 + 1 = \sqrt{2x^2 + 3} + 1 \\ &x^2 + 1 = -\left(\sqrt{2x^2 + 3} + 1\right). \end{aligned}\right.$$
Giải các PT này ta được nghiệm $x = \pm \sqrt{3}$.

**Thí dụ 3.** *Giải phương trình*
$$\sqrt{2x - 1} + x^2 - 3x + 1 = 0 \quad (3).$$

*Phân tích.* Ở đây $a = 1, b = -3, c = 1, k = 0, h = 1, p = 0, q = 2$ và $r = -1$ nên PTTS của PT$(3)$ là:
$$4m^3 - 16m^2 + 20m - 8 = 0 \Leftrightarrow 4(m - 1)^2(m - 2) = 0 \Leftrightarrow \left[\begin{aligned} m &= 1 \\ m &= 2. \end{aligned}\right.$$

*Lời giải.* ĐK: $x \ge \dfrac{1}{2}$. Khi đó, nhân cả hai vế của PT$(3)$ cho $2$ ta được PT: $2x^2 - 6x + 2 = 2\sqrt{2x - 1}$. Cộng cả hai vế của PT này cho biểu thức $1 + (2x - 1)$, và biến đổi được:
$$(3) \Leftrightarrow 2(x - 1)^2 = \left(1 - \sqrt{2x - 1}\right)^2 \Leftrightarrow \left[\begin{aligned} &\sqrt{2}(x - 1) = 1 - \sqrt{2x - 1} \\ &\sqrt{2}(x - 1) = \sqrt{2x - 1} - 1 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &\sqrt{2x - 1} = -\sqrt{2}x + \sqrt{2} + 1 \\ &\sqrt{2x - 1} = \sqrt{2}x - \sqrt{2} + 1. \end{aligned}\right.$$
Giải PT này ta được nghiệm: $x = 1;\ x = 2 - \sqrt{2}$.

*Chú ý.* Trong lời giải trên ta đã dùng nghiệm ($m = 1$) của PTTS để đưa $(3)$ về trường hợp (ii). Nếu dùng nghiệm ($m = 2$) của PTTS thì ta cũng đưa $(3)$ về (ii) như sau:
$$2\left(x - \frac{1}{2}\right)^2 = 2\left(\sqrt{2x - 1} - \frac{1}{2}\right)^2,$$
và từ đây ta cũng tìm được nghiệm của PT$(3)$.

**Thí dụ 4.** *Giải phương trình*
$$x^2 + 9x + 20 = 2\sqrt{3x + 10} \quad (4).$$

*Phân tích.* Ở đây $a = 1, b = 9, c = 20, k = 0, h = 2, p = 0, q = 3$ và $r = 10$ nên PTTS của PT$(4)$ là:
$$9m^3 + 28m^2 + 4m - 32 = 0 \Leftrightarrow (m + 2)^2(9 - 8m) = 0 \Leftrightarrow \left[\begin{aligned} m &= -2 \\ m &= \frac{8}{9}. \end{aligned}\right.$$
Vậy PT$(4)$ có thể giải như sau:

*Lời giải.* ĐK: $x \ge -\dfrac{10}{3}$. Khi đó cộng $-1 - (3x + 10)$ vào cả hai vế của PT$(4)$ thì ta được:
$$(4) \Leftrightarrow x^2 + 6x + 9 = -\left(1 - 2\sqrt{3x + 10} + (3x + 10)\right)$$
$$\Leftrightarrow \left(\sqrt{3x + 10} - 1\right)^2 = -(x + 3)^2 \Leftrightarrow \left(\sqrt{3x + 10} - 1\right)^2 + (x + 3)^2 = 0 \Leftrightarrow \begin{cases} \sqrt{3x + 10} = 1 \\ x = -3. \end{cases}$$
Giải hệ PT này được nghiệm là $x = -3$.

*Chú ý.* Trong lời giải trên ta đã dùng nghiệm ($m = -2$) của PTTS để đưa $(4)$ về (iii). Nếu dùng nghiệm $\left(m = \dfrac{8}{9}\right)$ của PTTS thì ta cũng đưa $(4)$ về (ii) và tìm được nghiệm của PT$(4)$.

**Thí dụ 5.** *Giải phương trình*
$$3x^2 - 15x + 8 = 2x\sqrt{3x + 1} \quad (5).$$

*Phân tích.* Ở đây $a = 3, b = -15, c = 8, k = 2, h = 0, p = 0, q = 3$ và $r = 1$ nên PTTS của PT$(5)$ là:
$$9m^3 - 204m^2 + 500m - 256 = 0 \Leftrightarrow (m - 2)(9m^2 - 186m + 128) = 0 \Leftrightarrow \left[\begin{aligned} m &= 2 \\ m &= \frac{31 \pm 7\sqrt{17}}{3}. \end{aligned}\right.$$
Vậy PT$(5)$ có thể giải như sau:

*Lời giải.* ĐK: $x \ge -\dfrac{1}{3}$. Khi đó cộng vào hai vế của PT$(5)$ cho biểu thức $x^2 + (3x + 1)$ thì ta được:
$$(5) \Leftrightarrow (2x - 3)^2 = \left(x + \sqrt{3x + 1}\right)^2 \Leftrightarrow \left[\begin{aligned} &\sqrt{3x + 1} = x - 3 \\ &\sqrt{3x + 1} = 3 - 3x. \end{aligned}\right.$$
Giải PT này ta được các nghiệm: $x = 8;\ x = \dfrac{7 - \sqrt{17}}{6}$.

**Thí dụ 6.** *Giải phương trình*
$$(4x - 1)\sqrt{x^2 + 1} = 2x^2 + 2x + 1 \quad (6).$$

*Phân tích.* Ở đây $a = 2, b = 2, c = 1, k = 4, h = -1, p = 1, q = 0$ và $r = 1$ nên PTTS của PT$(6)$ là:
$$-4m^3 - 24m^2 - 84m - 208 = 0 \Leftrightarrow -4(m + 4)(m^2 + 2m + 13) = 0 \Leftrightarrow m = -4.$$
Do đó PT$(6)$ có thể giải được như sau:

*Lời giải.* Nhân cả hai vế của PT$(6)$ cho $2$ rồi cộng tiếp hai vế cho $-\dfrac{(4x - 1)^2}{4} - 4(x^2 + 1)$ ta được:
$$(6) \Leftrightarrow \left[\frac{4x - 1}{2} - 2\sqrt{x^2 + 1}\right]^2 = \left(2x - \frac{3}{2}\right)^2 \Leftrightarrow \left[\begin{aligned} &2\sqrt{x^2 + 1} = 1 \\ &\sqrt{x^2 + 1} = 2x - 1. \end{aligned}\right.$$
Giải PT này ta được nghiệm $x = \dfrac{4}{3}$.

**Thí dụ 7.** *Giải phương trình*
$$4x^2 - 7x + 3 = (x + 1)\sqrt{2x^2 + 4x - 3} \quad (7).$$

*Phân tích.* Ở đây $a = 4, b = -7, c = 3, k = 1, h = 1, p = 2, q = 4$ và $r = -3$ nên PTTS của PT$(7)$ là:
$$40m^3 - 64m^2 + 24m - 112 = 0 \Leftrightarrow 8(m - 2)(5m^2 + 2m + 7) = 0 \Leftrightarrow m = 2.$$

*Lời giải.* ĐK: $x \le \dfrac{-2 - \sqrt{10}}{2}$ hoặc $x \ge \dfrac{-2 + \sqrt{10}}{2}$. Khi đó nhân cả hai vế của PT$(7)$ cho $2$ rồi cộng tiếp cả hai vế cho $\dfrac{(x + 1)^2}{2} + 2(2x^2 + 4x - 3)$ ta được:
$$(7) \Leftrightarrow \frac{25}{2}x^2 - 5x + \frac{1}{2} = \frac{(x + 1)^2}{2} + 2(x + 1)\sqrt{2x^2 + 4x - 3} + 2(2x^2 + 4x - 3)$$
$$\Leftrightarrow \frac{1}{2}(5x - 1)^2 = \frac{1}{2}\left(2\sqrt{2x^2 + 4x - 3} + x + 1\right)^2 \Leftrightarrow \left[\begin{aligned} &\sqrt{2x^2 + 4x - 3} = 2x - 1 \\ &\sqrt{2x^2 + 4x - 3} = -3x. \end{aligned}\right.$$
Giải PT này được nghiệm $x = 2 + \sqrt{2}$.

**Thí dụ 8.** *Giải phương trình*
$$5x^2 - 36x + 64 = 4(4 - x)\sqrt{x^2 - 4x + 7} \quad (8).$$

*Phân tích.* Ở đây $a = 5, b = -36, c = 64, k = -4, h = 16, p = 1, q = -4$ và $r = 7$ nên PTTS của PT$(8)$ là:
$$-12m^3 - 216m^2 - 384m = 0 \Leftrightarrow -12m(m^2 + 18m + 32) = 0 \Leftrightarrow \left[\begin{aligned} m &= -2 \\ m &= -16 \end{aligned}\right.$$
(ta loại nghiệm $m = 0$). Vậy ta có thể giải như sau:

*Lời giải.* Cộng vào cả hai vế của PT$(8)$ với $-(8 - 2x)^2 - (x^2 - 4x + 7)$ ta được:
$$(8) \Leftrightarrow 0 = -\left[(16 - 4x)^2 - 4(4 - x)\sqrt{x^2 - 4x + 7} + (x^2 - 4x + 7)\right]$$
$$\Leftrightarrow \left[(8 - 2x) - \sqrt{x^2 - 4x + 7}\right]^2 = 0 \Leftrightarrow \sqrt{x^2 - 4x + 7} = 2x - 8.$$
Giải PT này ta được nghiệm $x = \dfrac{19}{3}$.

*Nhận xét.* Trong lời giải trên chúng ta đã dùng nghiệm ($m = -2$) của PTTS để đưa $(8)$ về (i). Còn với nghiệm ($m = -16$) của PTTS thì ta sẽ đưa $(8)$ về (iii) và cũng tìm được nghiệm của PT$(8)$.

### Dạng 2. $kx + h + p\sqrt{ax + b} + q\sqrt{cx + d} = 0$ $(\text{II}^*)$
trong đó $a, b, c, k, h, p, q \in \mathbb{R}$ và $ac \ne 0$.

**Cách giải.** Nhân cả hai vế của PT$(\text{II}^*)$ với $2$ thì ta được PT: $2kx + 2h + 2p\sqrt{ax + b} + 2q\sqrt{cx + d} = 0$ rồi sau đó thêm bớt vào vế trái của PT$(\text{II}^*)$ biểu thức $\dfrac{p^2}{m} + m(ax + b)$ và sử dụng hằng đẳng thức bình phương $(*)$ để biến đổi thì PT$(\text{II}^*)$ trở thành:
$$m\left(\frac{p}{m} + \sqrt{ax + b}\right)^2 + \left[\frac{2k - ma}{c}(cx + d) + 2q\sqrt{cx + d} + \left(2h - mb - \frac{p^2}{m} - \frac{(2k - ma)d}{c}\right)\right] = 0.$$

Xem biểu thức trong ngoặc $[.]$ là một tam thức theo biến $\sqrt{cx + d}$ thì sử dụng mệnh đề ở đầu bài viết, ta sẽ chọn tham số $m \ne 0$ sao cho:
$$\Delta' = q^2 - \frac{2k - ma}{c}\left(2h - mb - \frac{p^2}{m} - \frac{(2k - ma)d}{c}\right) = 0.$$

Quy đồng và biến đổi PT này ta thu được một PT đa thức bậc ba (ẩn $m$) như sau:
$$a(ad - bc)m^3 + 2(ach - 2adk + bck)m^2 + (c^2 q^2 - 4ckh + 4dk^2 - acp^2)m + 2ckp^2 = 0 \quad (\text{II}).$$

Và như dạng trước, ta cũng gọi PT$(\text{II})$ là PTTS của PT$(\text{II}^*)$.

Đến đây nếu $acpk(ad - bc) \ne 0$ thì PT$(\text{II})$ có nghiệm khác $0$ là $m = m_0$.

*Chú ý.* Nếu không nhân hai vế PT$(\text{II}^*)$ cho $2$ thì ta thêm bớt vế trái của PT$(\text{II}^*)$ với $\dfrac{p^2}{2m_0} + \dfrac{m_0}{2}(ax + b)$ với $m_0$ là nghiệm của PTTS của PT$(\text{II}^*)$.

**Thí dụ 9.** *Giải phương trình*
$$13\sqrt{x - 1} + 9\sqrt{x + 1} = 16x \quad (9).$$

*Phân tích.* Ở đây $a = 1, b = -1, c = 1, d = 1, k = -16, h = 0, p = 13, q = 9$ nên PTTS của PT$(9)$ là:
$$2m^3 + 96m^2 + 936m - 5408 = 0 \Leftrightarrow 2(m - 4)(m + 26)^2 = 0 \Leftrightarrow \left[\begin{aligned} m &= 4 \\ m &= -26. \end{aligned}\right.$$
Từ đây ta có thể giải như sau:

*Lời giải.* ĐK: $x \ge 1$. Khi đó nhân hai vế của PT$(9)$ cho $2$ rồi sau đó thêm bớt $\dfrac{13^2}{-26} - 26(x - 1)$ và biến đổi ta được:
$$(9) \Leftrightarrow 13\left(\sqrt{x - 1} - \frac{1}{2}\right)^2 + 3\left(\sqrt{x + 1} - \frac{3}{2}\right)^2 = 0 \Leftrightarrow \begin{cases} \sqrt{x - 1} = \dfrac{1}{2} \\ \sqrt{x + 1} = \dfrac{3}{2}. \end{cases}$$
Giải PT này được nghiệm là $x = \dfrac{5}{4}$.

*Chú ý.* Trong lời giải trên ta đã dùng nghiệm ($m = -26$) của PTTS của $(9)$ để đưa $(9)$ về dạng (iii). Nếu dùng nghiệm ($m = 4$) của PTTS thì ta cũng đưa $(9)$ về dạng (ii) như sau:
$$4\left(\frac{13}{4} + \sqrt{x - 1}\right)^2 = \left(6\sqrt{x + 1} - \frac{3}{2}\right)^2$$
và từ đây ta cũng tìm được lại nghiệm của PT$(9)$.

**Thí dụ 10.** *Giải phương trình*
$$x + 4\sqrt{x + 3} + 2\sqrt{3 - 2x} = 11 \quad (10).$$

*Phân tích.* Ở đây $a = 1, b = 3, c = -2, d = 3, k = 1, h = -11, p = 4, q = 2$ nên PTTS của PT$(10)$ là:
$$9m^3 + 20m^2 - 28m - 64 = 0 \Leftrightarrow (m + 2)^2(9m - 16) = 0 \Leftrightarrow \left[\begin{aligned} m &= -2 \\ m &= \frac{16}{9}. \end{aligned}\right.$$
Từ đây ta có lời giải như sau:

*Lời giải.* ĐK: $-3 \le x \le \dfrac{3}{2}$. Thêm bớt $-4 - (x + 3)$ vào vế trái của PT$(10)$ và sau đó chuyển vế trái sang vế phải ta được:
$$(10) \Leftrightarrow \left(2 - \sqrt{x + 3}\right)^2 + 4 - 2x - 2\sqrt{3 - 2x} = 0$$
$$\Leftrightarrow \left(2 - \sqrt{x + 3}\right)^2 + \left(1 - \sqrt{3 - 2x}\right)^2 = 0 \Leftrightarrow \begin{cases} \sqrt{x + 3} = 2 \\ \sqrt{3 - 2x} = 1. \end{cases}$$
Giải PT này được nghiệm: $x = 1$.

*Chú ý.* Trong lời giải trên ta đã dùng nghiệm ($m = -2$) của PTTS của $(10)$ để đưa $(10)$ về dạng (iii).

## 2. Phương pháp nhận xét phương trình

Khi sử dụng phương pháp này, chúng ta cần có những suy luận hợp lí để có thể đưa một PT vô tỉ về một trong trường hợp (i), (ii), (iii) được hay không! Khi suy luận ta thường sử dụng nhận xét sau: Thông thường trong các PT vô tỉ thì các số hạng căn bậc hai thường đóng vai trò như số hạng $\pm 2ab$ trong $(*)$ và $(**)$.

**Thí dụ 11.** *Giải phương trình*
$$x^2 + 8 = \sqrt{8(x^3 + 8)} \quad (11).$$

*Phân tích.* Số hạng chứa căn bậc hai $\sqrt{8(x^3 + 8)} = 2\sqrt{2(x + 2)(x^2 - 2x + 4)}$ gợi ý cho ta đến số hạng $\pm 2ab$ trong $(*)$ và $(**)$. Do đó để làm xuất hiện hằng đẳng thức, vấn đề còn lại là có thể làm xuất hiện $a^2$ và $b^2$. Trước hết ta phải có $a^2 + b^2 = x^2 + 8$ là một đa thức bậc hai. Do đó quan sát các số dưới dấu căn trong PT$(11)$ thì cặp $(a^2; b^2)$ có thể là một trong hai cặp $(2(x + 2); x^2 - 2x + 4)$ và $(2(x^2 - 2x + 4); x + 2)$, nhưng chỉ có cặp đầu tiên thỏa mãn bởi vì $2(x + 2) + x^2 - 2x + 4 = x^2 + 8$. Do đó, PT$(11)$ có thể giải được như sau:

*Lời giải.* ĐK: $x \ge -2$. Thêm bớt $4$ ở hai vế của PT$(11)$ để làm xuất hiện hằng đẳng thức, ta có:
$$(11) \Leftrightarrow 2(x + 2) + (x^2 - 2x + 4) - 2\sqrt{2(x + 2)(x^2 - 2x + 4)} = 0$$
$$\Leftrightarrow \left(\sqrt{2(x + 2)} - \sqrt{x^2 - 2x + 4}\right)^2 = 0 \Leftrightarrow \sqrt{2x + 4} = \sqrt{x^2 - 2x + 4} \Leftrightarrow 2x + 4 = x^2 - 2x + 4.$$
Giải PT này được nghiệm $x = 0;\ x = 4$.

*Chú ý.* Cần lưu ý đến các khai triển và biến đổi sau:
- $x^3 \pm a^3 = (x \pm a)(x^2 \mp xa + a^2)$
- $x^4 + a^4 = (x^2 + a^2 - \sqrt{2}xa)(x^2 + a^2 + \sqrt{2}xa)$
- $4x^4 + a^4 = (2x^2 + a^2 - 2xa)(2x^2 + a^2 + 2xa)$
- $x^4 + x^2 a^2 + a^4 = (x^2 + a^2 + xa)(x^2 + a^2 - xa)$.

**Thí dụ 12.** *Giải phương trình*
$$x\sqrt{x^2 - x + 1} + 2\sqrt{3x + 1} = x^2 + x + 3 \quad (12).$$

*Phân tích.* Để ý trước biểu thức $x\sqrt{x^2 - x + 1}$ chưa có số $2$, nên để xuất hiện $\pm 2ab$ thì ta nhân hai vế PT$(12)$ cho $2$, ta được $2x\sqrt{x^2 - x + 1}$, ta thấy ngay PT$(12)$ có thể gom được $\left(x \pm \sqrt{x^2 - x + 1}\right)^2$. Do đó ta sẽ giải bài toán theo hướng này.

*Lời giải.* ĐK: $x \ge -\dfrac{1}{3}$. Khi đó
$$(12) \Leftrightarrow 2x\sqrt{x^2 - x + 1} + 4\sqrt{3x + 1} = 2x^2 + 2x + 6$$
$$\Leftrightarrow \left(\sqrt{x^2 - x + 1} - x\right)^2 + \left(\sqrt{3x + 1} - 2\right)^2 = 0 \Leftrightarrow \begin{cases} \sqrt{x^2 - x + 1} = x \\ \sqrt{3x + 1} = 2. \end{cases}$$
Giải hệ PT này được nghiệm là $x = 1$.

**Thí dụ 13.** *Giải phương trình*
$$4x^2 - 4x\sqrt{3x + 1} = 2\sqrt{3x^2 + 2x - 1} - 7x - 1 \quad (13).$$

*Phân tích.* Để ý $3x^2 + 2x - 1 = (3x - 1)(x + 1)$, từ đây ta có thể giải như sau:

*Lời giải.* ĐK: $x \ge \dfrac{1}{3}$. Khi đó $x + 1 > 0$ và $3x - 1 \ge 0$. Do đó biến đổi PT$(13)$ khéo léo bằng cách "gom bình phương đúng" ta được:
$$(13) \Leftrightarrow \left(2x - \sqrt{3x + 1}\right)^2 + \left(\sqrt{3x - 1} - \sqrt{x + 1}\right)^2 = 0 \Leftrightarrow \begin{cases} \sqrt{3x + 1} = 2x \\ \sqrt{3x - 1} = \sqrt{x + 1}. \end{cases}$$
Giải hệ PT này ta được nghiệm $x = 1$.

*Nhận xét.* Để biến đổi PT vô tỉ về được (i), (ii), (iii) đòi hỏi người giải phải có kĩ năng "gom bình phương đúng" thành thạo.

**Thí dụ 14.** *Giải phương trình*
$$\sqrt{2x - 1} + 2\sqrt{5 - x^2} + 2\sqrt{(2x - 1)(5 - x^2)} = -x^3 + 6x + 4 \quad (14).$$

*Phân tích.* Nhận xét rằng trước biểu thức $\sqrt{2x - 1}$ chưa có số $2$ nên ta nhân cả hai vế của PT$(14)$ cho $2$. Hơn nữa vế phải là đa thức bậc ba và trong căn cũng là một đa thức bậc ba, và chú ý
$$(2x - 1)(5 - x^2) = -2x^3 + x^2 + 10x - 5.$$
Vậy PT$(14)$ có thể giải như sau:

*Lời giải.* ĐK: $\dfrac{1}{2} \le x \le \sqrt{5}$. Khi đó nhân cả hai vế của PT$(14)$ cho $2$ rồi biến đổi ta được:
$$(14) \Leftrightarrow \left(\sqrt{2x - 1} - 1\right)^2 + \left(\sqrt{5 - x^2} - 2\right)^2 + \left(\sqrt{(2x - 1)(5 - x^2)} - 2\right)^2 = 0$$
$$\Leftrightarrow \begin{cases} \sqrt{2x - 1} = 1 \\ \sqrt{5 - x^2} = 2 \\ \sqrt{(2x - 1)(5 - x^2)} = 2. \end{cases}$$
Giải hệ PT này được nghiệm $x = 1$.

**Thí dụ 15.** *Giải phương trình*
$$\frac{x + 1}{2} = \sqrt{\frac{x^2 + 6}{6}} + \sqrt{\frac{x}{6}} \quad (15).$$

*Lời giải.* ĐK: $x \ge 0$. Khi đó, $2$ vế PT$(15)$ đều dương nên bình phương hai vế, ta có:
$$(15) \Leftrightarrow \frac{(x + 1)^2}{4} = \frac{x^2 + x + 6}{6} + \frac{\sqrt{x(x^2 + 6)}}{3}$$
$$\Leftrightarrow (x^2 + 1) + 4x - 4\sqrt{x(x^2 + 6)} = 0 \Leftrightarrow \left(\sqrt{x^2 + 1} - 2\sqrt{x}\right)^2 = 0 \Leftrightarrow \sqrt{x^2 + 1} = 2\sqrt{x}.$$
Giải PT này được nghiệm $x = 2 \pm \sqrt{3}$.

*Nhận xét.* Có thể qua một vài bước nâng lũy thừa thì PT ban đầu có thể sử dụng được $(*)$ hoặc $(**)$.

**Thí dụ 16.** *Giải phương trình*
$$\sqrt{4 - 3\sqrt{10 - 3x}} = x - 2 \quad (16).$$

*Lời giải.* ĐK: $x \ge -\dfrac{9}{4}$ (và $10 - 3x \ge 0$). Khi đó
$$(16) \Leftrightarrow \begin{cases} x - 2 \ge 0 \\ 4 - 3\sqrt{10 - 3x} = (x - 2)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ -3\sqrt{10 - 3x} = x^2 - 4x \end{cases}$$
$$\Leftrightarrow \begin{cases} x \ge 2 \\ \left(\sqrt{10 - 3x} - \dfrac{3}{2}\right)^2 = \left(x - \dfrac{7}{2}\right)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ \left[\begin{aligned} &\sqrt{10 - 3x} = x - 2 \\ &\sqrt{10 - 3x} = 5 - x. \end{aligned}\right. \end{cases}$$
Giải hệ PT này ta được nghiệm $x = 3$.

## BÀI TẬP

Giải các phương trình sau:

1. $x^2 + 2 = 2\sqrt{x^3 + 1}$.  
*HD.* PT $\Leftrightarrow \left(\sqrt{x + 1} - \sqrt{x^2 - x + 1}\right)^2 = 0$.
2. $\sqrt{2x^2 + 3x - 2} = \sqrt{x^2 + x} + \sqrt{x - 1}$.  
*HD.* Bình phương hai vế và biến đổi về $\left(\sqrt{x} - \sqrt{x^2 - 1}\right)^2 = 0$.
3. $\sqrt{8x + 4} = 1 - x^2$.
4. $2x^2 + 4x = \sqrt{\dfrac{x + 3}{2}}$.
5. $2\sqrt{2x^2 - 1} = x^4 - 2x^2$.
6. $x^2 + x + 12\sqrt{x + 1} = 36$.
7. $\sqrt{3x - 2} = -4x^2 + 21x - 22$.
8. $x^2 - 5x + 4 = 2\sqrt{x + 1}$.
9. $4x^2 + \sqrt{2x + 3} = 8x + 1$.
10. $x^2 - 1 = 2x\sqrt{x^2 - 2x}$.
11. $(x^2 + 3)\sqrt{(2 - x)(2 + x)(12 + x^2)} = 28 - x^2$.  
*HD.* PT $\Leftrightarrow (x^2 + 3)\sqrt{(4 - x^2)(12 + x^2)} = 28 - x^2$ và đặt $t = x^2$.
12. $(x + 1)\sqrt{x^2 - 3x + 3} = x^2 - 2x + 3$.
13. $(x + 2)\sqrt{x^2 - 2x + 2} = x^2 + x + 1$.
14. $(x + 1)\sqrt{x^2 - 2x + 3} = x^2 + 1$.
15. $4\sqrt{x + 1} = x^2 - 5x + 14$.
16. $x^2 - x + 6 = 4\sqrt{1 - 3x}$.
17. $\sqrt{2x - 1} + 2\sqrt{3x + 1} = \dfrac{5x + 5}{2}$.  
*HD.* PT $\Leftrightarrow \left(\sqrt{2x - 1} - 1\right)^2 + \left(\sqrt{3x + 1} - 4\right)^2 = 0$.
18. $\sqrt{2x + 3} + \sqrt{6x + 1} = 12 + 16x$.  
*HD.* PT $\Leftrightarrow \left(\sqrt{2x + 3} - 2\right)^2 + \left(\sqrt{6x + 1} - 2\right)^2 = 0$.
19. $\sqrt{2x + 4} + 2\sqrt{2 - x} = \sqrt{\dfrac{9}{4}x^2 + 4}$.  
*HD.* Bình phương hai vế.
20. $4x^2 + 3x + 3 = 4x\sqrt{x + 3} + 2\sqrt{2x - 1}$.  
*HD.* PT $\Leftrightarrow \left(2x - \sqrt{x + 3}\right)^2 + \left(\sqrt{2x - 1} - 1\right)^2 = 0$.
21. $1 + x - 2x^2 = \sqrt{4x^2 - 1} - \sqrt{2x + 1}$.  
*HD.* PT $\Leftrightarrow \left(\sqrt{2x + 1} + 1\right)^2 = \left(\sqrt{4x^2 - 1} + 1\right)^2$.
22. $x^4 - 2x^2\sqrt{x^2 - 2x + 16} + 2x^2 - 6x + 20 = 0$.  
*HD.* PT $\Leftrightarrow \left(x^2 - \sqrt{x^2 - 2x + 16}\right)^2 + (x - 2)^2 = 0$.
23. $x^4 - x^2 + 3x + 5 - 2\sqrt{x + 2} = 0$.  
*HD.* PT $\Leftrightarrow (x^2 - 1)^2 + (x + 1)^2 + \left(\sqrt{x + 2} - 1\right)^2 = 0$.
24. $2x\sqrt{x + 3} + \sqrt{x} = 2x^2 + x + 2$.  
*HD.* Nhân hai vế PT cho $2$ rồi biến đổi PT thành $\left(2x - \sqrt{x + 3}\right)^2 + \left(\sqrt{x} - 1\right)^2 = 0$.
25. $4x^2 + 12 + \sqrt{x - 1} = 4\left(x\sqrt{5x - 1} + \sqrt{9 - 5x}\right)$.  
*HD.* PT $\Leftrightarrow \left(2x - \sqrt{5x - 1}\right)^2 + \left(\sqrt{9 - 5x} - 2\right)^2 + \sqrt{x - 1} = 0$.
26. $7x^2 + 7x = \sqrt{\dfrac{4x + 9}{28}}$.  
*HD.* PT $\Leftrightarrow \left(\sqrt{28x + 63} + 1\right)^2 = (14x + 8)^2$.
27. $x^2 + 4x + \dfrac{5}{2} = \sqrt{2x^2 + 5x - 2} + (x + 1)\sqrt{3x + 1}$.  
*HD.* Nhân hai vế cho $2$ và biến đổi: PT $\Leftrightarrow \left(x + 1 - \sqrt{3x + 1}\right)^2 + \left(\sqrt{x + 2} - \sqrt{2x + 1}\right)^2 = 0$.
28. $2\sqrt{x + 1} + 6\sqrt{9 - x^2} + 6\sqrt{(x + 1)(9 - x^2)} = -x^3 - 2x^2 + 10x + 38$.  
*HD.* $\left(\sqrt{x + 1} - 1\right)^2 + \left(\sqrt{9 - x^2} - 3\right)^2 + \left(\sqrt{(x + 1)(9 - x^2)} - 3\right)^2 = 0$.
