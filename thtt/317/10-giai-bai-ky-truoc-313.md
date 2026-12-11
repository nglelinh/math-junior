---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 313)"
slug: "10-giai-bai-ky-truoc-313"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 317
month: "11"
year: 2003
magazine_pages: "12–19, tiếp tr. 22"
pages: "12–19, tiếp tr. 22"
lang: vi
permalink: /thtt/317/10-giai-bai-ky-truoc-313/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/313. (Lớp 6)

*Đặt*
$$A = \frac{1}{14} + \frac{1}{29} + \cdots + \frac{1}{n^2 + (n + 1)^2 + (n + 2)^2} + \cdots + \frac{1}{1877}.$$
*Chứng minh rằng $0{,}15 < A < 0{,}25$.*

**Lời giải.**
$$A = \frac{1}{1^2 + 2^2 + 3^2} + \cdots + \frac{1}{n^2 + (n + 1)^2 + (n + 2)^2} + \cdots + \frac{1}{24^2 + 25^2 + 26^2}.$$
Đặt $B = n^2 + (n + 1)^2 + (n + 2)^2 = 3n^2 + 6n + 5 \quad (1)$.

a) Với $n \ge 1$ từ $(1)$ có $B < 3n^2 + 9n + 6 = 3(n^2 + 3n + 2) = 3(n + 1)(n + 2)$. Từ đó:
$$A > \frac{1}{3}\left(\frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \cdots + \frac{1}{(n + 1)(n + 2)} + \cdots + \frac{1}{25 \cdot 26}\right) = \frac{1}{3} C.$$
Áp dụng hệ thức $\dfrac{1}{n(n + 1)} = \dfrac{1}{n} - \dfrac{1}{n + 1}$ ta tính được:
$$C = \frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \cdots + \frac{1}{25} - \frac{1}{26} = \frac{1}{2} - \frac{1}{26}$$
suy ra
$$A > \frac{1}{3} C = \frac{1}{3}\left(\frac{1}{2} - \frac{1}{26}\right) > \frac{2}{13} > 0{,}15.$$

b) Với $n \ge 1$ từ $(1)$ có $B > 2n^2 + 6n + 4 = 2(n^2 + 3n + 2) = 2(n + 1)(n + 2)$. Tương tự trên ta có:
$$A < \frac{1}{2}\left(\frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \cdots + \frac{1}{25 \cdot 26}\right) = \frac{1}{2} C = \frac{1}{2}\left(\frac{1}{2} - \frac{1}{26}\right) = \frac{1}{4} - \frac{1}{2 \cdot 26} < 0{,}25.$$

**Nhận xét.** 1) Trong trường hợp (b) có thể tính $B > 3n^2 + 6n = 3n(n + 2) \Rightarrow \dfrac{1}{B} < \dfrac{1}{3n(n + 2)} = \dfrac{1}{6}\left(\dfrac{1}{n} - \dfrac{1}{n + 2}\right)$ rồi tính được $A < \dfrac{1}{4} - \dfrac{1}{6}\left(\dfrac{1}{25} + \dfrac{1}{26}\right) < 0{,}25$.

Một số bạn đã chứng minh bài toán tổng quát:
$$\frac{1}{6} - \frac{1}{3(k + 2)} < \frac{1}{1^2 + 2^2 + 3^2} + \frac{1}{2^2 + 3^2 + 4^2} + \cdots + \frac{1}{k^2 + (k + 1)^2 + (k + 2)^2} < \frac{1}{4} - \frac{1}{2(k + 2)}.$$

2) Nhiều bạn đọc lớp 7 từ Phú Thọ, Vĩnh Phúc, Hà Tây, Hà Nội, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Đà Nẵng, Bình Định có lời giải tốt.

*Việt Hải*

### Bài T2/313. (Lớp 7)

*Tam giác $ABC$ có đường trung tuyến $BM$ và đường phân giác $CD$ cắt nhau tại $K$ sao cho $KB = KC$. Biết $\widehat{BAC} = 105^\circ$. Tính các góc $\widehat{ABC}$ và $\widehat{ACB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/t2-313-tam-giac-abc.svg' | relative_url }}" alt="Hình vẽ giải bài T2/313">
</figure>

**Lời giải.** Dựng $AH \perp BC$, nối $HM$, khi đó $MH = MA = MC$, suy ra $\widehat{MHC} = \widehat{MCH} = 2\widehat{BCK}$. Theo giả thiết $KB = KC \Rightarrow \widehat{KBC} = \widehat{KCB}$. Vậy có $\widehat{MHC} = 2\widehat{KBC} \quad (1)$. Mặt khác $\widehat{MHC} = \widehat{KBC} + \widehat{HMB} \quad (2)$.

Từ $(1), (2)$ suy ra $\widehat{KBC} = \widehat{HMB}$, hay $\triangle HBM$ cân tại $H \Rightarrow MH = HB$.

Giả sử $HA > HB$, lúc đó $\widehat{ABH} > \widehat{BAH} \Rightarrow \widehat{BAH} < 45^\circ$ và $\widehat{ABH} > 45^\circ$. Vì $\widehat{BAH} + \widehat{CAH} = 105^\circ$ nên $\widehat{CAH} > 60^\circ$. Tam giác $AMH$ cân đỉnh $M$ suy ra $\widehat{AHM} = \widehat{HAM} > 60^\circ \Rightarrow \widehat{AMH} < 60^\circ$, do đó $HA < MH = HB$ (mâu thuẫn). Tương tự nếu $HA < HB$, ta cũng gặp điều mâu thuẫn. Vậy $HA = HB \Rightarrow \triangle AHB$ vuông cân tại $H$. Từ đó:
$$\widehat{ABC} = 45^\circ; \qquad \widehat{ACB} = 30^\circ.$$

**Nhận xét.** Các bạn Đỗ Hoàng Tùng (Vĩnh Phúc), Trần Thị Thùy Trang (Hà Tây), Tưởng Thế Nghĩa (Hải Dương), Hoàng Trọng Hiển (Nam Định), Hoàng Đức Ý (Thanh Hóa), Huỳnh Thị Tuyết Ngân (Quảng Nam) có lời giải tốt.

*Hồ Quang Vinh*

### Bài T3/313

*Chứng minh rằng số $A = 2^n + 6^n + 8^n + 9^n$ (với $n$ là số nguyên dương) chia hết cho $5$ khi và chỉ khi $n$ không chia hết cho $4$.*

**Lời giải.** Ta có:
$$A = 2^n + 6^n + 8^n + 9^n \equiv 2^n + 1^n + 3^n + 4^n \pmod{5}$$
nên $A \mathrel{\vdots} 5 \Leftrightarrow B = 1 + 2^n + 3^n + 4^n$ chia hết cho $5$.

Mọi số nguyên dương $n$ đều viết được dưới dạng $n = 4k + r$ trong đó $k \in \mathbb{N}$, $r \in \{0, 1, 2, 3\}$. Do đó $B = 1 + 2^{4k} \cdot 2^r + 3^{4k} \cdot 3^r + 4^{4k} \cdot 4^r$. Để ý rằng $2^{4k} = 16^k \equiv 1 \pmod{5}$; $3^{4k} = 81^k \equiv 1 \pmod{5}$; $4^{4k} = 256^k \equiv 1 \pmod{5}$ nên $B \equiv (1 + 2^r + 3^r + 4^r) \pmod{5}$.

- Với $r = 0$ ta có $B \equiv 4 \pmod{5}$, tức $A \not\vdots 5$.
- Với $r = 1$, $B \equiv 10 \pmod{5}$, tức $A \mathrel{\vdots} 5$.
- Với $r = 2$, $B \equiv 30 \pmod{5}$.
- Với $r = 3$, $B \equiv 100 \pmod{5}$.

Như vậy $A \mathrel{\vdots} 5 \Leftrightarrow B \mathrel{\vdots} 5 \Leftrightarrow r \in \{1, 2, 3\} \Leftrightarrow n \not\vdots 4$ (đpcm).

**Nhận xét.** 1) Bài này tương đối dễ nên rất đông bạn tham gia giải (có tới gần 300 bài), tất cả đều giải đúng. 2) Một số bạn nêu và chứng minh bài toán tổng quát: *"Cho bốn số nguyên $a, b, c, d$ khi chia cho $5$ có số dư lần lượt là $1, 2, 3, 4$. Chứng minh rằng số $A = a^n + b^n + c^n + d^n$ chia hết cho $5$ khi và chỉ khi $n$ không chia hết cho $4$."* 3) Nhiều bạn đọc THCS trên cả nước có lời giải ngắn gọn.

*Nguyễn Xuân Bình*

### Bài T4/313

*Giải bất phương trình*
$$2\sqrt[3]{x + 2} + \sqrt[3]{3x + 1} \ge \sqrt[3]{2x - 1}.$$

**Lời giải.** *(Theo ý của đa số các bạn)*

Đặt $\sqrt[3]{x + 2} = u$ và $\sqrt[3]{3x + 1} = v$. Khi đó ta có $\sqrt[3]{2x - 1} = \sqrt[3]{v^3 - u^3}$. Bất phương trình đã cho được viết lại thành:
$$2u + v \ge \sqrt[3]{v^3 - u^3}$$
$$\Leftrightarrow (2u + v)^3 - (v^3 - u^3) \ge 0$$
$$\Leftrightarrow (8u^3 + 12u^2 v + 6uv^2 + v^3) - v^3 + u^3 \ge 0$$
$$\Leftrightarrow 3u(3u^2 + 4uv + 2v^2) \ge 0$$
$$\Leftrightarrow 3u\left(2(u + v)^2 + u^2\right) \ge 0$$
$$\Leftrightarrow u \ge 0 \text{ hoặc } u^2 = (u + v)^2 = 0$$
$$\Rightarrow u \ge 0 \Leftrightarrow \sqrt[3]{x + 2} \ge 0 \Leftrightarrow x \ge -2.$$

Thử lại ta thấy $x \ge -2$ thỏa mãn BPT đã cho.

**Nhận xét.** Bài toán này có rất nhiều bạn giải theo phương pháp trình bày ở trên. Có vài bạn giải sai hoặc sử dụng dấu $\Leftrightarrow$ không chuẩn xác. Đa số suy luôn ra bất đẳng thức $u \ge 0$ mà không lí luận cẩn thận để khỏi làm mất các nghiệm khác. Các bạn Nguyễn Đức Thành (Hà Tây) và Nguyễn Thị Phương (Thanh Hóa) có lời giải chính xác và ngắn gọn.

*Vũ Đình Hòa*

### Bài T5/313

*Chứng minh rằng nếu đa thức $x^3 + ax^2 + bx + c$ ($c \ne 0$) có $3$ nghiệm phân biệt thì đa thức $x^3 - bx^2 + acx - c^2$ cũng có $3$ nghiệm phân biệt.*

**Lời giải.** *(của nhiều bạn)*

Đặt $f(x) = x^3 + ax^2 + bx + c$, $g(x) = x^3 - bx^2 + acx - c^2$. Gọi $x_1, x_2, x_3$ là ba nghiệm phân biệt của $f(x)$. Do $c \ne 0$ nên $x_1, x_2, x_3$ đều khác $0$. Theo định lí Vi-ét thuận ta có:
$$\begin{cases} x_1 + x_2 + x_3 = -a \\ x_1 x_2 + x_2 x_3 + x_3 x_1 = b \\ x_1 x_2 x_3 = -c \end{cases}$$
Do đó:
$$x_1 x_2 + x_2 x_3 + x_3 x_1 = b,$$
$$x_1 x_2 \cdot x_2 x_3 + x_2 x_3 \cdot x_3 x_1 + x_3 x_1 \cdot x_1 x_2 = x_1 x_2 x_3(x_1 + x_2 + x_3) = ac,$$
$$x_1 x_2 \cdot x_2 x_3 \cdot x_3 x_1 = (x_1 x_2 x_3)^2 = c^2.$$

Theo định lí Vi-ét đảo thì ba số $x_1 x_2, x_2 x_3, x_3 x_1$ là ba nghiệm của $g(x)$.

Do $x_1, x_2, x_3$ khác nhau và khác $0$ nên $x_1 x_2, x_2 x_3, x_3 x_1$ là nghiệm phân biệt của $g(x)$.

**Nhận xét.** 1) Một số bạn đã phát hiện ra đề bài thiếu điều kiện $c \ne 0$ (hoặc đa thức $x^3 + ax^2 + bx + c$ có ba nghiệm phân biệt khác $0$) vì chẳng hạn: nếu $c = 0, a = 3, b = 2$ thì đa thức $f(x)$ có ba nghiệm phân biệt là $0; -1; -2$ nhưng đa thức $g(x)$ không có ba nghiệm phân biệt (chỉ có một nghiệm đơn là $2$ và một nghiệm kép là $0$). 2) Nhiều bạn đọc từ Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hải Dương, Hưng Yên, Nghệ An, Nam Định, Quảng Trị có lời giải tốt.

*Trần Hữu Nam*

### Bài T6/313

*Tam giác $ABC$ có độ dài các cạnh là $BC = a$, $CA = b$, $AB = c$. Gọi $h_a, h_b, h_c$ lần lượt là độ dài các đường cao $AA', BB', CC'$. Chứng minh rằng $\triangle ABC$ là đều khi và chỉ khi*
$$\sqrt{a + h_a} + \sqrt{b + h_b} + \sqrt{c + h_c} = \sqrt{a + h_b} + \sqrt{b + h_c} + \sqrt{c + h_a}.$$

**Lời giải.** Trước hết ta chứng minh: Với $m, n, p, q > 0$ ta có
$$\sqrt{m + p} + \sqrt{n + q} \ge \sqrt{m + q} + \sqrt{n + p} \qquad (1)$$
khi và chỉ khi $(m - n)(q - p) \ge 0$.

Thật vậy:
$$(1) \Leftrightarrow (m + n + p + q) + 2\sqrt{(m + p)(n + q)} \ge (m + n + p + q) + 2\sqrt{(m + q)(n + p)}$$
$$\Leftrightarrow (m + p)(n + q) \ge (m + q)(n + p) \Leftrightarrow mq + np \ge mp + nq \Leftrightarrow (m - n)(q - p) \ge 0 \quad (\text{đpcm}).$$

Đẳng thức xảy ra khi và chỉ khi $m = n$ hoặc $p = q$. Trở lại bài toán đang xét. Không mất tổng quát, giả sử $a \le c$ và $b \le c$. Suy ra $h_c \le h_a$ và $h_c \le h_b$.

Theo $(1)$: Vì $(a - b)(h_b - h_a) \ge 0$ nên:
$$\sqrt{a + h_a} + \sqrt{b + h_b} \ge \sqrt{a + h_b} + \sqrt{b + h_a} \qquad (2)$$
Tương tự:
$$\sqrt{b + h_a} + \sqrt{c + h_c} \ge \sqrt{b + h_c} + \sqrt{c + h_a} \qquad (3)$$
Cộng từng vế của $(2)$ và $(3)$ được:
$$\sqrt{a + h_a} + \sqrt{b + h_b} + \sqrt{c + h_c} \ge \sqrt{a + h_b} + \sqrt{b + h_c} + \sqrt{c + h_a} \qquad (*)$$

Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} a = b \text{ hoặc } h_a = h_b \\ b = c \text{ hoặc } h_c = h_a \end{cases} \quad \text{tức } \triangle ABC \text{ đều.}$$

Vậy $\triangle ABC$ đều khi và chỉ khi tồn tại đẳng thức trong $(*)$ (đpcm).

**Nhận xét.** 1) Bạn có thể chứng minh riêng điều kiện cần, điều kiện đủ. Trong cách đó dễ thấy điều kiện cần là hiển nhiên. 2) Nhiều bạn đọc THCS trên cả nước có bài làm tốt.

*Vũ Kim Thủy*

### Bài T7/313

*Tam giác $ABC$ có $\dfrac{1}{4} AC < AB < 4AC$. Một đường thẳng đi qua trọng tâm $G$ của tam giác $ABC$, cắt các cạnh $AB, AC$ lần lượt tại $E, F$. Hãy xác định vị trí điểm $E$ sao cho $AE + AF$ đạt giá trị nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/t7-313-trong-tam-g.svg' | relative_url }}" alt="Hình vẽ giải bài T7/313">
</figure>

**Lời giải.** Gọi $AD$ là trung tuyến của $\triangle ABC$. Kẻ $BM \parallel CN \parallel EF$. Ta có $\triangle BDM = \triangle CDN$ (g.c.g). Suy ra $DM = DN$.

Từ đó $AN + AM = 2AD = 3AG$.

Do đó $\dfrac{AB}{AE} + \dfrac{AC}{AF} = \dfrac{AM}{AG} + \dfrac{AN}{AG} = \dfrac{AM + AN}{AG} = 3$.

Áp dụng BĐT Bu-nhi-a-cốp-xki suy ra:
$$3(AE + AF) = \left(\frac{AB}{AE} + \frac{AC}{AF}\right)(AE + AF) \ge \left(\sqrt{AB} + \sqrt{AC}\right)^2$$
hay $AE + AF \ge \dfrac{1}{3}\left(\sqrt{AB} + \sqrt{AC}\right)^2$.

Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} \dfrac{AB}{AE} + \dfrac{AC}{AF} = 3 \\ \dfrac{AB}{AE^2} = \dfrac{AC}{AF^2} \end{cases}$$

Ta có:
$$AE = \frac{\sqrt{AB}\left(\sqrt{AB} + \sqrt{AC}\right)}{3} = \frac{AB + \sqrt{AB \cdot AC}}{3},$$
$$AF = \frac{\sqrt{AC}\left(\sqrt{AB} + \sqrt{AC}\right)}{3} = \frac{AC + \sqrt{AB \cdot AC}}{3}$$
(với nhận xét $\dfrac{\sqrt{AB}}{AE} = \dfrac{\sqrt{AC}}{AF} = k \Rightarrow k\left(\sqrt{AB} + \sqrt{AC}\right) = 3$ nên $k = \dfrac{3}{\sqrt{AB} + \sqrt{AC}}$).

Mặt khác vì $\dfrac{1}{4} AC < AB < 4AC$ nên:
$$AE = \frac{AB + \sqrt{AB \cdot AC}}{3} < \frac{AB + \sqrt{4AB^2}}{3} = AB,$$
$$AF = \frac{AC + \sqrt{AB \cdot AC}}{3} < \frac{AC + \sqrt{4AC^2}}{3} = AC,$$
tức $E \in [AB]$, $F \in [AC]$ thỏa mãn đầu bài.

Vậy $E$ thỏa mãn $AE = \dfrac{AB + \sqrt{AB \cdot AC}}{3}$ sẽ làm $AE + AF$ đạt giá trị nhỏ nhất và bằng $\dfrac{\left(\sqrt{AB} + \sqrt{AC}\right)^2}{3}$.

**Nhận xét.** Các bạn từ Phú Thọ, Vĩnh Phúc, Hải Dương, Bắc Giang, Hà Nội, Nam Định, Nghệ An, Quảng Trị giải tốt bài này.

*Bính Nam Hà*

### Bài T8/313

*Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{x_1^3}{x_2 + x_3 + \cdots + x_n} + \frac{x_2^3}{x_1 + x_3 + \cdots + x_n} + \cdots + \frac{x_n^3}{x_1 + x_2 + \cdots + x_{n-1}}$$
*trong đó $x_1, x_2, \ldots, x_n$ là các số thực dương thỏa mãn điều kiện $x_1 x_2 + x_2 x_3 + \cdots + x_{n-1} x_n + x_n x_1 = S$ không đổi.*

**Lời giải.** *(của bạn Đại Thị Ánh, 7A, THCS Yên Lạc, Vĩnh Phúc và một số bạn khác).*

Theo BĐT Bu-nhi-a-cốp-xki ta có:
$$P\big(x_1(x_2 + x_3 + \cdots + x_n) + x_2(x_1 + x_3 + \cdots + x_n) + \cdots + x_n(x_1 + x_2 + \cdots + x_{n-1})\big) \ge \left(x_1^2 + x_2^2 + \cdots + x_n^2\right)^2 \qquad (1)$$

Mặt khác:
$$x_1(x_2 + x_3 + \cdots + x_n) + x_2(x_1 + x_3 + \cdots + x_n) + \cdots + x_n(x_1 + x_2 + \cdots + x_{n-1})$$
$$= (x_1 + x_2 + \cdots + x_n)^2 - (x_1^2 + x_2^2 + \cdots + x_n^2) \le (n - 1)(x_1^2 + x_2^2 + \cdots + x_n^2) \qquad (2)$$
(do $n(x_1^2 + x_2^2 + \cdots + x_n^2) = (1 + 1 + \cdots + 1)(x_1^2 + x_2^2 + \cdots + x_n^2) \ge (x_1 + x_2 + \cdots + x_n)^2$).

Kết hợp $(1)$ và $(2)$ ta có:
$$(n - 1)(x_1^2 + x_2^2 + \cdots + x_n^2) \cdot P \ge (x_1^2 + x_2^2 + \cdots + x_n^2)^2.$$
Do đó:
$$P \ge \frac{1}{n - 1}(x_1^2 + x_2^2 + \cdots + x_n^2) = \frac{1}{n - 1}\left[\left(\frac{x_1^2 + x_2^2}{2}\right) + \left(\frac{x_2^2 + x_3^2}{2}\right) + \cdots + \left(\frac{x_n^2 + x_1^2}{2}\right)\right]$$
$$\ge \frac{1}{n - 1}(x_1 x_2 + x_2 x_3 + \cdots + x_n x_1) = \frac{S}{n - 1} \quad (\text{theo BĐT Cô-si}).$$

Dấu "$=$" xảy ra $\Leftrightarrow x_1 = x_2 = \cdots = x_n = \sqrt{\dfrac{S}{n}}$.

**Nhận xét.** Đây là bài toán BĐT cổ điển không phức tạp. Tòa soạn nhận được lời giải của hơn 500 bạn học sinh, tất cả các bạn giải đúng. Hoan nghênh các bạn lớp 7, 8 đã tham gia giải tốt bài toán này.

*Nguyễn Minh Đức*

### Bài T9/313

*Đa thức $P(x)$ thỏa mãn điều kiện $P(2003) = 2003!$ và $x \cdot P(x - 1) = (x - 2003) \cdot P(x)$. Chứng minh rằng đa thức $f(x) = P^2(x) + 1$ là bất khả quy.*

**Lời giải.** *(của bạn Lê Tôn Chánh, 12T, THPT chuyên Lê Quý Đôn, Bình Định; Hoàng Ngọc Minh, 12A, THPT chuyên Hùng Vương, Phú Thọ).*

Đầu tiên ta chứng minh rằng:
$$P(x) = x(x - 1)\cdots(x - 2001)(x - 2002) \qquad (1)$$
Thật vậy, từ điều kiện
$$xP(x - 1) = (x - 2003)P(x) \qquad (2)$$
cho $x = 0$ suy ra $P(0) = 0$.

Giả sử $P(i) = 0$ với $i = 0, 1, \ldots, n$ ($n \le 2001$). Trong $(2)$ cho $x = i + 1$ ta được $(i + 1)P(i) = (i - 2002)P(i + 1) \Rightarrow P(i + 1) = 0$.

Vậy $P(i) = 0\ \forall i = 0, \ldots, 2002$. Do đó:
$$P(x) = x(x - 1)\cdots(x - 2002)Q(x) \qquad (3)$$
Thay $(3)$ vào $(2)$ ta được $Q(x - 1) = Q(x)\ \forall x$, do đó $Q(x) = c = \text{const}$. Mặt khác do $P(2003) = 2003!$ nên $c = 1$.

Vậy $(1)$ được chứng minh. Tiếp theo ta giả thiết rằng $f(x)$ khả quy: $f(x) = g(x)h(x)$ với $g(x), h(x)$ là các đa thức hệ số nguyên có bậc lớn hơn $0$. Không giảm tổng quát có thể giả sử hệ số cao nhất của $g(x)$ và $h(x)$ bằng $1$. Vì $f(x)$ không có nghiệm nên $g(x)$ và $h(x)$ không có nghiệm. Suy ra $g(x) > 0\ \forall x \in \mathbb{R}$, $h(x) > 0\ \forall x \in \mathbb{R}$. Vì $f(i) = g(i)h(i) = 1\ \forall i = 0, \ldots, 2002$ nên $g(i) = h(i) = 1$ với mọi $i = 0, \ldots, 2002$. Giả sử $\deg g = m$, $\deg h = n$ với $m \le n$. Nếu $m < n$ thì vì $m + n = 2 \cdot 2003$ nên $m < 2003$ suy ra $g(x) = 1\ \forall x$. Mâu thuẫn. Vậy $m = n = 2003$.

Thành thử $g(x) = h(x) = x(x - 1)\cdots(x - 2002) + 1 = P(x) + 1$.

Suy ra $f(x) = h^2(x) = (P(x) + 1)^2 = P^2(x) + 1 \Rightarrow P(x) = 0\ \forall x$. Mâu thuẫn.

Vậy $f(x)$ là bất khả quy.

**Nhận xét.** Rất nhiều bạn đã tham gia giải bài toán này và hầu hết có lời giải đúng. Các bạn Trần Quốc Hoàn, Vương Bá Tuấn, Lương Xuân Bách, Lê Quang Tuấn, Trần Tấn Phong có lời giải tốt.

*Đặng Hùng Thắng*

### Bài T10/313

*Dãy số thực $(x_n)$ ($n = 0, 1, 2, \ldots$) được xác định bởi: $x_0 = a$ và $x_{n+1} = 2x_n^2 - 1$ với mọi $n = 0, 1, 2, \ldots$. Tìm tất cả các giá trị của $a$ để $x_n < 0$ với mọi $n = 0, 1, 2, \ldots$.*

**Lời giải.** Giả sử $x_n < 0$ với mọi $n = 0, 1, 2, \ldots$.

Từ $x_{n+2} = 2x_{n+1}^2 - 1 < 0$ có $-\dfrac{\sqrt{2}}{2} < x_{n+1} < 0$.

Lại từ $-\dfrac{\sqrt{2}}{2} < 2x_n^2 - 1 < 0$ có $-\dfrac{\sqrt{2}}{2} < x_n < \dfrac{-\sqrt{2 - \sqrt{2}}}{2} \Rightarrow -1 < x_n < -\dfrac{1}{4}$ với mọi $n$. Suy ra $\left|x_n - \dfrac{1}{2}\right| > \dfrac{3}{4}$ và $\left|x_n + \dfrac{1}{2}\right| < 1$ với mọi $n$. Từ đó:
$$\left|x_{n+1} + \frac{1}{2}\right| = \left|2x_n^2 - 1 + \frac{1}{2}\right| = 2\left|x_n^2 - \frac{1}{4}\right| = 2\left|x_n - \frac{1}{2}\right| \cdot \left|x_n + \frac{1}{2}\right| > \frac{3}{2}\left|x_n + \frac{1}{2}\right|$$
với mọi $n$. Áp dụng liên tiếp bất đẳng thức này có:
$$\left|a + \frac{1}{2}\right| = \left|x_0 + \frac{1}{2}\right| < \frac{2}{3}\left|x_1 + \frac{1}{2}\right| < \left(\frac{2}{3}\right)^2\left|x_2 + \frac{1}{2}\right| < \cdots < \left(\frac{2}{3}\right)^n\left|x_n + \frac{1}{2}\right| < \left(\frac{2}{3}\right)^n$$
với mọi $n$. Mà $\displaystyle\lim_{n \to +\infty}\left(\frac{2}{3}\right)^n = 0$ nên phải có $\left|a + \dfrac{1}{2}\right| = 0 \Rightarrow a = -\dfrac{1}{2}$.

Thử lại với $a = -1/2$ thì $x_n = -1/2 < 0$ với mọi $n$. Vậy $a = -1/2$ là giá trị duy nhất cần tìm.

**Nhận xét.** 1) Nhiều bạn đặt $a = \cos\alpha \Rightarrow x_n = \cos 2^n\alpha$ đã biến đổi khá phức tạp và nhiều khi không chính xác. Bạn Đỗ Quốc Khánh (10A1, THPT chuyên Lê Quý Đôn, Đà Nẵng) đã giải bài toán tổng quát, trong đó $x_{n+1} = kx_n^2 - 1$ với $k \ge 1$, và tìm được $a = \dfrac{1 - \sqrt{1 + 4k}}{2k}$ để $x_n < 0$ với mọi $n$. 2) Nhiều bạn từ Vĩnh Phúc, Hải Dương, Hà Nội, Bắc Giang, Thanh Hóa, Quảng Nam có lời giải gọn.

*Việt Hải*

### Bài T11/313

*Giả sử $M$ là một điểm nằm trong tam giác $ABC$. Gọi $d_1, d_2, d_3$ lần lượt là khoảng cách từ $M$ tới các đường thẳng $BC, CA, AB$. Gọi $R$ và $r$ tương ứng là bán kính đường tròn ngoại tiếp và nội tiếp $\triangle ABC$. Chứng minh rằng:*
$$\frac{MA \cdot MB \cdot MC}{d_1 \cdot d_2 \cdot d_3} \ge \frac{4R}{r}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/t11-313-hinh1.svg' | relative_url }}" alt="Hình 1 bài T11/313">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/t11-313-hinh2.svg' | relative_url }}" alt="Hình 2 bài T11/313">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** *(Theo bạn Lê Viết Ân, 9A, THCS Phú Thuận, Phú Vang, Thừa Thiên – Huế).*

Nếu không kể đến sự sai khác về kí hiệu thì có hai khả năng xảy ra (Hình 1, Hình 2). Tuy nhiên, vì $\sin$ của hai góc bù nhau thì bằng nhau nên ta vẫn có một lời giải chung cho cả hai khả năng đó. Với các kí hiệu trong hình vẽ (Hình 1, Hình 2), ta có:
$$\begin{cases} MA = \dfrac{d_2}{\sin A_2} = \dfrac{d_3}{\sin A_1} \\[8pt] MB = \dfrac{d_3}{\sin B_2} = \dfrac{d_1}{\sin B_1} \\[8pt] MC = \dfrac{d_1}{\sin C_2} = \dfrac{d_2}{\sin C_1} \end{cases} \Rightarrow \left(\frac{MA \cdot MB \cdot MC}{d_1 \cdot d_2 \cdot d_3}\right)^2 = \frac{1}{\sin A_1 \cdot \sin A_2 \cdot \sin B_1 \cdot \sin B_2 \cdot \sin C_1 \cdot \sin C_2} \qquad (1)$$

Mặt khác, từ hệ thức quen thuộc $r = 4R \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$, ta có:
$$\left(\frac{4R}{r}\right)^2 = \frac{1}{\sin^2\dfrac{A}{2} \cdot \sin^2\dfrac{B}{2} \cdot \sin^2\dfrac{C}{2}} \qquad (2)$$

Từ $(1), (2)$ ta thấy bất đẳng thức cần chứng minh tương đương với bất đẳng thức sau:
$$\sin A_1 \cdot \sin A_2 \cdot \sin B_1 \cdot \sin B_2 \cdot \sin C_1 \cdot \sin C_2 \le \sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} \qquad (*)$$

Ta có:
$$\sin A_1 \sin A_2 \cdot \sin B_1 \sin B_2 \cdot \sin C_1 \sin C_2$$
$$= \frac{1}{2}[\cos(A_1 - A_2) - \cos(A_1 + A_2)] \cdot \frac{1}{2}[\cos(B_1 - B_2) - \cos(B_1 + B_2)] \cdot \frac{1}{2}[\cos(C_1 - C_2) - \cos(C_1 + C_2)]$$
$$\le \frac{1}{2}(1 - \cos A) \cdot \frac{1}{2}(1 - \cos B) \cdot \frac{1}{2}(1 - \cos C) = \sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2}.$$

Vậy $(*)$ đúng $\Rightarrow$ BĐT cần chứng minh đúng. Đẳng thức xảy ra:
$$\Leftrightarrow \cos(A_1 - A_2) = \cos(B_1 - B_2) = \cos(C_1 - C_2) = 1$$
$$\Leftrightarrow A_1 = A_2;\ B_1 = B_2;\ C_1 = C_2 \Leftrightarrow M \text{ là tâm đường tròn nội tiếp } \triangle ABC.$$

**Nhận xét.** 1) Bài toán này dễ, rất nhiều bạn tham gia giải. Đa số các bạn giải đúng nhưng cũng đa số các bạn không có lời giải hoàn chỉnh. Thiếu sót cơ bản tập trung vào hai vấn đề sau: không nhận thấy rằng có hai khả năng vẽ hình vẽ; không kiểm tra khi nào đẳng thức xảy ra. 2) Các bạn từ Đồng Tháp, Hưng Yên, Phú Yên, Đà Nẵng, Quảng Trị, Phú Thọ, Vĩnh Phúc, Bình Định có lời giải tương đối tốt.

*Nguyễn Minh Hà*

### Bài T12/313

*Cho tứ diện $ABCD$ có các đường cao đồng quy tại điểm $H$ (không nằm ngoài tứ diện). Chứng minh rằng:*
$$(HA + HB + HC + HD)^2 \le AB^2 + AC^2 + AD^2 + BC^2 + BD^2 + CD^2 \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/t12-313-tu-dien-truc-tam.svg' | relative_url }}" alt="Hình vẽ tứ diện trực tâm ABCD trong bài T12/313">
</figure>

**Lời giải.** *(Dựa theo Nguyễn Quang Huy, 10CT, THPT chuyên Hùng Vương, Việt Trì, Phú Thọ).*

Tứ diện $ABCD$ là một tứ diện trực tâm có trực tâm là $H$. Ta xét hai trường hợp:

**1)** Trực tâm trùng với một đỉnh tứ diện, chẳng hạn $H \equiv A$. Khi đó, theo định lí Pi-ta-go thì dễ thấy BĐT $(*)$ đúng. Trong trường hợp này, đẳng thức xảy ra khi và chỉ khi $AB = AC = AD$, tức là $ABCD$ là một tứ diện vuông cân.

**2)** $H$ nằm trong tứ diện. Gọi $A', B', C'$ và $D'$ là chân các đường cao hạ từ các đỉnh $A, B, C$ và $D$ trên các mặt đối diện tương ứng. Trong trường hợp này, vì các cạnh đối diện vuông góc với nhau, nên trực tâm $H$ cũng còn là điểm đồng quy của $6$ mặt cao, tức là các mặt phẳng đi qua một cạnh của tứ diện và vuông góc với cạnh đối diện. Chẳng hạn, gọi $M$ là giao điểm của $CD$ và mặt phẳng qua $AB$ vuông góc với $CD$ (hình vẽ). Dễ thấy rằng $H$ là trực tâm của tam giác $ABM$ cũng là giao của hai đường cao $AA'$ và $BB'$ của tứ diện $ABCD$. Vì $H$ nằm trong tứ diện $ABCD$ nên $ABM$ là một tam giác nhọn. Kẻ $MN \perp AB$ tại $N$. Từ đó:
$$AH \cdot AA' = AB' \cdot AM = AN \cdot AB \qquad (1)$$
$$BH \cdot BB' = BN \cdot BA = NB \cdot AB \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra:
$$AH \cdot AA' + BH \cdot BB' = AB^2 \qquad (3)$$

Chứng minh tương tự, ta được $5$ đẳng thức nữa như $(3)$. Cộng theo từng vế, ta được:
$$3(AH \cdot AA' + BH \cdot BB' + CH \cdot CC' + DH \cdot DD') = AB^2 + AC^2 + AD^2 + BC^2 + BD^2 + CD^2 \qquad (4)$$

Mặt khác, vì $H$ nằm trong tất cả các đoạn đường cao $AA', BB', CC'$ và $DD'$ nên (dùng phương pháp thể tích) ta được hệ thức:
$$\frac{HA'}{AA'} + \frac{HB'}{BB'} + \frac{HC'}{CC'} + \frac{HD'}{DD'} = 1 \qquad (5)$$
Từ đó suy ra:
$$\frac{AH}{AA'} + \frac{BH}{BB'} + \frac{CH}{CC'} + \frac{DH}{DD'} = 3 \qquad (6)$$

Áp dụng BĐT Bu-nhi-a-cốp-xki, ta được BĐT sau:
$$\left(\frac{AH}{AA'} + \frac{BH}{BB'} + \frac{CH}{CC'} + \frac{DH}{DD'}\right)(AH \cdot AA' + BH \cdot BB' + CH \cdot CC' + DH \cdot DD') \ge (HA + HB + HC + HD)^2 \qquad (7)$$

Cuối cùng, đối chiếu $(4)$ và $(7)$ ta thu được BĐT $(*)$ cần tìm.

Đẳng thức xảy ra ở $(*) \Leftrightarrow$ đẳng thức xảy ra ở $(7) \Leftrightarrow AA' = BB' = CC' = DD'$, và do đó $ABCD$ là một tứ diện gần đều. Gọi $O$ và $G$ lần lượt là tâm cầu ngoại tiếp và trọng tâm của $ABCD$, thế thì: $ABCD$ là tứ diện trực tâm (giả thiết) $\Leftrightarrow 2\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = 4\overrightarrow{OG}$. $ABCD$ là tứ diện gần đều $\Leftrightarrow O \equiv G$.

Bởi vậy, đẳng thức ở $(*)$ xảy ra $\Leftrightarrow O \equiv G \equiv H$ và do đó, $ABCD$ là một tứ diện đều.

*Kết luận:* Đẳng thức xảy ra ở $(*)$ khi và chỉ khi $ABCD$ là một tứ diện vuông cân ($H$ trùng với một đỉnh của tứ diện) hoặc $ABCD$ là một tứ diện đều ($H$ nằm trong tứ diện).

**Nhận xét.** 1) Để thu được BĐT $(*)$ ta cần có giả thiết trực tâm $H$ không nằm ngoài tứ diện $ABCD$. Trường hợp $H$ nằm trong tứ diện ta mới có các hệ thức $(5)$ và $(6)$ và do đó mới áp dụng được BĐT Bu-nhi-a-cốp-xki để thu được BĐT $(7)$ và do đó mới thu được BĐT $(*)$ cần tìm. Tác giả và tòa soạn đã có sơ suất, thành thực xin lỗi bạn đọc. Một số bạn đã có nhận xét đúng về điều này và nêu phản ví dụ khi $H$ đi ra xa mặt đối diện. 2) Nhiều bạn từ Phú Thọ, Hòa Bình, Bắc Ninh, Nam Định, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Nam, Bình Định, Tp. Hồ Chí Minh có nhận xét tốt và lời giải đúng.

*Nguyễn Đăng Phất*

### Bài L1/313

*Một đồ chơi trẻ em được cấu tạo bởi $2$ phần làm bằng cùng một chất: phần dưới có dạng hình nón đặc, chiều cao $h$, bán kính đáy $r = \dfrac{h}{4}$ gắn với phần trên có dạng hình cầu đặc, bán kính $R = h$ sao cho trục hình nón đi qua tâm của hình cầu (hình vẽ). Vật được giữ sao cho trục thẳng đứng trên mặt phẳng nằm ngang rất nhẵn. Khi nó đổ và nằm yên trên mặt phẳng thì đỉnh $S$ đã dịch một đoạn bao nhiêu so với vị trí ban đầu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/l1-313-hinh1-dung.svg' | relative_url }}" alt="Hình 1 bài L1/313: Đồ chơi đứng thẳng">
  <img src="{{ '/public/thtt/317/figures/l1-313-hinh2-do.svg' | relative_url }}" alt="Hình 2 bài L1/313: Đồ chơi sau khi đổ xuống mặt phẳng nằm ngang">
</figure>

**Lời giải.** Vì không có tác dụng của ngoại lực theo phương ngang nên trọng tâm của vật chỉ dịch chuyển theo phương thẳng đứng, do đó hình chiếu $G'$ của $G$ lên phương nằm ngang đứng yên. Như vậy đỉnh $S$ đã dịch một đoạn $l = SG'$ (xem hình trên). Ta có: $l = SG \cos\alpha$. Biết $\sin\alpha = \dfrac{R}{2R} = \dfrac{1}{2} \Rightarrow \alpha = 30^\circ$. Từ đó $l = SG \cdot \dfrac{\sqrt{3}}{2} \quad (1)$.

Quả cầu có trọng tâm $G_2$ và có khối lượng $m_2 = \dfrac{4}{3}\pi R^3 D = \dfrac{4}{3}\pi h^3 D$ ($D$ là khối lượng riêng). Hình nón có khối lượng $m_1 = \dfrac{1}{3}\pi r^2 h = \dfrac{\pi h^3 D}{48}$. Khối tâm $G_1$ của hình nón nằm trên đường thẳng $SG_2$ cách đỉnh $S$ một đoạn $SG_1$, xác định bởi:
$$SG_1 = \frac{\sum m_i x_i}{\sum m_i} = \frac{\int x\,dm}{m_1},$$
với $dm$ là khối lượng của hình nón cụt cách $S$ một đoạn $x$ và có chiều cao $dx$: $dm = D(\pi x^2 \operatorname{tg}^2\alpha)\,dx$. Từ đó tìm được: $SG_1 = \dfrac{3h}{4}$.

Trọng tâm $G$ của vật được xác định bởi:
$$\frac{GG_2}{GG_1} = \frac{m_1}{m_2} \Rightarrow GG_2 = \frac{G_1 G_2}{65} = \frac{h}{52} \Rightarrow SG = 2h - \frac{h}{52} = \frac{103h}{52}.$$

Thay vào $(1)$ ta được:
$$l = \frac{103\sqrt{3}}{104} h \approx 1{,}71h.$$

**Nhận xét.** Nhiều bạn đọc từ Gia Lai, Hà Tây, Đồng Nai, Phú Thọ, Hà Tĩnh, Vĩnh Phúc, Bắc Ninh, Bắc Giang, Hưng Yên, Hà Nội, Quảng Ngãi, Tp. Hồ Chí Minh, Nghệ An, Bình Định có lời giải đúng và gọn.

*Mai Anh*

### Bài L2/313

*Cho mạch điện như hình vẽ: $u_{AB} = U_0 \sin 100\pi t\text{ (V)}$, $U_{AN} = 200\text{ (V)}$, $L = \dfrac{1}{\pi}\text{ (H)}$, $C = \dfrac{50}{\pi}\text{ ($\mu$F)}$, $R = 2r$, $u_{MN}$ lệch pha so với $u_{AB}$ là $\dfrac{\pi}{2}$.*
*a) Xác định $U_0$, $R$ và $r$.*
*b) Viết biểu thức dòng điện trong mạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/l2-313-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/313">
  <img src="{{ '/public/thtt/317/figures/l2-313-gian-do-vecto.svg' | relative_url }}" alt="Giản đồ vectơ bài L2/313">
</figure>

**Lời giải.** Ta có: $Z_L = 100\,(\Omega)$; $Z_C = 200\,(\Omega)$. Suy ra (xem giản đồ véctơ): $NO = OB$. Vì $R = 2r$ nên $U_R = 2U_r$. Vậy $M$ vừa là trọng tâm, vừa là trực tâm của tam giác $ABN \Rightarrow$ tam giác $ABN$ là tam giác đều.

Suy ra: $AB = AN = NB = 200\text{ (V)}$.

a) Từ đó:
$$U_0 = U_{AB}\sqrt{2} = 200\sqrt{2}\text{ (V)},$$
$$I = \frac{U_C}{Z_C} = 1\text{ (A)}; \qquad U_R = \frac{2}{3} AO = \frac{2}{3} \cdot 200\sin 60^\circ = \frac{200}{\sqrt{3}}\text{ (V)}$$
$$\Rightarrow R = \frac{200}{\sqrt{3}}\,(\Omega) \quad \text{và} \quad r = \frac{100}{\sqrt{3}}\,(\Omega).$$

b) Từ giản đồ, dễ dàng thấy $i_{AB}$ sớm pha hơn $u_{AB}$ góc $\dfrac{\pi}{6}$. Vậy:
$$i = \sqrt{2}\sin\left(100\pi t + \frac{\pi}{6}\right)\text{ (A)}.$$

**Nhận xét.** Đông đảo bạn đọc từ Bến Tre, Quảng Bình, Bắc Ninh, Phú Thọ, Hải Dương, Hà Tây, Phú Yên, Ninh Bình, Tp. HCM, Nam Định, Hòa Bình, Bắc Giang, Vĩnh Phúc, Trà Vinh, Hà Nội, Quảng Ngãi, Hà Tĩnh, Vĩnh Long, Thanh Hóa, Bình Định, Nghệ An có lời giải đúng và gọn.

*Mai Anh*
