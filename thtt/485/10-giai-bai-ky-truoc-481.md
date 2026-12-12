---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 481)"
slug: 10-giai-bai-ky-truoc-481
section: "Giải bài kỳ trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 485
month: "11"
year: 2017
magazine_pages: "26–34"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/485/10-giai-bai-ky-truoc-481/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/481
*Tìm các số nguyên không âm $a, b, c$ thỏa mãn $9^a + 952 = (b + 41)^2$ và $a = 2^b \cdot c$.*

**Lời giải.** Xét hai trường hợp đối với $a$:

- Nếu số $a$ chẵn, $a = 2n$ thì $9^a + 952 = 81^n + 952$ có chữ số tận cùng là $3$, nhưng số chính phương bất kì không có chữ số tận cùng là $3$ nên bài toán vô nghiệm.
- Nếu số $a$ lẻ, $a = 2n + 1 = 2^b \cdot c$ thì $b = 0$ và $a = c$ là số lẻ. Từ đó có $9^a + 952 = 41^2 = 1681$ nên $9^a = 729$, suy ra $a = 3$.

Bài toán có nghiệm $a = c = 3, b = 0$. $\square$

*Nhận xét (Việt Hải).* Một số bạn phân tích $(b + 41 - 3^a)(b + 41 + 3^a) = 952$ rồi xét các ước cùng tính chẵn lẻ của $952$; cách này dài hơn lời giải trên. Nhiều bạn đến từ Vĩnh Phúc, Thanh Hóa, Nghệ An, Bình Định, Quảng Ngãi có lời giải đúng.

## Bài T2/481
*Chứng minh rằng:*
$$A = \frac{1}{1000} + \frac{1}{1002} + \dots + \frac{1}{2000} < \frac{1}{2}.$$

**Lời giải.**

*Cách 1 (Hoàng Lê Bích Ngọc, 6A, THCS Thái Thịnh, Q. Đống Đa, Hà Nội).* Ta xét:
$$B = \frac{1}{500} + \frac{1}{501} + \dots + \frac{1}{1000} = \left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{1000}\right) - \left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{499}\right)$$
$$= \left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{1000}\right) - \left(\frac{2}{2} + \frac{2}{4} + \dots + \frac{2}{998}\right)$$
$$= \frac{1}{1} - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{997} - \frac{1}{998} + \frac{1}{999} + \frac{1}{1000}$$
$$= \frac{1}{1} - \left(\frac{1}{2} - \frac{1}{3} - \frac{1}{1000}\right) - \left(\frac{1}{4} - \frac{1}{5}\right) - \dots - \left(\frac{1}{998} - \frac{1}{999}\right).$$

Vì $\dfrac{1}{2} - \dfrac{1}{3} - \dfrac{1}{1000} > 0$; $\dfrac{1}{4} - \dfrac{1}{5} > 0; \dots; \dfrac{1}{998} - \dfrac{1}{999} > 0$ nên ta có $B < 1$.

Suy ra $A = \dfrac{1}{2}\left(\dfrac{1}{500} + \dfrac{1}{501} + \dots + \dfrac{1}{1000}\right) < \dfrac{1}{2} \cdot 1 = \dfrac{1}{2}$.

*Cách 2 (Đặng Hữu Khanh, 6A, THCS Lý Nhật Quang, Đô Lương, Nghệ An).* Ta có:
$$B = \frac{1}{1000} + \frac{1}{1002} + \frac{1}{1004} + \dots + \frac{1}{1500} < \frac{1}{1000} + \frac{1}{1000} + \dots + \frac{1}{1000} = \frac{251}{1000} < \frac{251}{753} = \frac{1}{3}.$$
$$C = \frac{1}{1502} + \frac{1}{1504} + \frac{1}{1506} + \dots + \frac{1}{2000} < \frac{1}{1502} + \frac{1}{1502} + \dots + \frac{1}{1502} = \frac{250}{1502} < \frac{125}{750} = \frac{1}{6}.$$

Do đó: $A = B + C < \dfrac{1}{3} + \dfrac{1}{6} = \dfrac{1}{2}$. $\square$

*Nhận xét (Nguyễn Thị Trường).* Ngoài bạn Ngọc và bạn Khanh, nhiều bạn ở Quảng Ngãi, Nghệ An, Hà Nội, Phú Thọ gửi lời giải tốt.

## Bài T3/481
*Tìm nghiệm nguyên dương của phương trình:*
$$x^5 + y^5 + 2016 = (x + 2017)^5 + (y - 2018)^5.$$

**Lời giải.**

*Cách 1.* Với $a$ nguyên thì $a^5 - a = a(a - 1)(a + 1)(a^2 + 1)$ chia hết cho $2$ nên $a^5$ và $a$ luôn cùng tính chẵn lẻ. Biến đổi phương trình đã cho thành
$$[(x + 2017)^5 - x^5] - [y^5 - (y - 2018)^5] = 2016. \quad (1)$$

Nhận thấy với mọi số nguyên dương $x, y$ luôn có $(x + 2017)$ và $x$ khác tính chẵn lẻ; $(y - 2018)$ và $y$ cùng tính chẵn lẻ. Do đó $(x + 2017)^5$ và $x^5$ khác tính chẵn lẻ; $(y - 2018)^5$ và $y^5$ cùng tính chẵn lẻ. Suy ra $(x + 2017)^5 - x^5$ là số lẻ; $y^5 - (y - 2018)^5$ là số chẵn; nên vế trái của $(1)$ là số lẻ, trong khi vế phải của $(1)$ là $2016$ (số chẵn). Vậy không tồn tại các số nguyên dương $x, y$ thỏa mãn $(1)$, phương trình đã cho vô nghiệm.

*Cách 2.* Trước hết ta chứng minh bổ đề: Với $a$ nguyên luôn có $(a^5 - a) \mathrel{\vdots} 5$. Thật vậy
$$a^5 - a = a(a^2 - 1)(a^2 + 1) = a(a - 1)(a + 1)(a^2 + 5 - 4) = 5(a - 1)a(a + 1) - (a - 2)(a - 1)a(a + 1)(a + 2).$$

Vì $a - 2, a - 1, a, a + 1, a + 2$ là $5$ số nguyên liên tiếp nên có đúng $1$ số chia hết cho $5$, do đó tích của chúng chia hết cho $5$; và $5(a - 1)a(a + 1) \mathrel{\vdots} 5$. Vì vậy $(a^5 - a) \mathrel{\vdots} 5$.

Biến đổi phương trình đã cho thành
$$[(x + 2017)^5 - (x + 2017)] + [(y - 2018)^5 - (y - 2018)] - (x^5 - x) - (y^5 - y) = 2017. \quad (*)$$

Áp dụng bổ đề, ta có vế trái của $(*)$ luôn chia hết cho $5$ với mọi $x, y$ nguyên dương. Còn vế phải của $(*)$ là $2017$ không chia hết cho $5$. Vì vậy phương trình đã cho vô nghiệm. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc).* Kết quả vẫn đúng khi tìm nghiệm nguyên. Nhiều bạn ở Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Phước có lời giải tốt.

## Bài T4/481
*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ có $AB = BD$. Các đường thẳng $AB$ và $DC$ cắt nhau tại $N$; đường thẳng $CB$ cắt tiếp tuyến tại $A$ của đường tròn $(O)$ tại $M$. Chứng minh $\widehat{AMN} = \widehat{ABD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/figures/hinh-11-t4-481.svg' | relative_url }}" alt="Hình minh họa Bài T4/481">
  <figcaption>Hình minh họa Bài T4/481</figcaption>
</figure>

**Lời giải.** Vì tứ giác $ABCD$ nội tiếp nên $\widehat{MCN} = \widehat{BAD}$ (1).

Theo giả thiết $AB = DB$ nên $\widehat{BAD} = \widehat{BDA}$ (2).

Lại có $\widehat{BDA} = \widehat{BAM}$ (cùng chắn cung $AB$) (3).

Từ (1), (2) và (3) suy ra $\widehat{MCN} = \widehat{MAN}$, nên tứ giác $MACN$ nội tiếp. Suy ra $\widehat{AMN} = \widehat{ACD}$.

Hơn nữa, $\widehat{ACD} = \widehat{ABD}$ (cùng chắn cung $AD$), do đó $\widehat{AMN} = \widehat{ABD}$. $\square$

*Nhận xét (Nguyễn Thanh Hồng).* Từ giả thiết ta có thể suy ra $CM$ là tia phân giác của $\widehat{ACN}$, kết hợp với tứ giác $AMNC$ nội tiếp suy ra $\triangle AMN$ cân tại $M$. Nhiều bạn ở Vĩnh Long, Quảng Ngãi, Hà Nội, Bắc Ninh, Nghệ An, Thanh Hóa có lời giải tốt.

## Bài T5/481
*Giải phương trình*
$$(1 - 2x)\sqrt{2 - x^2} = x - 1. \quad (1)$$

**Lời giải.** ĐK: $-\sqrt{2} \le x \le \sqrt{2}$.

Đặt $\sqrt{2 - x^2} = a \; (a \ge 0) \Rightarrow x^2 + a^2 = 2$. (2)

Khi đó PT (1) trở thành: $(1 - 2x)a = x - 1 \Leftrightarrow a - 2ax = x - 1$. (3)

Cộng theo vế PT (2) và PT (3) ta được: $(a - x)^2 + (a - x) - 1 = 0$. (4)

Giải (4) ta được: $a - x = \dfrac{-1 \pm \sqrt{5}}{2} \Rightarrow \sqrt{2 - x^2} - x = \dfrac{-1 \pm \sqrt{5}}{2}$.

- **TH1:** $\sqrt{2 - x^2} - x = \dfrac{-1 - \sqrt{5}}{2} \Leftrightarrow \sqrt{2 - x^2} = x - \dfrac{1 + \sqrt{5}}{2}$. Do $x \le \sqrt{2}$ nên $x - \dfrac{1 + \sqrt{5}}{2} \le \sqrt{2} - \dfrac{1 + \sqrt{5}}{2} < 0$. Do đó $\sqrt{2 - x^2} < 0$. Trường hợp này bị loại.
- **TH2:** $\sqrt{2 - x^2} - x = \dfrac{-1 + \sqrt{5}}{2} \Leftrightarrow \sqrt{2 - x^2} = x - \dfrac{1 - \sqrt{5}}{2}$
  $$\Leftrightarrow \begin{cases} x \ge \dfrac{1 - \sqrt{5}}{2} \\ 2 - x^2 = \left(x - \dfrac{1 - \sqrt{5}}{2}\right)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{1 - \sqrt{5}}{2} \\ 2x^2 - (1 - \sqrt{5})x + \dfrac{(1 - \sqrt{5})^2}{4} - 2 = 0 \quad (5) \end{cases}$$

Giải (5) ta được $x = \dfrac{1 - \sqrt{5} \pm \sqrt{10 + 2\sqrt{5}}}{4}$. Kết hợp với các điều kiện ta được
$$x = \frac{1 - \sqrt{5} + \sqrt{10 + 2\sqrt{5}}}{4}$$
là nghiệm duy nhất của PT đã cho. $\square$

*Nhận xét (Trần Hữu Nam).* Nhiều bạn quên đối chiếu điều kiện dẫn đến thừa nghiệm hoặc đưa về đa thức bậc cao thiếu tự nhiên. Các bạn có lời giải tốt đến từ Hà Nội, Thanh Hóa, Nghệ An, Bến Tre, Bình Phước.

## Bài T6/481
*Giải hệ phương trình*
$$\begin{cases} \dfrac{x + \sqrt{1 + x^2}}{1 + \sqrt{1 + y^2}} = x^2 y \\ 1 + y^4 - \dfrac{4y}{x} + \dfrac{3}{x^4} = 0 \end{cases}.$$

**Lời giải.** ĐK: $x \neq 0$. Ta thấy $x + \sqrt{1 + x^2} > x + |x| \ge 0$ nên từ PT thứ nhất ta có $y > 0$, kết hợp với PT thứ hai suy ra $\dfrac{y}{x} > 0 \Rightarrow x > 0$. Biến đổi PT thứ nhất ta có
$$\frac{1}{x} + \frac{1}{x}\sqrt{1 + \left(\frac{1}{x}\right)^2} = y + y\sqrt{1 + y^2} \Leftrightarrow f\left(\frac{1}{x}\right) = f(y) \quad (*)$$
với $f(t) = t + t\sqrt{1 + t^2}$.

Do $f(t)$ là hàm đồng biến trên $(0; +\infty)$ nên $(*) \Leftrightarrow y = \dfrac{1}{x}$. Biến đổi PT thứ hai về dạng $x^4 + x^4 y^4 - 4x^3 y + 3 = 0$.

Thay $y = \dfrac{1}{x}$ vào PT trên ta được $(x^2 - 2)^2 = 0 \Leftrightarrow x = \sqrt{2}$ vì $x > 0$. Khi đó $y = \dfrac{\sqrt{2}}{2}$.

Vậy HPT có nghiệm duy nhất: $(x; y) = \left(\sqrt{2}; \dfrac{\sqrt{2}}{2}\right)$. $\square$

*Nhận xét (Nguyễn Ngọc Đại).* Một số bạn quên chứng minh $x > 0$ trước khi đưa $\frac{1}{x}$ vào trong căn. Nhiều bạn ở Nghệ An, Bình Phước, Đắk Nông, Hà Nội, Thừa Thiên Huế, Quảng Nam, Nam Định, Thái Bình, Vĩnh Long, Vĩnh Phúc gửi lời giải tốt.

## Bài T7/481
*Cho số nguyên dương $n > 1$. Chứng minh rằng*
$$\frac{2^{2n}}{2\sqrt{n}} < C_{2n}^n < \frac{2^{2n}}{\sqrt{2n + 1}}.$$

**Lời giải.** Đặt $P = \dfrac{1 \cdot 3 \cdot 5 \cdots (2n - 1)}{2 \cdot 4 \cdot 6 \cdots (2n)}$. Dễ thấy $C_{2n}^n = \dfrac{(2n)!}{(n!)^2} = 2^{2n} P$. Ta có
$$1 > \left(1 - \frac{1}{2^2}\right)\left(1 - \frac{1}{4^2}\right) \cdots \left(1 - \frac{1}{(2n)^2}\right) = \frac{(1 \cdot 3) \cdot (3 \cdot 5) \cdots [(2n - 1)(2n + 1)]}{2^2 \cdot 4^2 \cdots (2n)^2} \Rightarrow 1 > (2n + 1)P^2.$$

Từ đó suy ra $P < \dfrac{1}{\sqrt{2n + 1}} \Rightarrow C_{2n}^n < \dfrac{2^{2n}}{\sqrt{2n + 1}}$. Tương tự:
$$1 > \left(1 - \frac{1}{3^2}\right)\left(1 - \frac{1}{5^2}\right) \cdots \left(1 - \frac{1}{(2n - 1)^2}\right) = \frac{(2 \cdot 4) \cdot (4 \cdot 6) \cdots [(2n - 2)(2n)]}{3^2 \cdot 5^2 \cdots (2n - 1)^2} \Rightarrow 1 > \frac{1}{4n P^2}.$$

Từ đó suy ra $P > \dfrac{1}{\sqrt{4n}} \Rightarrow C_{2n}^n > \dfrac{2^{2n}}{2\sqrt{n}}$. $\square$

*Nhận xét (Vũ Đình Hoà).* Bài toán có nhiều cách giải, trong đó có thể dùng quy nạp. Rất nhiều bạn trên cả nước gửi lời giải tốt.

## Bài T8/481
*Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(O)$. $E, F, G$ theo thứ tự là giao điểm của các cặp đường thẳng $(AB, CD)$, $(AD, CB)$, $(AC, BD)$. $K$ là giao điểm của $EF$ và $OG$. Chứng minh rằng $\widehat{AKG} = \widehat{CKG}, \widehat{BKG} = \widehat{DKG}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/figures/hinh-12-t8-481.svg' | relative_url }}" alt="Hình minh họa Bài T8/481">
  <figcaption>Hình minh họa Bài T8/481</figcaption>
</figure>

**Lời giải.** Gọi $M, N, P, Q$ theo thứ tự là tiếp điểm của đường tròn $(O)$ với các cạnh $AB, BC, CD, DA$. Áp dụng định lý Newton cho tứ giác ngoại tiếp $ABCD$ ta được $AC, BD, MP, NQ$ đồng quy tại $G$.

Xét cực – đối cực đối với đường tròn $(O)$. Theo định lý La Hire: $G$ thuộc $MP$ là đường đối cực của điểm $E$ nên đường đối cực của $G$ đi qua $E$. Mặt khác $G$ thuộc $NQ$ là đường đối cực của điểm $F$ nên đường đối cực của $G$ đi qua $F$. Vậy $EF$ là đường đối cực của $G$ đối với $(O)$, suy ra $OG \perp EF$, hay $OK \perp EF$. Từ đó, nếu gọi $L$ là giao điểm của $EF$ và $AC$ thì $(ACGL) = -1$ (hàng điểm điều hoà cơ bản) $\Rightarrow K(ACGL) = -1$, mà $KG \perp KL$ (do $OK \perp EF$), nên $\widehat{AKG} = \widehat{CKG}$.

Chứng minh tương tự ta cũng có $\widehat{BKG} = \widehat{DKG}$. $\square$

*Nhận xét (Hồ Quang Vinh).* Hầu hết lời giải gửi về đều dùng tính chất chùm điều hoà. Nhiều bạn ở Hà Nội, Vĩnh Phúc, Bắc Ninh, Bắc Giang, Hưng Yên, Nam Định, Nghệ An, Quảng Bình, Thừa Thiên Huế, Quảng Nam, Lâm Đồng, Bình Phước, Sóc Trăng, Long An có lời giải tốt.

## Bài T9/481
*Cho ba số thực không âm $x, y, z$ thỏa mãn $2^x + 4^y + 8^z = 4$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $S = \dfrac{x}{6} + \dfrac{y}{3} + \dfrac{z}{2}$.*

**Lời giải.** Đặt $a = 2^x, b = 4^y, c = 8^z$. Ta có $a, b, c \ge 1$ và $a + b + c = 4$.

Chú ý $T = a \cdot b \cdot c = 2^x \cdot 2^{2y} \cdot 2^{3z} = 2^{x + 2y + 3z} = 2^{6S}$. Do đó $S$ đạt giá trị lớn nhất (nhỏ nhất) khi và chỉ khi $T$ đạt giá trị lớn nhất (nhỏ nhất).

- **Giá trị lớn nhất:** Áp dụng bất đẳng thức Cauchy cho ba số thực dương ta có
  $$T = abc \le \left(\frac{a + b + c}{3}\right)^3 = \left(\frac{4}{3}\right)^3 \Rightarrow S \le \frac{1}{6}\log_2\left(\frac{4}{3}\right)^3 = \frac{1}{2}\log_2\frac{4}{3}.$$
  Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{4}{3} \Leftrightarrow x = 2y = 3z = \log_2\dfrac{4}{3}$.
- **Giá trị nhỏ nhất:** Nhận xét: nếu $p \ge 1, q \ge 1$ là các số thực thì $(p - 1)(q - 1) \ge 0 \Rightarrow pq \ge p + q - 1 \; (*)$. Áp dụng nhận xét $(*)$ ta có
  $$T = abc \ge (a + b - 1)c \ge a + b - 1 + c - 1 = 2 \Rightarrow 6S \ge 1 \Rightarrow S \ge \frac{1}{6}.$$
  Đẳng thức xảy ra khi và chỉ khi $(a, b, c)$ là một hoán vị của $(1, 1, 2) \Leftrightarrow (x, 2y, 3z)$ hay là một hoán vị của $(0, 0, 1) \Leftrightarrow (x, y, z) \in \left\{(1, 0, 0), \left(0, \dfrac{1}{2}, 0\right), \left(0, 0, \dfrac{1}{3}\right)\right\}$.

Vậy giá trị lớn nhất của $S$ bằng $\dfrac{1}{2}\log_2\dfrac{4}{3}$, giá trị nhỏ nhất của $S$ bằng $\dfrac{1}{6}$. $\square$

*Nhận xét (Nguyễn Minh Đức).* Bài toán cơ bản, hay; nhiều bạn ở Bắc Giang, Hưng Yên, Vĩnh Phúc, Thanh Hóa, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Long An gửi lời giải tốt.

## Bài T10/481
*Tìm tất cả các cặp số tự nhiên $(m, n)$ sao cho $2^m \cdot 3^n - 1$ là số chính phương.*

**Lời giải (Dương Thành Đạt, 11 Toán 1, THPT chuyên Hưng Yên, Hưng Yên).** Ta có $2^m \cdot 3^n - 1 = x^2 \; (x \in \mathbb{N}) \Leftrightarrow x^2 + 1 = 2^m \cdot 3^n$ (1).

- Với $n \ge 1$: Khi đó $x^2 + 1 \equiv 0 \pmod 3 \Rightarrow x^2 \equiv -1 \pmod 3$. Điều này không xảy ra vì $x^2 \equiv 0$ hoặc $x^2 \equiv 1 \pmod 3$. Vậy $n < 1 \Rightarrow n = 0$. Khi đó (1) trở thành $x^2 + 1 = 2^m$.
- Với $m \ge 2$ thì $x^2 + 1 \equiv 0 \pmod 4 \Rightarrow x^2 \equiv -1 \pmod 4$, không xảy ra vì $x^2 \equiv 0$ hoặc $x^2 \equiv 1 \pmod 4$. Vậy $m \in \{0, 1\}$.
- Với $m = 1$, $x^2 + 1 = 2 \Rightarrow x = 1$, thoả mãn.
- Với $m = 0$, $x^2 + 1 = 1 \Rightarrow x = 0$, thoả mãn.

Đáp số: $(m, n) = (0, 0)$ và $(m, n) = (1, 0)$. $\square$

*Nhận xét (Đặng Hùng Thắng).* Nhiều bạn ở Vĩnh Long, Nam Định, Vĩnh Phúc, Thanh Hóa, Quảng Nam, Nghệ An, Bình Phước gửi lời giải tốt.

## Bài T11/481
*Cho dãy số $(u_n)$ thỏa mãn*
$$\begin{cases} u_1 = 0 \\ \log_{\frac{1}{4}} u_{n+1} = \left(\dfrac{1}{4}\right)^{u_n}, \forall n \in \mathbb{N}^* \end{cases}.$$
*Chứng minh rằng dãy số có giới hạn hữu hạn và tìm giới hạn đó khi $n$ dần đến vô cực.*

**Lời giải (Theo đa số các bạn).** Từ giả thiết đã cho, suy ra $u_n > 0, n = 2, 3, \dots$. Tiếp theo, ta chứng minh $u_n < \dfrac{1}{2}, \forall n \in \mathbb{N}^*$.

- Với $n = 1$ thì $u_1 = 0 < \dfrac{1}{2}$.
- Giả sử $u_k < \dfrac{1}{2}$ thì từ $\log_{\frac{1}{4}} u_{k+1} = \left(\dfrac{1}{4}\right)^{u_k} > \left(\dfrac{1}{4}\right)^{\frac{1}{2}} = \dfrac{1}{2}$, suy ra $u_{k+1} < \left(\dfrac{1}{4}\right)^{\frac{1}{2}} = \dfrac{1}{2}$.

Xét hàm số $f(x) = \left(\dfrac{1}{4}\right)^x - \log_{\frac{1}{4}} x$, với $x \in \left(0; \dfrac{1}{2}\right]$. Khi đó
$$f'(x) = \left(\frac{1}{4}\right)^x \ln\frac{1}{4} - \frac{1}{x \ln\frac{1}{4}} > \ln\frac{1}{4} - \frac{1}{x \ln\frac{1}{4}} > \frac{2}{\ln\frac{1}{4}} - \frac{1}{x \ln\frac{1}{4}} > \frac{1}{x \ln\frac{1}{4}} - \frac{1}{x \ln\frac{1}{4}} = 0, \quad \forall x \in \left(0; \frac{1}{2}\right].$$

Vậy $f(x)$ là hàm đồng biến trong $\left(0; \dfrac{1}{2}\right]$ nên $f(x) < f\left(\dfrac{1}{2}\right) = 0, \forall x \in \left(0; \dfrac{1}{2}\right)$. Từ đây suy ra $u_{n+1} > u_n$, tức $(u_n)$ là dãy tăng và bị chặn trên nên có giới hạn hữu hạn, giả sử là $a$. Khi đó, chuyển qua giới hạn, ta thu được $\log_{\frac{1}{4}} a = \left(\dfrac{1}{4}\right)^a \Leftrightarrow a = \dfrac{1}{2}$, do $f(x)$ là hàm đồng biến trong $\left(0; \dfrac{1}{2}\right]$ nên nghiệm đó là duy nhất. $\square$

*Nhận xét (Nguyễn Văn Mậu).* Một số bạn tìm giới hạn thông qua tính chất hàm ngược. Nhiều bạn ở Bắc Giang, Bến Tre, Bình Phước, Hưng Yên, Thừa Thiên Huế, Long An, Nam Định, Quảng Nam, Nghệ An, Vĩnh Phúc có lời giải đúng.

## Bài T12/481
*Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $(O_B), (O_C)$ theo thứ tự là các đường tròn mixtilinear ứng với các đỉnh $B, C$ (đường tròn mixtilinear ứng với đỉnh $B$ là đường tròn tiếp xúc với hai cạnh $BA, BC$ đồng thời tiếp xúc trong với đường tròn $(O)$). $M, N$ theo thứ tự là tiếp điểm của $(O)$ và $(O_B), (O_C)$. $(M), (N)$ theo thứ tự là các đường tròn có tâm là $M, N$ và tiếp xúc với $AC, AB$. Chứng minh rằng tâm vị tự ngoài của $(M), (N)$ thuộc $BC$.*

**Lời giải.** Ta cần có hai bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$ không cân tại $A$, $(O)$ là đường tròn ngoại tiếp, $I$ là tâm đường tròn nội tiếp. $(O_B), (O_C)$ theo thứ tự là các đường tròn mixtilinear ứng với các đỉnh $B, C$. $M, N$ theo thứ tự là tiếp điểm của $(O)$ và $(O_B), (O_C)$. Khi đó $AI, BN, CM$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/figures/hinh-13-t12-481-bode1.svg' | relative_url }}" alt="Hình 1 minh họa Bổ đề 1 Bài T12/481">
  <figcaption>Hình 1 (Bổ đề 1 — Bài T12/481)</figcaption>
</figure>

*Chứng minh.* Gọi $S$ là giao điểm của $BN$ và $CM$; $P, Q$ theo thứ tự là giao điểm thứ hai của $MI, NI$ và $(O)$; $I_A$ là tâm đường tròn bàng tiếp ứng với đỉnh $A$ của tam giác $ABC$ (h.1).

Dễ thấy $P, Q$ theo thứ tự là trung điểm của các cung $\widehat{ABC}, \widehat{ACB}$. Do đó $I_A = BP \cap CQ$. Từ đó, chú ý rằng $S = BN \cap CM$; $I = PM \cap QN$, áp dụng định lí Pascal cho sáu điểm $\binom{BQM}{CPN}$, suy ra $S, I, I_A$ thẳng hàng. Kết hợp với $A, I, I_A$ thẳng hàng, suy ra $S, I, A$ thẳng hàng. Nói cách khác $AI, BN, CM$ đồng quy.

**Bổ đề 2.** *Nếu $S_1, S_2, S_3$ theo thứ tự là tâm vị tự ngoài của các cặp đường tròn $(O_2), (O_3)$; $(O_3), (O_1)$; $(O_1), (O_2)$ thì $S_1, S_2, S_3$ thẳng hàng.*

(Bổ đề trên rất quen thuộc, không trình bày cách chứng minh ở đây.)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/figures/hinh-14-t12-481-hinh2.svg' | relative_url }}" alt="Hình 2 minh họa Bài T12/481">
  <figcaption>Hình 2 (Bài T12/481)</figcaption>
</figure>

*Trở lại giải bài toán T12/481.* Gọi $S$ là giao điểm của $BN$ và $CM$; $H, K$ theo thứ tự là hình chiếu của $S$ trên $AB, AC$ (h.2).

Theo bổ đề 1, $S, A, I$ thẳng hàng. Do đó $AS$ là phân giác của $\widehat{HAK}$. Vậy đường tròn $(S)$, tâm $S$, bán kính $SH = SK$, tiếp xúc với $AH, AK$. Từ đó, chú ý rằng $B$ là tâm vị tự ngoài của $(N), (S)$ và $C$ là tâm vị tự ngoài của $(S), (M)$, theo bổ đề 2, suy ra tâm vị tự ngoài của $(M), (N)$ thuộc $BC$. $\square$

*Nhận xét (Nguyễn Minh Hà).* Chỉ có năm bạn tham gia giải bài toán này: Chu Thị Ngân (Bắc Giang), Lê Tiến Đạt (Thanh Hóa), Lê Hà Khiêm (Quảng Nam), Võ Minh Quân (Lâm Đồng), Phạm Quý Lộc (Long An).

## Bài L1/481
*Hai vật nhỏ có khối lượng lần lượt là $m_1$ và $m_2$ với $m_1 = 3m_2$ đang dao động điều hòa cùng biên độ $10\text{ cm}$ trên hai đường thẳng cùng song song với trục $Ox$ và có hình chiếu của vị trí cân bằng lên trục $Ox$ trùng với $O$. Thời điểm ban đầu, vật $m_1$ có li độ $5\sqrt{3}\text{ cm}$ và đang chuyển động nhanh dần còn vật $m_2$ đi qua vị trí cân bằng theo chiều âm. Biết hình chiếu của chúng lên trục $Ox$ gặp nhau lần đầu ở vị trí có tọa độ $-5\text{ cm}$ và đang chuyển động ngược chiều nhau. Tính tỉ số giữa động năng của vật $m_1$ và của vật $m_2$ tại thời điểm hình chiếu của chúng trên trục $Ox$ gặp nhau lần thứ $2017$.*

**Lời giải.** Thời điểm gặp nhau ở vị trí $x = -5\text{cm}$: $t = \dfrac{T_1}{4} = \dfrac{5T_2}{12}$ suy ra $\dfrac{\omega_2}{\omega_1} = \dfrac{5}{3}$.

Áp dụng công thức $A^2 = x^2 + \dfrac{v^2}{\omega^2}$ nên khi gặp nhau ta có: $\dfrac{v_1}{v_2} = \dfrac{3}{5}$.

Tỉ số động năng của $2$ vật khi hình chiếu của chúng gặp nhau lần thứ $2017$ là:
$$\frac{W_{d1}}{W_{d2}} = \frac{m_1 v_1^2}{m_2 v_2^2} = \frac{27}{25}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang).* Có hai bạn có lời giải đúng: Nguyễn Lê Sơn (Vĩnh Phúc), Nguyễn Đặng Sơn (Hải Dương).

## Bài L2/481
*Cho mạch điện RLC mắc nối tiếp, trong đó $R^2 C < 2L$. Đặt vào hai đầu đoạn mạch điện áp xoay chiều $u = U\sqrt{2}\cos 2\pi f t$, trong đó $U$ có giá trị không đổi, $f$ có thể thay đổi được. Khi $f = f_1$ thì điện áp hiệu dụng trên tụ có giá trị cực đại, mạch tiêu thụ công suất bằng $75\%$ công suất cực đại. Khi tần số của dòng điện là $f_2 = f_1 + 100\text{ Hz}$ thì điện áp hiệu dụng trên cuộn cảm thuần có giá trị cực đại. Để điện áp hiệu dụng trên điện trở đạt cực đại thì tần số của dòng điện phải bằng bao nhiêu?*

**Lời giải.** Vì $\mathscr{P} = 0{,}75 \mathscr{P}_{\max} \Leftrightarrow R I^2 = 0{,}75 \dfrac{U^2}{R} \Rightarrow \dfrac{RU^2}{R^2 + (Z_{L1} - Z_{C1})^2} = 0{,}75 \dfrac{U^2}{R}$
$$\Rightarrow 3R^2 + 3(Z_{L1} - Z_{C1})^2 = 4R^2 \Rightarrow R^2 = 3(Z_{L1} - Z_{C1})^2. \quad (1)$$

Khi $U_{C\max}$: $2\pi f_1 = \sqrt{\dfrac{L}{C} - \dfrac{R^2}{2}} \cdot \dfrac{1}{L}$ *(trên bản in: $2\pi f_1 = \frac{1}{L}\sqrt{\frac{L}{C} - \frac{R^2}{2}}$)* (2).

Khi $U_{L\max}$: $2\pi f_2 = \dfrac{1}{C\sqrt{\dfrac{L}{C} - \dfrac{R^2}{2}}}$. (3)

Từ (2) $\Rightarrow Z_{L1}^2 = Z_{C1} \cdot Z_{L1} - \dfrac{R^2}{2}$. (4)

Từ (1) và (4) $\Rightarrow 3(Z_{L1} - Z_{C1})^2 = 2Z_{L1}(Z_{C1} - Z_{L1}) \Rightarrow 3Z_{C1} = 5Z_{L1} \Rightarrow \dfrac{1}{LC} = \dfrac{5}{3}\omega_1^2 \Rightarrow \omega_0^2 = \dfrac{5}{3}\omega_1^2$. (5)

Từ (2) và (3) $\Rightarrow \dfrac{1}{LC} = 4\pi^2 f_1 f_2 \Rightarrow \omega_0^2 = \omega_1 \omega_2$. (6)

Từ (5) và (6) $\Rightarrow \omega_2 = \dfrac{5}{3}\omega_1 \Rightarrow f_2 = \dfrac{5}{3}f_1$. Theo đề bài: $f_2 = f_1 + 100 \Rightarrow f_1 = 150\text{ Hz} \Rightarrow f_0 = 50\sqrt{15}\text{ Hz}$. $\square$

*Nhận xét (Đinh Thị Thái Quỳnh).* Chúc mừng hai bạn có lời giải đúng: Lê Tiến Đạt, Vũ Thị Diệp (12 Toán 2, THPT chuyên Lê Hồng Phong, TP. Nam Định).
