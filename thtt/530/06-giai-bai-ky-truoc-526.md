---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/526 – T12/526, L1/526 – L2/526)"
slug: "06-giai-bai-ky-truoc-526"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 530
month: 8
year: 2021
magazine_pages: "25–33"
pages: "25–33"
lang: vi
permalink: /thtt/530/06-giai-bai-ky-truoc-526/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Biểu trưng mục Giải bài kỳ trước">
</figure>

## Bài T1/526 (Lớp 6)

**Đề bài.** Cho hai số $m, n$ nguyên dương và nguyên tố cùng nhau thỏa mãn $m + n = 90$. Tìm giá trị lớn nhất của tích $mn$.

**Lời giải.** Do $m+n=90$ và $(m,n)=1$ nên $m, n$ đều là số lẻ. Giả sử $m > n$, đặt $m - n = 2k$ ($k \in \mathbb{N}^*$). Nếu $k=1$ thì $m=46, n=44$ (loại vì không nguyên tố cùng nhau), suy ra $k \ge 2$.
- **Cách 1:** Từ $m+n=90$ và $m-n=2k$ suy ra $m = 45+k, n = 45-k$. Do đó $T = mn = 45^2 - k^2$ đạt cực đại khi $k$ nhỏ nhất, tức $k = 2$, ứng với $m = 47, n = 43$ và $T_{\max} = 47 \cdot 43 = 2021$.
- **Cách 2:** Ta có $4T = (m+n)^2 - (m-n)^2 = 90^2 - (m-n)^2$. Vì $m - n \ge 4$ nên $T$ lớn nhất khi $m - n = 4$, tức $(m; n) \in \{(47; 43), (43; 47)\}$ và $T_{\max} = 2021$.

*Người chấm & nhận xét:* **Nguyễn Việt Hải** *(nhiều học sinh tại Vĩnh Phúc, Nghệ An, Sóc Trăng có lời giải tốt).*

## Bài T2/526 (Lớp 7)

**Đề bài.** Tìm tất cả các số nguyên dương $n$ sao cho $n^{2021} + n + 1$ là số nguyên tố. *(Bản in đề nhầm mã là T2/525).*

**Lời giải.** Với $n = 1$ ta có $1^{2021} + 1 + 1 = 3$ là số nguyên tố. Với $n \ge 2$, phân tích:
$$n^{2021} + n + 1 = n^2(n^{2019} - 1) + (n^2 + n + 1).$$
Vì $n^{2019} - 1 = (n^3)^{673} - 1$ chia hết cho $n^3 - 1 = (n-1)(n^2+n+1)$, nên $n^{2021}+n+1$ chia hết cho $n^2+n+1 > 1$ và lớn hơn $n^2+n+1$, suy ra là hợp số. Vậy giá trị duy nhất thỏa mãn là $n = 1$.

*Người chấm & nhận xét:* **Vũ Đình Hòa** *(nhiều học sinh tại Nghệ An, Điện Biên, Bình Định, Hà Nội, Sóc Trăng có đáp số đúng).*

## Bài T3/526

**Đề bài.** Giải phương trình $x^4 - 6x - 1 = 2(x+4)\sqrt{2x^3 + 8x^2 + 6x + 1}$.

**Lời giải.** Điều kiện: $2x^3 + 8x^2 + 6x + 1 \ge 0 \quad (1)$. Biến đổi phương trình bằng cách cộng hai vế với $2x^3 + 9x^2 + 14x + 17$:
$$(x^2 + x + 4)^2 = \left(x + 4 + \sqrt{2x^3 + 8x^2 + 6x + 1}\right)^2$$
$$\Leftrightarrow \left(x^2 - \sqrt{2x^3 + 8x^2 + 6x + 1}\right)\left(x^2 + 2x + 8 + \sqrt{2x^3 + 8x^2 + 6x + 1}\right) = 0.$$
Vì $x^2 + 2x + 8 = (x+1)^2 + 7 > 0$ nên phương trình tương đương với $x^2 = \sqrt{2x^3 + 8x^2 + 6x + 1}$, tức:
$$x^4 - 2x^3 - 8x^2 - 6x - 1 = 0 \Leftrightarrow (x+1)^2(x^2 - 4x - 1) = 0 \Leftrightarrow x = -1 \text{ hoặc } x = 2 \pm \sqrt{5}.$$
Cả ba nghiệm đều thỏa mãn $(1)$. Tập nghiệm là $\{-1;\; 2 - \sqrt{5};\; 2 + \sqrt{5}\}$.

*Người chấm & nhận xét:* **Nguyễn Anh Dũng** *(nhiều học sinh tại Phú Thọ, Hưng Yên, Sóc Trăng, Nghệ An, Hà Nội giải tốt).*

## Bài T4/526

**Đề bài.** Cho tam giác nhọn $ABC$ có $AB + AC = 2BC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Gọi $M$ là điểm chính giữa của cung lớn $BC$. Đường thẳng $MI$ cắt đường tròn ngoại tiếp tam giác $BIC$ tại $N$. Đường thẳng $OI$ cắt $BC$ tại $P$. Chứng minh rằng đường thẳng $PN$ tiếp xúc với đường tròn ngoại tiếp tam giác $BIC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-06-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/526">
  <figcaption>Hình vẽ Bài T4/526</figcaption>
</figure>

**Lời giải.** Gọi $D$ là điểm chính giữa cung nhỏ $BC$, khi đó $DB = DI = DC$ nên $D$ là tâm đường tròn ngoại tiếp $\triangle BIC$. Áp dụng định lí Ptolemy cho tứ giác nội tiếp $ABDC$:
$$AB \cdot CD + AC \cdot BD = AD \cdot BC \Rightarrow (AB + AC)DI = BC \cdot DA.$$
Kết hợp với $AB + AC = 2BC$ suy ra $DA = 2DI$, tức $I$ là trung điểm $AD$, do đó $\widehat{AIO} = 90^\circ$.

Gọi $J$ là trung điểm $BC$, ta có $M, O, J, D$ thẳng hàng và $MD \perp BC$. Do $MD$ là đường kính của $(O)$ nên $MB \perp DB$, suy ra $MB$ tiếp xúc với $(D)$. Theo phương tích và hệ thức lượng trong $\triangle MBD$ vuông tại $B$:
$$MI \cdot MN = MB^2 = MJ \cdot MD \Rightarrow \text{tứ giác } IJDN \text{ nội tiếp } (1).$$
Lại có $PI \perp DI$ nên tứ giác $PIJD$ nội tiếp $(2)$. Từ $(1)$ và $(2)$ suy ra $5$ điểm $P, I, J, D, N$ cùng thuộc đường tròn đường kính $PD$, nên $PN \perp DN$. Vậy $PN$ là tiếp tuyến của đường tròn $(D)$ ngoại tiếp $\triangle BIC$.

*Người chấm & nhận xét:* **Nguyễn Thanh Hồng** *(nhiều học sinh tại Nghệ An, Hưng Yên, Hà Tĩnh, Hà Nội, Sóc Trăng có lời giải tốt).*

## Bài T5/526

**Đề bài.** Xác định tất cả các cặp số nguyên $(a; b)$ sao cho hệ phương trình
$$\begin{cases} x^2 + 2ax - 3a - 1 = 0 \quad (1) \\ y^2 - 2by + x = 0 \quad (2) \end{cases}$$
có đúng $3$ nghiệm thực $(x; y)$ phân biệt.

**Lời giải.** Để hệ có $3$ nghiệm phân biệt thì $(1)$ phải có $2$ nghiệm phân biệt $x_1 < x_2$, tức $\Delta'_x = a^2 + 3a + 1 > 0$, với $x_1 = -a - \sqrt{a^2+3a+1}$ và $x_2 = -a + \sqrt{a^2+3a+1}$. Thay vào $(2)$ được hai phương trình ẩn $y$: $y^2 - 2by + x_1 = 0 \ (3)$ và $y^2 - 2by + x_2 = 0 \ (4)$ với $\Delta'_3 = b^2 - x_1 > \Delta'_4 = b^2 - x_2$.

Do $\Delta'_3 > \Delta'_4$, để hệ có đúng $3$ nghiệm thì $(3)$ có $2$ nghiệm phân biệt và $(4)$ có nghiệm kép, nghĩa là $b^2 = x_2 = -a + \sqrt{a^2+3a+1}$. Khi đó $a^2 + 3a + 1 = c^2$ ($c \in \mathbb{N}^*$), suy ra:
$$(2a+3)^2 - (2c)^2 = 5 \Leftrightarrow (2a+2c+3)(2a-2c+3) = 5.$$
Vì $c \in \mathbb{N}^*$ nên $2a+2c+3 > 2a-2c+3$. Xét hai trường hợp phân tích $5 = 5 \cdot 1 = (-1)(-5)$ thu được:
- $a = 0, c = 1 \Rightarrow b^2 = 1 \Rightarrow b = \pm 1$ *(lưu ý bản in ghi nhầm $b^2 = 0$ trong lời giải nhưng kết luận đúng $(0; 1), (0; -1)$)*.
- $a = -3, c = 1 \Rightarrow b^2 = 4 \Rightarrow b = \pm 2$.

Vậy các cặp số nguyên $(a; b)$ cần tìm là $(0; 1), (0; -1), (-3; 2), (-3; -2)$.

*Người chấm & nhận xét:* **Phạm Thị Bạch Ngọc** *(tuyên dương các học sinh tại Phú Thọ, Hà Nội, Sóc Trăng).*

## Bài T6/526

**Đề bài.** Cho ba số thực dương $a, b, c$. Chứng minh rằng:
$$\frac{(a-b)^2}{(b+c)(c+a)} + \frac{(b-c)^2}{(c+a)(a+b)} + \frac{(c-a)^2}{(a+b)(b+c)} \ge \frac{3(a^2+b^2+c^2)}{(a+b+c)^2} - 1.$$

**Lời giải.** Vì $a, b, c > 0$ nên $(a+b+c)^2 = a^2 + b^2 + c^2 + 2(ab+bc+ca) > c^2 + ab + bc + ca = (b+c)(c+a)$. Do đó:
$$\frac{(a-b)^2}{(b+c)(c+a)} \ge \frac{(a-b)^2}{(a+b+c)^2}.$$
Tương tự cho hai phân thức còn lại rồi cộng vế theo vế:
$$\text{VT} \ge \frac{(a-b)^2 + (b-c)^2 + (c-a)^2}{(a+b+c)^2} = \frac{3(a^2+b^2+c^2) - (a+b+c)^2}{(a+b+c)^2} = \frac{3(a^2+b^2+c^2)}{(a+b+c)^2} - 1.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Người chấm & nhận xét:* **Nguyễn Minh Đức** *(nhiều học sinh trên cả nước có lời giải tốt).*

## Bài T7/526

**Đề bài.** Cho tam giác $ABC$ có độ dài các đường cao là $h_a, h_b, h_c$ và nửa chu vi $p$ thỏa mãn hệ thức $h_a^2 + h_b^2 + h_c^2 = p^2$. Chứng minh rằng tam giác $ABC$ đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-06-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/526">
  <figcaption>Hình vẽ Bài T7/526</figcaption>
</figure>

**Lời giải.** Ta chứng minh bất đẳng thức $h_a^2 + h_b^2 + h_c^2 \le p^2 \quad (*)$, dấu bằng khi và chỉ khi $\triangle ABC$ đều.
- **Chứng minh 1 (hình học):** Dựng $\overrightarrow{CD} = 2\overrightarrow{HA}$ và $AE \perp CD$. Khi đó $CE = HA = \frac{CD}{2}$ nên $\triangle ACD$ cân tại $A$, $AD = AC$. Theo định lí Pythagore:
$$BC^2 + CD^2 = BD^2 \le (AB + AD)^2 = (AB + AC)^2 \Rightarrow 4h_a^2 \le (b+c)^2 - a^2 \Rightarrow h_a^2 \le \frac{(b+c)^2 - a^2}{4}.$$
Cộng ba bất đẳng thức tương tự ta được $h_a^2 + h_b^2 + h_c^2 \le \frac{(a+b+c)^2}{4} = p^2$.
- **Chứng minh 2 (đại số):** Đặt $x = a+b-c, y = b+c-a, z = a+c-b > 0$, ta có $a = \frac{x+z}{2}, b = \frac{x+y}{2}, c = \frac{y+z}{2}$, $2p = x+y+z$, và $S = \frac{\sqrt{(x+y+z)xyz}}{4}$. Do $\frac{4}{(x+y)^2} \le \frac{1}{xy}$, ta có:
$$h_a^2 + h_b^2 + h_c^2 = 4S^2\left(\frac{1}{a^2}+\frac{1}{b^2}+\frac{1}{c^2}\right) = \frac{(x+y+z)xyz}{4}\left(\frac{4}{(x+y)^2}+\frac{4}{(x+z)^2}+\frac{4}{(y+z)^2}\right)$$
$$\le \frac{(x+y+z)xyz}{4}\left(\frac{1}{xy}+\frac{1}{xz}+\frac{1}{yz}\right) = \frac{(x+y+z)^2}{4} = p^2.$$
Dấu bằng xảy ra khi và chỉ khi $x = y = z$, tức $\triangle ABC$ đều.

*Người chấm & nhận xét:* **Tạ Duy Phượng** *(đông đảo học sinh THCS và THPT giải đúng).*

## Bài T8/526

**Đề bài.** Cho hình chóp tam giác $S.ABC$ có đáy là tam giác vuông tại $A$ và $AC > AB$, $AM$ là trung tuyến. Gọi $I$ là tâm đường tròn nội tiếp đáy. Giả sử $IM$ vuông góc với $BI$. Tính giá trị biểu thức
$$T = \frac{V_{S.AIB}}{V_{S.AIC}} + \frac{V_{S.AIC}}{V_{S.BIC}} + \frac{V_{S.BIC}}{V_{S.AIB}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-06-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/526">
  <figcaption>Hình vẽ Bài T8/526</figcaption>
</figure>

**Lời giải.** Gọi $D = BI \cap AC$. Ta có $\widehat{DIC} = \widehat{IBC} + \widehat{ICB} = 45^\circ$, mà $\widehat{BIM} = 90^\circ$ nên $\widehat{MIC} = 45^\circ$. Suy ra $\triangle MIC = \triangle DIC$ (g.c.g) $\Rightarrow MC = CD$. Theo tính chất đường phân giác $BD$:
$$\frac{MC}{BC} = \frac{CD}{BC} = \frac{AD}{AB} = \frac{AC}{BC+AB} = \frac{1}{2} \Rightarrow BC + AB = 2AC \quad (1).$$
Mặt khác $AC^2 = BC^2 - AB^2 = (BC+AB)(BC-AB) = 2AC(BC-AB) \Rightarrow AC = 2(BC-AB) \quad (2)$. Từ $(1)$ và $(2)$ suy ra $\frac{AC}{BC} = \frac{4}{5}$, $\frac{AB}{BC} = \frac{3}{5}$, $\frac{AB}{AC} = \frac{3}{4}$.

Kẻ $SH \perp (ABC)$ và gọi $r$ là bán kính đường tròn nội tiếp $\triangle ABC$, khi đó tỉ số thể tích bằng tỉ số diện tích đáy tương ứng (tỉ lệ với $AB, AC, BC$):
$$T = \frac{AB}{AC} + \frac{AC}{BC} + \frac{BC}{AB} = \frac{3}{4} + \frac{4}{5} + \frac{5}{3} = \frac{193}{60}.$$

*Người chấm & nhận xét:* **Hồ Quang Vinh** *(tất cả lời giải gửi về đều có đáp số đúng).*

## Bài T9/526

**Đề bài.** Cho $a, b, c$ là độ dài ba cạnh của tam giác và $n \in \mathbb{N}^*$. Chứng minh rằng:
$$\frac{a^n}{(b+c)^n - a^n} + \frac{b^n}{(c+a)^n - b^n} + \frac{c^n}{(a+b)^n - c^n} \ge \frac{3}{2^n - 1}.$$

**Lời giải.**
- **Cách 1 (Ngô Văn Thái):** Trừ $\frac{1}{2^n-1}$ ở mỗi phân thức, bất đẳng thức tương đương với:
$$\frac{2^n a^n - (b+c)^n}{(b+c)^n - a^n} + \frac{2^n b^n - (c+a)^n}{(c+a)^n - b^n} + \frac{2^n c^n - (a+b)^n}{(a+b)^n - c^n} \ge 0 \quad (2).$$
Giả sử $a \ge b \ge c > 0$. Khi đó $2^n a^n - (b+c)^n \ge 0 \ge 2^n c^n - (a+b)^n$ và $0 < (b+c)^n - a^n \le (c+a)^n - b^n \le (a+b)^n - c^n$. Suy ra:
$$\text{VT}(2) \ge \frac{\left[2^n a^n - (b+c)^n\right] + \left[2^n b^n - (c+a)^n\right] + \left[2^n c^n - (a+b)^n\right]}{(c+a)^n - b^n}.$$
Tử số viết lại thành $\left[2^{n-1}(a^n+b^n)-(a+b)^n\right] + \left[2^{n-1}(b^n+c^n)-(b+c)^n\right] + \left[2^{n-1}(c^n+a^n)-(c+a)^n\right] \ge 0$ theo BĐT trung bình lũy thừa. Đẳng thức xảy ra khi $a = b = c$.
- **Cách 2 (Nguyễn Quang Huy):** Chứng minh bằng quy nạp BĐT phụ $x^n + y^n \ge \frac{(x+y)^n}{2^{n-1}}$ với $x, y > 0, n \in \mathbb{N}^*$. Áp dụng Cauchy–Schwarz dạng Engel rồi thay $(b+c)^n \le 2^{n-1}(b^n+c^n)$ và tương tự cho $b, c$:
$$\text{VT} \ge \frac{(a^n+b^n+c^n)^2}{\sum a^n(b+c)^n - \sum a^{2n}} \ge \frac{3(a^nb^n+b^nc^n+c^na^n)}{(2^n-1)(a^nb^n+b^nc^n+c^na^n)} = \frac{3}{2^n-1}.$$

*Người chấm & nhận xét:* **Trần Hữu Nam** *(biểu dương nhiều học sinh từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Phú Thọ, Hưng Yên, Quảng Bình, Sóc Trăng, Đồng Tháp, Bà Rịa – Vũng Tàu).*

## Bài T10/526

**Đề bài.** Với mỗi số nguyên dương $n$, đặt $S_n = \sum_{k=1}^n \left[\sqrt{k^2 + 4\sqrt{k^2 + 2k + 2}}\right]$, trong đó $[x]$ là số nguyên lớn nhất không vượt quá $x$. Tìm tất cả các số nguyên dương $n$ để $S_n$ là lũy thừa của một số nguyên tố.

**Lời giải.** Dễ chứng minh với mọi $k \ge 1$ thì $k + 2 < \sqrt{k^2 + 4\sqrt{k^2 + 2k + 2}} < k + 3$, suy ra mỗi số hạng bằng $k + 2$. Do đó:
$$S_n = \sum_{k=1}^n (k+2) = \frac{n(n+5)}{2} = p^m \Rightarrow n(n+5) = 2p^m.$$
Với $n = 1$ ta có $S_1 = 3$ (thỏa mãn). Xét $n > 1$:
- **TH1:** $n = 2p^a, n+5 = p^b$ ($a+b = m$). Suy ra $5 = p^a(p^{b-a} - 2)$. Nếu $a > 0$ thì $p^a = 5, p^{b-a} = 3$ (vô lí). Do đó $a = 0 \Rightarrow n = 2$ (thử lại $S_2 = 7$, thỏa mãn).
- **TH2:** $n = p^a, n+5 = 2p^b$ ($a+b = m$). Nếu $b \ge a$ thì $5 = p^a(2p^{b-a} - 1)$, vì $n > 1$ nên $a > 0 \Rightarrow p = 5, a = b = 1 \Rightarrow n = 5$ (thử lại $S_5 = 25 = 5^2$, thỏa mãn). Nếu $a > b$ thì $5 = p^b(2 - p^{a-b}) \le 0$ (vô lí).

Vậy có $3$ giá trị thỏa mãn là $n \in \{1, 2, 5\}$.

*Người chấm & nhận xét:* **Đặng Hùng Thắng** *(biểu dương các bạn ở Hà Nội, Đồng Tháp, Bình Định, Vĩnh Phúc).*

## Bài T11/526

**Đề bài.** Tìm tất cả các hàm số $f: \mathbb{Z} \to \mathbb{Z}$ thỏa mãn $f(x + f(y)) = f(x), \forall x, y \in \mathbb{Z} \quad (1)$.

**Lời giải.** Mọi hàm hằng $f(x) \equiv C$ ($C \in \mathbb{Z}$) đều thỏa mãn. Xét $f$ không là hàm hằng. Từ $(1)$ với mỗi $y$ cố định, $f(x \pm f(y)) = f(x) \Leftrightarrow f(x + |f(y)|) = f(x), \forall x \in \mathbb{Z}$, nên $f$ là hàm tuần hoàn trên $\mathbb{Z}$. Gọi $q \in \mathbb{Z}^+$ ($q \ge 2$) là chu kỳ cơ sở của $f$. Mọi chu kỳ dương $a$ của $f$ đều phải chia hết cho $q$ (nếu $a = mq + r$ với $0 < r < q$ thì $r$ cũng là chu kỳ, mâu thuẫn tính nhỏ nhất của $q$). Do đó $q \mid f(y)$ với mọi $y \in \mathbb{Z}$.

Đặt $f(k) = qa_k$ với $a_k \in \mathbb{Z}$ ($k = 0, 1, \dots, q-1$). Các hàm thỏa mãn là $f(x) \equiv C$ ($C \in \mathbb{Z}$) và các hàm tuần hoàn chu kỳ $q \ge 2$ xác định bởi $f(x) = qa_k$ khi $x \equiv k \pmod{q}$ ($a_k \in \mathbb{Z}$ tùy ý).

*Người chấm & nhận xét:* **Nguyễn Văn Mậu** *(tuyên dương các bạn tại Bà Rịa – Vũng Tàu, Vĩnh Phúc, Hà Tĩnh, Hưng Yên).*

## Bài T12/526

**Đề bài.** Cho tam giác nhọn $ABC$, $(O; R)$ là đường tròn ngoại tiếp. Đường cao $AD = \sqrt{2}R$. Gọi $M, N$ theo thứ tự là giao điểm của $AB, AC$ và đường tròn đường kính $AD$. $P$ là giao điểm thứ hai của $(O; R)$ và đường tròn đường kính $AD$. $Q$ là điểm đối xứng của $P$ qua $MN$. Chứng minh rằng:
a) $2S_{AMN} = S_{ABC}$.
b) $\widehat{BQN} = \widehat{CQM} = \frac{\pi}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-06-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/526">
  <figcaption>Hình vẽ Bài T12/526</figcaption>
</figure>

**Lời giải.**
a) Gọi $K$ là giao điểm thứ hai của $AO$ và $(O)$. Hai tam giác $AMN$ và $ABC$ đồng dạng ngược hướng với tỉ số $k = \frac{AD}{AK} = \frac{\sqrt{2}R}{2R} = \frac{1}{\sqrt{2}}$ (vì $AD, AK$ là đường kính của $(AMN)$ và $(O)$). Suy ra $\frac{S_{AMN}}{S_{ABC}} = k^2 = \frac{1}{2} \Rightarrow 2S_{AMN} = S_{ABC}$.

b) Theo phần a), $k = \frac{1}{\sqrt{2}} = \frac{AO}{AD}$. Do $\triangle AMN, \triangle ABC$ đồng dạng ngược hướng và $AO, AD$ đẳng giác trong góc $(AB, AC)$ nên $O \in MN$ và $(AK, MN) \equiv (AO, MN) \equiv (BC, AD) \equiv \frac{\pi}{2} \pmod{\pi}$. Do đó $Q \in (O)$ và $K$ đối xứng với $A$ qua $MN$. Suy ra bằng góc định hướng:
$$(QB, QN) \equiv (QB, QK) + (QK, QN) \equiv (AB, AK) + (PN, PA) \equiv (AM, AO) + (MN, MA) \equiv (MN, AO) \equiv \frac{\pi}{2} \pmod{\pi}.$$
Vậy $\widehat{BQN} = \frac{\pi}{2}$. Tương tự $\widehat{CQM} = \frac{\pi}{2}$.

*Người chấm & nhận xét:* **Nguyễn Minh Hà** *(khen ngợi ý tưởng góc định hướng của bạn Trần Minh Hoàng, lớp 8E THCS Nguyễn Trãi, Hà Tĩnh và 7 bạn khác).*

## Bài L1/526 & L2/526 (Vật lí)

**Bài L1/526.** Hai điểm $A, B$ nằm trên cùng một đường thẳng đi qua nguồn âm $S$ và ở cùng một phía so với nguồn âm đẳng hướng (môi trường không hấp thụ). Biết $L_A = 50\text{ dB}, L_B = 30\text{ dB}$, $C$ nằm trên đoạn $AB$ với $CB = 2CA$. Xác định $L_C$.

*Lời giải:* $L_A - L_B = 10\lg\left(\frac{SB}{SA}\right)^2 = 20\text{ dB} \Rightarrow SB = 10SA \Rightarrow SC = 4SA$. Do đó $L_A - L_C = 10\lg 16 \approx 12\text{ dB} \Rightarrow L_C = 38\text{ dB}$. *(Đinh Thị Thái Quỳnh).*

**Bài L2/526.** Mạch $R, L$ nối tiếp có $R = 100\,\Omega$, $L = \frac{\sqrt{3}}{\pi}\text{ H}$, điện áp $u = 400\cos^2(50\pi t + \pi)\text{ (V)}$. Xác định cường độ dòng điện hiệu dụng $I$.

*Lời giải:* Viết $u = 200 + 200\cos 100\pi t$. Với thành phần xoay chiều ($\omega = 100\pi$): $Z_L = 100\sqrt{3}\,\Omega$, $Z = \sqrt{R^2 + Z_L^2} = 200\,\Omega \Rightarrow I_1 = \frac{200/\sqrt{2}}{200} = \frac{\sqrt{2}}{2}\text{ A}$. Với thành phần một chiều: $I_2 = \frac{200}{100} = 2\text{ A}$. Suy ra $I = \sqrt{I_1^2 + I_2^2} = \frac{3}{\sqrt{2}}\text{ A}$ *(bản in ghi nhầm $\frac{9}{\sqrt{2}}\text{ A}$ thay vì $\sqrt{\frac{9}{2}} = \frac{3}{\sqrt{2}}\text{ A}$)*. *(Nguyễn Xuân Quang).*

## Đính chính & Giải đáp Đố vui

- **Đính chính:** Bài T2/528 (Số 528) sửa hai số hạng cuối thành $\frac{1}{a_{2020}} + \frac{1}{a_{2021}}$. Bài T7/529 (Số 529) trùng T6/521 nên đổi thành: *Chứng minh rằng tồn tại vô số cặp số nguyên dương $(x; y)$ sao cho $(x+1)(x^4+1) \vdots y$ và $(y+1)(y^4+1) \vdots x$* (Hoàng Đức Nguyên).
- **Giải đáp Đố vui "Số xuôi ngược" (Số 525, Việt Hải):** Tìm các số nguyên dương $s = \overline{abcd}$ sao cho $T = \overline{abcd} \cdot \overline{dcba} = \overline{eghkhge}$ là số xuôi ngược $7$ chữ số. Khai triển tích suy ra $ad \le 9$, $ac+bd \le 9$, $ab+bc+cd \le 9$, $a^2+b^2+c^2+d^2 \le 9$, do đó $a, b, c, d < 3$ và không quá hai chữ số bằng $2$. Xét $17$ trường hợp thu được $13$ nghiệm $(s; T)$ (với $a \ge d$): $(1001; 1002001)$, $(1011; 1113111)$, $(1021; 1226221)$, $(1111; 1234321)$, $(1121; 1357531)$, $(2002; 4008004)$, $(2012; 4229224)$, $(2001; 2005002)$, $(2011; 2216122)$, $(2101; 2126212)$, $(2021; 2429242)$, $(2201; 2249422)$, $(2111; 2347432)$.
