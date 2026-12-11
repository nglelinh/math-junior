---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/244 – T10/244 và L1/244 – L2/244)"
slug: "03-giai-bai-ky-truoc-244"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 248
month: "02"
year: 1998
magazine_pages: "3–11"
pages: "3–11"
lang: vi
permalink: /thtt/248/03-giai-bai-ky-truoc-244/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 248">
</figure>

## Bài T1/244

**Đề bài.** Xét dãy số
$$x_1;\; x_2 = \frac{1 + x_1}{1 - x_1};\; x_3 = \frac{1 + x_2}{1 - x_2};\; \dots;\; x_n = \frac{1 + x_{n-1}}{1 - x_{n-1}}$$
trong đó $x_1 \ne 0$ và $x_1 \ne \pm 1$. Chứng minh $x_{1997} = x_1$.

**Lời giải.** Ta chứng minh $x_1 = x_{4n+1}$ với mọi $n \in \mathbb{N}^*$ bằng phương pháp quy nạp toán học.

- Với $n = 1$, ta chứng minh $x_5 = x_1$. Thật vậy, vì $x_1 \ne 0$ và $x_1 \ne \pm 1$ nên:
$$x_3 = \frac{1 + x_2}{1 - x_2} = \frac{1 + \dfrac{1 + x_1}{1 - x_1}}{1 - \dfrac{1 + x_1}{1 - x_1}} = \frac{-1}{x_1} \Rightarrow x_1 = \frac{-1}{x_3}. \qquad (1)$$

Từ đó $x_3 \ne 0$ và $x_3 \ne \pm 1$. Suy ra:
$$x_5 = \frac{1 + x_4}{1 - x_4} = \frac{1 + \dfrac{1 + x_3}{1 - x_3}}{1 - \dfrac{1 + x_3}{1 - x_3}} = \frac{-1}{x_3}. \qquad (2)$$

Kết hợp $(1)$, $(2)$ ta có $x_5 = x_1$.

- Giả sử kết quả đúng với $n = k$, tức là $x_{4k+1} = x_1$. Vì $x_1 \ne 0$; $x_1 \ne \pm 1$ nên $x_{4k+1} \ne 0$; $x_{4k+1} \ne \pm 1$. Do đó:
$$x_{4k+3} = \frac{1 + \dfrac{1 + x_{4k+1}}{1 - x_{4k+1}}}{1 - \dfrac{1 + x_{4k+1}}{1 - x_{4k+1}}} = \frac{-1}{x_{4k+1}} \Rightarrow x_{4k+1} = \frac{-1}{x_{4k+3}}$$
và $x_{4k+3} \ne 0$; $x_{4k+3} \ne \pm 1$.

Lại có:
$$x_{4k+5} = \frac{1 + \dfrac{1 + x_{4k+3}}{1 - x_{4k+3}}}{1 - \dfrac{1 + x_{4k+3}}{1 - x_{4k+3}}} = -\frac{1}{x_{4k+3}}.$$

Suy ra $x_{4(k+1)+1} = x_{4k+5} = x_{4k+1} = x_1$. Tức là kết quả đúng với $n = k + 1$.

Tóm lại: $x_1 = x_{4n+1}$ với $\forall n \in \mathbb{N}^*$. Thay $n = 499$ ta có $x_1 = x_{1997}$.

**Nhận xét.** Rất nhiều bạn tham gia giải bài này nhưng rất khó tìm ra được lời giải thật chặt chẽ. Chỉ có 7 bạn không nhìn ra quy luật $x_1 = x_{4n+1}$ ($n \in \mathbb{N}^*$). Những kiểu thiếu sót chủ yếu:
1. Sau khi chứng minh $x_5 = x_1$ và dùng dấu $\dots$, các bạn đã nói tương tự ta có $x_{1997} = x_{1993} = \dots = x_1$.
2. Không sử dụng giả thiết $x_1 \ne 0$; $x_1 \ne \pm 1$. Nếu không có giả thiết này thì liệu có $x_{1997}$?

Một bạn ở chuyên Toán Nghĩa Hưng, Nam Định giải bằng phương pháp lượng giác, nhưng cũng chưa chặt chẽ. Nhiều bạn ở Hà Tây, Bình Định, TP Hồ Chí Minh, Tây Ninh, Quảng Ngãi, Bạc Liêu, Quảng Bình, Đắk Lắk, Hà Nội, Hà Tĩnh, Nam Định, Thái Nguyên, Phú Thọ, Thái Bình, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Hải Phòng có lời giải khá hơn.

*Lê Thống Nhất*

---

## Bài T2/244

**Đề bài.** Cho 3 số dương tùy ý không lớn hơn $1$. Chứng minh:
$$\frac{1}{a + b + c} \ge \frac{1}{3} + (1 - a)(1 - b)(1 - c).$$

**Lời giải** *(của Đặng Ngọc Trang, 8B, PTCS Nguyễn Công Trứ II, Tiền Hải, Thái Bình).*

Vai trò của $a, b, c$ là bình đẳng nên không giảm tính tổng quát, ta có thể giả sử $a \ge b \ge c$. Áp dụng Bất đẳng thức Côsi cho 3 số không âm $1 - b$, $1 - c$, $1 + b + c$ ta có:
$$1 = \frac{(1 - b) + (1 - c) + (1 + b + c)}{3} \ge \sqrt[3]{(1 - b)(1 - c)(1 + b + c)}$$
$$\Leftrightarrow (1 - b)(1 - c)(1 + b + c) \le 1$$
$$\Leftrightarrow (1 - a)(1 - b)(1 - c)(1 + b + c) \le 1 - a$$
$$\Leftrightarrow (1 - a)(1 - b)(1 - c) \le \frac{1 - a}{1 + b + c} \le \frac{1 - a}{a + b + c} \quad (\text{do } a \le 1).$$

Từ đó ta có:
$$(1 - a)(1 - b)(1 - c) \le \frac{1}{a + b + c} - \frac{a}{a + b + c} \le \frac{1}{a + b + c} - \frac{1}{3}.$$

Vậy ta có:
$$\frac{1}{a + b + c} \ge \frac{1}{3} + (1 - a)(1 - b)(1 - c).$$

Dấu "$=$" xảy ra khi $a = b = c = 1$ (đpcm).

**Nhận xét.**
1. Nhiều bạn ở Bắc Ninh, Hà Nội, Hải Phòng, Hải Dương, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Tây Ninh, Bình Định, Đồng Nai có lời giải tốt.
2. Một số bạn đã phát biểu và chứng minh bài toán mở rộng cho $n$ số như sau:
   *Cho $n$ số dương $a_i \in (0, 1],\; i = 1, 2, \dots, n$. Chứng minh:*
   $$\frac{1}{a_1 + a_2 + \dots + a_n} \ge \frac{1}{n} + (1 - a_1)(1 - a_2)\dots(1 - a_n).$$
3. Một số bạn khác đã phát biểu và chứng minh bài toán mở rộng tổng quát hơn:
   *Cho $n$ số dương $a_1, a_2, \dots, a_n$ tùy ý không lớn hơn $\alpha$ ($\alpha > 0, n \in \mathbb{N}^*$). Chứng minh:*
   $$\frac{\alpha^{n+1}}{a_1 + a_2 + \dots + a_n} \ge \frac{\alpha^n}{n} + (\alpha - a_1)(\alpha - a_2)\dots(\alpha - a_n).$$

*Tố Nguyên*

---

## Bài T3/244

**Đề bài.** Giải hệ phương trình sau:
$$\begin{cases} 4xy + 4(x^2 + y^2) + \dfrac{3}{(x+y)^2} = \dfrac{85}{3} \\[6pt] 2x + \dfrac{1}{x+y} = \dfrac{13}{3} \end{cases}$$

**Lời giải.** Phương trình thứ nhất có thể viết lại thành:
$$3\left[(x + y)^2 + \frac{1}{(x+y)^2}\right] + (x - y)^2 = \frac{85}{3}.$$

Do đó, đặt $a = x + y$ và $b = x - y$, ta có $2x = a + b$, và hệ đã cho trở thành:
$$\begin{cases} 3\left(a^2 + \dfrac{1}{a^2}\right) + b^2 = \dfrac{85}{3} & (1) \\[6pt] a + b + \dfrac{1}{a} = \dfrac{13}{3} & (2) \end{cases}$$

Rút $b$ từ $(2)$ thế vào $(1)$ rồi đặt $t = a + \dfrac{1}{a}$, được phương trình bậc 2 đối với $t$:
$$18t^2 - 39t - 70 = 0.$$

Giải ra được $t_1 = 3$; $t_2 = -\dfrac{5}{6}$ (bản in gốc in $t_2 = \dfrac{1}{3}$, đều loại vì $\left|a + \dfrac{1}{a}\right| \ge 2$).

Tính ra được hai nghiệm là $(2;\; 1)$ và $\left(\dfrac{2}{3};\; -\dfrac{1}{3}\right)$.

**Nhận xét.** Có 89 bài giải trong đó có 4 bài giải sai. Nhiều bạn ở TP. Hồ Chí Minh, Hà Nội, Thanh Hóa, Nam Định, Bạc Liêu, Bắc Ninh, Nghệ An, Hải Phòng, Quảng Ngãi có lời giải tốt.

*Đặng Viễn*

---

## Bài T4/244

**Đề bài.** Cho tam giác $ABC$, điểm $D$ trên cạnh $AB$, điểm $E$ trên cạnh $AC$. Trên đoạn $DE$ lấy các điểm $M, N$ sao cho $DM = MN = NE$. Gọi $P, Q$ là các giao điểm tương ứng của các tia $AM, AN$ với cạnh $BC$. Chứng minh rằng nếu $BP < PQ$ thì $PQ < QC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-03-t4-244.svg' | relative_url }}" alt="Hình vẽ lời giải bài T4/244">
  <figcaption>Hình vẽ bài T4/244</figcaption>
</figure>

**Lời giải** *(dựa theo Nguyễn Hoài Anh, 8A, THCS Lê Quý Đôn, Q. Cầu Giấy, Hà Nội).*

Qua $P$ kẻ đường thẳng song song với $DE$, cắt $AB, AQ, AC$ tương ứng tại các điểm $F, G, H$. Áp dụng định lí Ta-lét, dễ dàng chứng minh $FP = PG = GH$ $(1)$. Qua $F, H$ kẻ các đường thẳng song song với $AQ$, cắt $BC$ tương ứng tại $I, K$ $(2)$. Từ $(1)$ và $(2)$, $\triangle IPF = \triangle QPG$ (g.c.g), suy ra $IP = PQ$.

Do $IF \parallel AQ$ nên:
$$\frac{AB}{AF} = \frac{BQ}{QI} = \frac{BP + PQ}{2PQ}.$$

Mà $BP < PQ$ nên $\dfrac{AB}{AF} < 1$ hay $AB < AF$, vậy là $F$ nằm ngoài cạnh $AB$. Suy ra $A, B$ nằm cùng phía đối với đường thẳng $FP$. Do $P$ nằm giữa $B, C$ nên $C, B$ nằm khác phía đối với đường thẳng $FP$. Vậy $C, A$ nằm khác phía đối với đường thẳng $FP$, hay $H$ nằm giữa $A, C$. Mà $HK \parallel AQ$ nên $K$ nằm giữa $Q, C$ hay là $QK < QC$. Hơn nữa, do $GQ$ là đường trung bình trong tam giác $PHK$ nên $PQ = QK$. Vậy $PQ < QC$ (đpcm).

**Nhận xét.** Có 90 bạn gửi bài giải, tất cả đều giải đúng, tuy nhiên còn nhiều bạn mắc phải thiếu sót như trình bày quá dài hoặc trình bày ngắn gọn nhưng thiếu chặt chẽ. Nhiều bạn ở Hà Nội, Hải Phòng, Đồng Nai, Bạc Liêu, Nghệ An, Nam Định, Hải Dương, Bắc Ninh, Đắk Lắk có lời giải tốt.

*Đặng Viễn*

---

## Bài T5/244

**Đề bài.** Cho tam giác $ABC$ với các trung tuyến $AA_1, BB_1, CC_1$. Lấy các điểm $M$ (nằm giữa $A, B_1$), $N$ (nằm giữa $C, A_1$), $P$ (nằm giữa $B, C_1$). Tìm giá trị bé nhất của diện tích phần chung của hai tam giác $A_1B_1C_1$ và $MNP$ biết rằng diện tích tam giác $ABC$ bằng $1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-03-t5-244.svg' | relative_url }}" alt="Hình vẽ lời giải bài T5/244">
  <figcaption>Hình vẽ bài T5/244</figcaption>
</figure>

**Lời giải** *(của Chu Diệp Anh, 8B, chuyên Ứng Hòa, Hà Tây).*

Gọi diện tích lục giác $DEFHKL$ bằng $S$.

Do $DB_1 \parallel IC$ và $NC \le IN$ nên $EB_1 \le DE$. Suy ra:
$$S_{EB_1F} \le S_{DEF}.$$

Tương tự:
$$S_{DC_1L} \le S_{DLK}, \qquad S_{KA_1H} \le S_{KHF}.$$

Từ đó $S_{A_1B_1C_1} - S \le S - S_{DFK}$ hay $S_{A_1B_1C_1} \le 2S$.

Vậy:
$$S \ge \frac{1}{2} S_{A_1B_1C_1} = \frac{1}{2} \cdot \frac{1}{4} = \frac{1}{8}.$$

Dấu "$=$" xảy ra khi 1 đỉnh của $\triangle MNP$ trùng với 1 đỉnh của $\triangle ABC$ và 1 đỉnh trùng trung điểm cạnh đối diện. Do đó giá trị bé nhất của phần chung là $\dfrac{1}{8}$.

**Nhận xét.** Rất nhiều bạn ở Thái Nguyên, Phú Thọ, Bắc Giang, Bắc Ninh, Vĩnh Phúc, Hải Phòng, Hải Dương, Hà Tây, Hà Nội, Nam Định, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Ngãi, Bình Định, Đắk Lắk, Đồng Tháp, Bạc Liêu giải tốt bài toán này.

*Vũ Kim Thủy*

---

## Bài T6/244

**Đề bài.** Cho số dương $a$. Xét các số dương $x, y, z$ thỏa mãn điều kiện:
$$xy + yz + zx + \frac{2}{a}xyz = a^2.$$
Hãy tìm giá trị nhỏ nhất của biểu thức:
$$P = \frac{x + y + z}{xy + yz + zx}.$$

**Lời giải.** Ta đã biết:

**Bài toán 1.** Cho các số không âm $x, y, z$ thỏa mãn điều kiện: $xy + yz + zx + xyz = 4$ $(*)$. Chứng minh rằng:
$$x + y + z \ge xy + yz + zx. \qquad (1)$$
Hỏi dấu bằng xảy ra khi nào? *(Bài 6 — Đề thi chọn HSG Toán THPT Toàn quốc năm học 95–96, Bảng B).*

Lời giải của *Bài toán 1* đã được công bố trên Tạp chí THTT số 12 (234) năm 1996. Theo đó, dấu "$=$" ở $(1)$ xảy ra $\Leftrightarrow x = y = z = 1$ hoặc trong 3 số $x, y, z$ có 2 số bằng $2$ và số còn lại bằng $0$.

Lấy $t > 0$ tùy ý. Đặt $x = t\alpha,\; y = t\beta,\; z = t\gamma$. Khi đó, *Bài toán 1* sẽ được phát biểu dưới dạng tương đương sau:

**Bài toán 1'.** Cho $t > 0$ và cho các số không âm $\alpha, \beta, \gamma$ thỏa mãn điều kiện: $\alpha\beta + \beta\gamma + \gamma\alpha + t\alpha\beta\gamma = \dfrac{4}{t^2}$. Chứng minh rằng: $\alpha + \beta + \gamma \ge t(\alpha\beta + \beta\gamma + \gamma\alpha)$. Hỏi dấu "$=$" xảy ra khi nào?

Đặt $t = \dfrac{2}{a}$, $a > 0$, từ *Bài toán 1'* ta có Bài T6/244. Và, theo những điều đã trình bày ở trên thì: $\min P = \dfrac{2}{a}$, đạt được khi $x = y = z = \dfrac{a}{2}$.

**Nhận xét.**
1. Trong tổng số 114 bạn gửi lời giải tới Tòa soạn có 15 bạn cho lời giải sai do mắc sai lầm về tính chất bất đẳng thức (nhầm từ $a > b > 0$ và $c > d > 0$ suy ra $\frac{a}{c} > \frac{b}{d}$), không thuộc BĐT Trêbưsep hoặc nhầm lẫn biến đổi đại số.
2. Hầu hết các bạn có lời giải đúng đều cho lời giải tương tự lời giải *Bài toán 1*. Rất nhiều bạn trên cả nước có lời giải tốt.
3. Nhân đây, xin trình bày thêm một cách giải (ngoài cách giải đã công bố trên Tạp chí THTT) cho *Bài toán 1*:

Không mất tổng quát, giả sử $x \ge y \ge z \ge 0$. Khi đó, từ $(*)$ dễ thấy $x \ge 1$ và $z \le 1$. Hơn nữa, ta còn có:
$$(*) \Leftrightarrow y = \frac{4 - xz}{x + z + xz} \quad \text{và} \quad (*) \Leftrightarrow xy + yz + zx = 4 - xyz.$$

Do đó:
$$(1) \Leftrightarrow x + z + \frac{4 - xz}{x + z + xz} \ge 4 - xz \cdot \frac{4 - xz}{x + z + xz}$$
$$\Leftrightarrow (x + z)^2 + xz(x + z) + 4 - xz \ge 4(x + z + xz) - xz(4 - xz)$$
$$\Leftrightarrow (x + z)^2 - 4(x + z) + 4 + xz(x + z - xz - 1) \ge 0$$
$$\Leftrightarrow (x + z - 2)^2 + xz(x - 1)(1 - z) \ge 0. \qquad (2)$$

Do $x \ge 1 \ge z \ge 0$ nên $(2)$ là BĐT đúng và vì thế $(1)$ là BĐT đúng. Dấu "$=$" xảy ra:
$$\Leftrightarrow \begin{cases} x + z = 2 \\ xz(x - 1)(1 - z) = 0 \end{cases} \Leftrightarrow \begin{cases} x = y = z = 1 \\ \text{hoặc } x = y = 2,\; z = 0 \end{cases} \quad (\text{do } (*)).$$

Vậy $(2)$ được chứng minh và dấu "$=$" xảy ra $\Leftrightarrow x = y = z = 1$ hoặc trong 3 số $x, y, z$ có 2 số bằng $2$ và số còn lại bằng $0$.

*Nguyễn Khắc Minh*

---

## Bài T7/244

**Đề bài.** Cho dãy số $\{p(n)\}$ được xác định như sau:
$$p(1) = 1;\qquad p(n) = 1\cdot p(n-1) + 2\cdot p(n-2) + \dots + (n-1)\cdot p(1),\quad n \ge 2.$$
Xác định $p(n)$ với mỗi $n \in \mathbb{N}^*$.

**Lời giải** *(của đa số các bạn).*

Với $n \ge 3$ ta có:
$$\begin{aligned}
p(n) &= [p(n-1) + p(n-2) + \dots + p(1)] + [1\cdot p(n-2) + 2\cdot p(n-3) + \dots + (n-2)\cdot p(1)] \\
&= p(n-1) + p(n-2) + \dots + p(1) + p(n-1)
\end{aligned}$$
$$\Leftrightarrow p(n) - p(n-1) = p(n-1) + p(n-2) + \dots + p(1). \qquad (*)$$

Thay $n$ bởi $(n+1)$ trong $(*)$ ta được:
$$p(n+1) - p(n) = p(n) + p(n-1) + \dots + p(1). \qquad (**)$$

Từ $(*)$ và $(**)$ ta thu được:
$$p(n+1) = 3p(n) - p(n-1);\quad p(1) = 1,\; p(2) = 1.$$

Hay:
$$p(n+2) - 3p(n+1) + p(n) = 0;\quad n \ge 1 \qquad (1)$$
với $p(1) = 1$, $p(2) = 1$, $p(3) = 3$.

Xét phương trình đặc trưng của $(1)$:
$$t^2 - 3t + 1 = 0.$$

Phương trình đặc trưng này có 2 nghiệm $t_{1,2} = \dfrac{3 \pm \sqrt{5}}{2}$. Vậy nên:
$$p(n) = a\left(\frac{3 + \sqrt{5}}{2}\right)^{n-1} + b\left(\frac{3 - \sqrt{5}}{2}\right)^{n-1} \quad (n \ge 2).$$

Kết hợp với điều kiện $p(2) = 1$, $p(3) = 3$ (hoặc $p(n) = F_{2n-3}$ với $n \ge 2$), ta thu được $a = \dfrac{\sqrt{5}}{5}$; $b = -\dfrac{\sqrt{5}}{5}$ và:
$$p(n) = \frac{\sqrt{5}}{5}\left[\left(\frac{3 + \sqrt{5}}{2}\right)^{n-1} - \left(\frac{3 - \sqrt{5}}{2}\right)^{n-1}\right], \quad n \ge 2;\qquad p(1) = 1.$$

*(Lưu ý: với $n=2$ công thức cho $p(2) = 1$, với $n=3$ cho $p(3) = 3$, khớp với hệ thức truy hồi $p(n+1) = 3p(n) - p(n-1)$ từ $n \ge 2$.)*

**Nhận xét.** Hầu hết các bạn gửi đến đều có lời giải đúng và thường theo cách trình bày ở trên. Đông đảo bạn đọc từ các tỉnh, thành trên cả nước có lời giải đúng.

*Nguyễn Văn Mậu*

---

## Bài T8/244

**Đề bài.** Cho hệ phương trình hai ẩn $x, y$:
$$\begin{cases} k\left(x^2 + \sqrt[3]{x^4} + \sqrt[3]{x^2} + 1\right) = xy \\[6pt] k\left(\sqrt[3]{x^8} + x^2 + \sqrt[3]{x^2} + 1\right) + (k - 1)\sqrt[3]{x^4} = 2y\sqrt[3]{x^4} \end{cases}$$
1. Xác định $k$ để hệ phương trình có nghiệm.
2. Giải hệ phương trình với $k = 16$.

**Lời giải.**
1. Nếu $k = 0$ hệ có dạng:
$$\begin{cases} xy = 0 \\ 2y\sqrt[3]{x^4} = -\sqrt[3]{x^4} \end{cases}$$
hệ có nghiệm $(x, y) = (0, c)$, $c \in \mathbb{R}$ tùy ý.

Xét $k \ne 0$. Đặt $t = \sqrt[3]{x}$ ta được hệ:
$$\begin{cases} k(t^6 + t^4 + t^2 + 1) = yt^3 \\ k(t^8 + t^6 + t^4 + t^2 + 1) = (2y + 1)t^4 \end{cases} \qquad (I)$$

Ta có $t = 0$ không là nghiệm của hệ. Đặt $u = t + \dfrac{1}{t}$ ($|u| \ge 2$) ta có $(I)$ tương đương với:
$$\begin{cases} k(u^3 - 2u) = y \\ k(u^4 - 3u^2 + 1) = 2y + 1 \end{cases} \Leftrightarrow \begin{cases} k(u^3 - 2u) = y & (II) \\ k(u^4 - 3u^2 + 1) = 2k(u^3 - 2u) + 1 & (2) \end{cases}$$

Rõ ràng $(II)$ có nghiệm $\Leftrightarrow$ phương trình $(2)$ có nghiệm.

Phương trình $(2) \Leftrightarrow u^4 - 2u^3 - 3u^2 + 4u + 1 = \dfrac{1}{k}$.

Xét bảng biến thiên của hàm $f(u) = u^4 - 2u^3 - 3u^2 + 4u + 1$. Ta thấy với $|u| \ge 2$ thì $f(u) \in [-3, +\infty)$.

Vậy phương trình $(2)$ có nghiệm $\Leftrightarrow \dfrac{1}{k} \ge -3 \Leftrightarrow \left[\begin{array}{l} k > 0 \\ k \le -\dfrac{1}{3} \end{array}\right.$

**Kết luận:** Hệ có nghiệm $\Leftrightarrow k \ge 0$ hoặc $k \le -\dfrac{1}{3}$.

2. Với $k = 16$, phương trình $(2)$ trở thành:
$$u^4 - 2u^3 - 3u^2 + 4u + \frac{15}{16} = 0$$
$$\Leftrightarrow (2u - 1)^4 - 18(2u - 1)^2 + 32 = 0$$
$$\Leftrightarrow \left[\begin{array}{l} (2u - 1)^2 = 2 \\ (2u - 1)^2 = 16 \end{array}\right. \Leftrightarrow u = \frac{5}{2} \quad (\text{loại các nghiệm } |u| < 2).$$

Từ đó $y = 170$ và $x = 8$ hoặc $x = \dfrac{1}{8}$.

**Đáp số:** $(8, 170)$, $\left(\dfrac{1}{8}, 170\right)$.

**Nhận xét.** Nhiều bạn ở Thái Bình, Hải Dương, Quảng Trị, Hà Giang, Hải Phòng, Nam Định, Yên Bái, Hà Nội, Bà Rịa – Vũng Tàu, TP Hồ Chí Minh, Bắc Giang giải tốt bài này. Chỉ có một số ít bạn giải sai.

*Đặng Hùng Thắng*

---

## Bài T9/244

**Đề bài.** Trong một tam giác dựng ba đường tròn, mỗi đường tròn này tiếp xúc với hai cạnh của tam giác và tiếp xúc với đường tròn nội tiếp tam giác đó. Tính bán kính đường tròn nội tiếp tam giác theo các bán kính $r_1, r_2$ và $r_3$ của ba đường tròn nói trên.

**Lời giải** *(của nhiều bạn).*

Đặt $\alpha = \dfrac{\pi - A}{4}$, $\beta = \dfrac{\pi - B}{4}$, $\gamma = \dfrac{\pi - C}{4}$; thế thì $\alpha + \beta + \gamma = \dfrac{\pi}{2}$ và từ đó ta được:
$$\operatorname{tg}\alpha \operatorname{tg}\beta + \operatorname{tg}\beta \operatorname{tg}\gamma + \operatorname{tg}\gamma \operatorname{tg}\alpha = 1. \qquad (1)$$

Gọi $A', B'$ và $C'$ là tiếp điểm của đường tròn $(I, r)$ nội tiếp tam giác $ABC$ lần lượt trên các cạnh $BC, CA$ và $AB$. Thế thì ba đường tròn nhỏ $(I_i, r_i)$, $i = 1, 2, 3$ nói trong bài toán có thể gọi là ba đường tròn nội tiếp ba tam giác cong lõm $AB'C'$, $BC'A'$ và $CA'B'$. Đường tròn nội tiếp $(I, r)$ và ba đường tròn $(I_i, r_i)$ này chúng ta đã gặp trong bài toán T9/209 (1994).

Từ tâm $I_3$ của đường tròn nội tiếp tam giác cong lõm $CA'B'$, hạ $I_3\Gamma_3 \perp IA' = I'_3$, ta được: $I\Gamma_3 = II_3 \sin\dfrac{C}{2}$, hay:
$$r - r_3 = (r + r_3)\sin\frac{C}{2}.$$

Từ đó suy ra:
$$\frac{r_3}{r} = \frac{1 - \sin\dfrac{C}{2}}{1 + \sin\dfrac{C}{2}} = \operatorname{tg}^2\left(\frac{\pi - C}{4}\right) = \operatorname{tg}^2\gamma \Rightarrow \sqrt{r_3} = \sqrt{r}\operatorname{tg}\gamma,$$
và hai hệ thức tương tự:
$$\sqrt{r_1} = \sqrt{r}\operatorname{tg}\alpha, \qquad \sqrt{r_2} = \sqrt{r}\operatorname{tg}\beta. \qquad (2)$$

Từ $(1)$ và $(2)$ ta thu được hệ thức sau, liên hệ giữa $r$ và $r_i$ ($i = 1, 2, 3$):
$$r = \sqrt{r_1 r_2} + \sqrt{r_2 r_3} + \sqrt{r_3 r_1}. \qquad (3)$$

Đó là hệ thức cần tìm.

**Nhận xét.**
1. Hệ thức $(3)$ đã được thiết lập trong lời giải của bài toán T9/209 (1994), đăng trong THVTT số 213 (1995). Hai bạn Nguyễn Tiến Mạnh (Bắc Giang) và Đoàn Mạnh Hà (Hải Phòng) đã chỉ ra điều này cho Tòa soạn biết.
2. Người viết nhận xét đề xuất hai bài toán tương tự để bạn đọc tự giải:
   - **Bài toán 1:** Thay đường tròn nội tiếp $(I, r)$ bằng đường tròn $(J, r_a)$ bàng tiếp góc $A$ của tam giác $ABC$, tiếp xúc với $BC$ ở $A'$ và với hai cạnh $AC, AB$ kéo dài ở $B', C'$. Tìm hệ thức liên hệ giữa $r_a$ và các bán kính $r'_1, r'_2, r'_3$ của các đường tròn nội tiếp các tam giác cong $AB'C', BC'A'$ và $CA'B'$.
   - **Bài toán 2:** Nghiên cứu bài toán tương tự trong hình học không gian: thay tam giác bởi tứ diện, đường tròn nội tiếp bởi mặt cầu nội tiếp tứ diện, và các đường tròn $(I_i, r_i)$ bởi các mặt cầu nằm trong tứ diện, tiếp xúc với ba mặt của một góc tam diện và tiếp xúc với mặt cầu nội tiếp tứ diện.

*Nguyễn Đăng Phát*

---

## Bài T10/244

**Đề bài.** Gọi $l$ và $R$ lần lượt là tổng độ dài các cạnh và bán kính mặt cầu ngoại tiếp một tứ diện. Hỏi trong số các tứ diện, tứ diện nào đạt giá trị lớn nhất của tỉ số $\dfrac{l}{R}$? Và tính giá trị lớn nhất đó.

**Lời giải** *(của Lê Đình Bình, 12T, PTTH chuyên Nguyễn Du, Buôn Ma Thuột, Đắk Lắk và nhiều bạn khác).*

Gọi $G$ và $O$ lần lượt là trọng tâm và tâm mặt cầu ngoại tiếp tứ diện $ABCD$. Theo bất đẳng thức Bunhiacốpxki, ta có:
$$l^2 = (BC + CA + AB + DA + DB + DC)^2 \le 6(BC^2 + CA^2 + AB^2 + DA^2 + DB^2 + DC^2). \qquad (1)$$

Mặt khác, ta lại có:
$$\begin{aligned}
BC^2 + CA^2 + AB^2 + DA^2 + DB^2 + DC^2
&= (\overrightarrow{OC} - \overrightarrow{OB})^2 + (\overrightarrow{OA} - \overrightarrow{OC})^2 + (\overrightarrow{OB} - \overrightarrow{OA})^2 \\
&\quad + (\overrightarrow{OA} - \overrightarrow{OD})^2 + (\overrightarrow{OB} - \overrightarrow{OD})^2 + (\overrightarrow{OC} - \overrightarrow{OD})^2 \\
&= 16R^2 - (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD})^2 \\
&= 16R^2 - 16OG^2 \le 16R^2. \qquad (2)
\end{aligned}$$

Từ $(1)$ và $(2)$, ta được: $l^2 \le 6 \cdot 16 R^2$ hay là:
$$\frac{l}{R} \le 4\sqrt{6}. \qquad (3)$$

Dấu đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases} BC = CA = AB = DA = DB = DC \\ G \equiv O \end{cases} \Leftrightarrow ABCD \text{ là một tứ diện đều.}$$

**Kết luận.** Trong số các tứ diện thì tỉ số $\dfrac{l}{R}$ (giữa tổng độ dài các cạnh và bán kính mặt cầu ngoại tiếp) đạt giá trị lớn nhất ở tứ diện đều, và giá trị đó bằng $4\sqrt{6}$.

**Nhận xét.**
1. Hầu hết các bạn đã biết sử dụng phương pháp véctơ (chọn tâm $O$ mặt cầu ngoại tiếp làm gốc) và BĐT Bunhiacốpxki. Đông đảo bạn đọc từ các tỉnh, thành trên cả nước có lời giải tốt.
2. Ngoài ra, bạn Võ Văn Vinh (Nghệ An) còn đề xuất và giải đúng bài toán tương tự: trong số các tứ diện thì tỉ số $\dfrac{S_{\text{tp}}}{R^2}$ giữa diện tích toàn phần và bình phương bán kính mặt cầu ngoại tiếp đạt giá trị lớn nhất ở tứ diện đều.

*Nguyễn Đăng Phát*

---

## Bài L1/244

**Đề bài.** $A$ đi về hướng Đông với vận tốc không đổi $v_1 = 15\text{ km/h}$. $B$ ở phía Nam, cách $A$ $6\text{ km}$, đồng thời chuyển động đều với vận tốc $v_2 = 26\text{ km/h}$, theo hướng tạo với phương ngang một góc $\alpha$. Khoảng cách nhỏ nhất giữa chúng là $3\text{ km}$.
1. Xác định hướng đi cụ thể của $B$ (góc $\alpha$)?
2. Tìm thời gian chuyển động khi $A$ và $B$ cách nhau một khoảng nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-03-l1-244.svg' | relative_url }}" alt="Hệ trục tọa độ bài L1/244">
  <figcaption>Hình vẽ bài L1/244</figcaption>
</figure>

**Hướng dẫn.** Chọn hệ trục tọa độ như hình vẽ. Tọa độ của $A$ và $B$ ở thời điểm $t$: $x_1 = v_1 t$; $y_1 = 6$; $x_2 = v_2 t\cos\alpha$; $y_2 = v_2 t\sin\alpha$. Khoảng cách giữa $A$ và $B$ ở thời điểm $t$:
$$S^2 = (x_1 - x_2)^2 + (y_1 - y_2)^2 = (v_1 - v_2\cos\alpha)^2 t^2 + (6 - v_2 t\sin\alpha)^2. \qquad (1)$$

Từ điều kiện $\dfrac{dS^2}{dt} = 0$ rút ra:
$$t_{\min} = \frac{6 v_2 \sin\alpha}{v_1^2 + v_2^2 - 2v_1 v_2 \cos\alpha}. \qquad (2)$$

Thay $t_{\min}$ vào $(1)$ và đặt $S^2 = 3^2 = 9$, rút ra:
$$936\cos^2\alpha - 810\cos\alpha = 0.$$

Suy ra $\alpha_1 \approx 90^\circ$ và $\alpha_2 \approx 30^\circ$.

Từ đó $t_{\min 1} \approx 0{,}17\text{ h} \approx 10\text{ phút}$ và $t_{\min 2} \approx 0{,}35\text{ h} \approx 21\text{ phút}$.

**Nhận xét.** Nhiều em ở Đà Nẵng, Nghệ An, Quảng Trị, TP Hồ Chí Minh, Quảng Bình, Huế, Hải Dương, Hà Nội, Yên Bái, Bắc Ninh, Long An, Nam Định, Quảng Ngãi, Phú Thọ, Vĩnh Phúc, Hà Tĩnh có lời giải đúng và gọn.

*Mai Anh*

---

## Bài L2/244

**Đề bài.** Có một nguồn điện $U$ dao động trong khoảng ($240\text{ V} \div 120\text{ V}$), một ngắt $K$ và 5 đèn: 2 đèn $R_1, R_2$ ghi $(120\text{ V} - 120\text{ W})$; 2 đèn $R_3, R_4$ ghi $(120\text{ V} - 60\text{ W})$; một đèn $R_5$. Yêu cầu không đèn nào được sáng quá định mức, hãy:
1. Mắc một mạch sao cho:
   - Khi $U = 240\text{ V}$ và mở $K$, chỉ có $R_1, R_2$ sáng đúng mức.
   - Khi $U = 220\text{ V}$, đóng $K$, chỉ có $R_1$ sáng đúng mức. Từ đó tính $R_5$.
2. Mắc lại mạch sao cho:
   - Khi $U = 210\text{ V}$, đóng $K$, chỉ có $R_3, R_4, R_5$ sáng đúng mức;
   - Khi $U = 180\text{ V}$, mở $K$, chỉ có $R_3, R_4$ sáng đúng mức.
   Từ đó tính hiệu điện thế định mức và công suất định mức của $R_5$.
3. Mắc lại mạch, có thêm một biến trở $R$, sao cho như $U$ thay đổi từ $240\text{ V}$ đến $120\text{ V}$, sử dụng $R$ vẫn luôn luôn có $R_1, R_2, R_3, R_4$ sáng đúng mức. Tính giá trị lớn nhất của $R$. Tìm điều kiện để cả $R_5$ cũng sáng đúng mức.

**Hướng dẫn giải.** Trước hết tính các điện trở $R_1, R_2, R_3, R_4$ của các đèn (coi như không thay đổi): $R_1 = R_2 = 120\,\Omega$ và $R_3 = R_4 = 240\,\Omega$. Sau đó tìm cách mắc sao cho thỏa mãn được yêu cầu của đề bài, với lưu ý rằng đèn sáng đúng mức khi hiệu điện thế đặt vào nó đúng bằng hiệu điện thế định mức.

Chẳng hạn với trường hợp 1, vì hai đèn $R_1, R_2$ giống nhau và có hiệu điện thế định mức là $120\text{ V}$, cho nên muốn mắc vào nguồn $240\text{ V}$ sao cho $R_1, R_2$ sáng đúng mức thì phải mắc $R_1$ và $R_2$ nối tiếp với nhau vào nguồn. Còn 3 bóng $R_3, R_4, R_5$ còn lại thì mắc thành 1 nhánh thứ hai, nhánh này nối với nhánh $R_1 R_2$ nói trên qua một cái ngắt điện $K$. Phương án mắc $R_3, R_4, R_5$ tùy thuộc vào yêu cầu thứ hai: khi $U = 220\text{ V}$ và đóng $K$ chỉ có $R_1$ sáng đúng mức, nghĩa là hiệu điện thế trên $R_1$ bằng $120\text{ V}$, và do đó phần còn lại (sau khi đóng $K$) phải có hiệu điện thế bằng $220 - 120 = 100\text{ V}$, dựa vào đó tính được $R_5$.

Sơ đồ đơn giản nhất là như sau (Hình 1):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-03-l2-244-h1.svg' | relative_url }}" alt="Sơ đồ mạch điện Hình 1 bài L2/244">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó $R_5 = 120\,\Omega$. Còn các sơ đồ khác gần tương tự nhau:
- Mắc như Hình 2: $R_5 = 2880\,\Omega$. Nếu mắc $R_5$ ở đoạn $BC$ còn $R_3 R_4$ ở đoạn $AB$ thì $R_5 = 240\,\Omega$. Nếu mắc $R_3 \parallel R_4$ vào hai đầu $B, C$ thì $R_5 = 180\,\Omega$. Cũng có thể mắc $R_3 R_5$ vào đoạn $AB$ còn $R_4$ ở đoạn $BC$ thì $R_5 = 240\,\Omega$.
- Cuối cùng, ở Hình 1 nếu mắc $R_5$ nối tiếp $(R_3 \parallel R_4)$ thì $R_5 = 480\,\Omega$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-03-l2-244-h2.svg' | relative_url }}" alt="Sơ đồ mạch điện Hình 2 bài L2/244">
  <figcaption>Hình 2</figcaption>
</figure>

Sử dụng các giá trị khả dĩ đó của $R_5$ để xét tiếp trường hợp 2 và 3 sẽ thấy giá trị nào phù hợp với yêu cầu đề bài:

**Trường hợp 2:**
- Với $R_5 = 120\,\Omega$, mắc sơ đồ $(R_1 \parallel R_2) \text{ nt } (R_3 \parallel R_4, R_5)$, tìm được đèn 5 ghi $(120\text{ V} - 60\text{ W})$; với $R_5 = 120\,\Omega$, mắc 5 đèn thành mạch cầu (Hình 3), tìm được đèn $R_5$ ghi $(30\text{ V} - 7{,}5\text{ W})$; đổi chỗ đèn 1 và đèn 5, tìm được đèn $R_5$ ghi $(90\text{ V} - 67{,}5\text{ W})$.
- Với $R_5 = 240\,\Omega$, mắc sơ đồ $(R_1 \parallel R_2) \text{ nt } (R_3 \parallel R_4 \parallel R_5)$, tìm được đèn $R_5$ ghi $(120\text{ V} - 60\text{ W})$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-03-l2-244-h3.svg' | relative_url }}" alt="Sơ đồ mạch cầu Hình 3 bài L2/244">
  <figcaption>Hình 3</figcaption>
</figure>

**Trường hợp 3:** Sử dụng 3 đèn $R_5$ vừa tìm được ở trên:
- Với đèn $R_5$ $(120\text{ V} - 60\text{ W})$: Mắc $(R_1 \parallel R_2 \parallel R_3 \parallel R_4) \text{ nt } (R \parallel R_5)$ tìm được $R_{\max} = 48\,\Omega$; $U$ phải bằng $240\text{ V}$.
- Với đèn $R_5$ $(30\text{ V} - 7{,}5\text{ W})$: Mắc như trên, $R_{\max} = 40\,\Omega$ khi $K$ mở (khi $K$ đóng $R_{\max} \approx 11\,\Omega$); $U$ phải bằng $150\text{ V}$.
- Với đèn $R_5$ $(90\text{ V} - 67{,}5\text{ W})$: $R_{\max} = 40\,\Omega$; $U = 210\text{ V}$.

**Nhận xét.** Các em có lời giải đúng: Đào Anh Đức (Nghệ An), Đặng Trần Trí (TP Hồ Chí Minh), Nguyễn Ngọc Tuấn (Phú Thọ).

*Mai Anh*
