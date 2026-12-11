---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/242 – T10/242 và L1/242 – L2/242)"
slug: "02-giai-bai-ky-truoc-242"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 246
month: "12"
year: 1997
magazine_pages: "3–9"
pages: "3–9"
lang: vi
permalink: /thtt/246/02-giai-bai-ky-truoc-242/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 246">
</figure>

## Bài T1/242

**Đề bài:** Cho dãy số: $1,\, 2,\, 2,\, 3,\, 3,\, 3,\, 4,\, 4,\, 4,\, 4,\, 5,\, \dots$ (liên tiếp một số $1$, hai số $2$, ba số $3$, $\dots$). Hỏi số hạng thứ $500\,000$ là số nào?

**Lời giải** *(dựa theo Đinh Thị Thêu, 7B₁, THCS Lương Thế Vinh, TX Thái Bình)*:

Đặt $n$ là số hạng thứ $500\,000$ của dãy đó ($n \in \mathbb{N}^*$ (1)). Giả sử trong $500\,000$ số hạng đầu tiên của dãy có $x$ số hạng bằng $n$, ta có $1 \le x \le n$. Từ tính chất của dãy số, ta có phương trình:
$$1 + 2 + 3 + \dots + (n - 1) + x = 500\,000$$
$$\Leftrightarrow (n - 1)n : 2 + x = 500\,000$$
$$\Leftrightarrow (n - 1)n + 2x = 1\,000\,000.$$

Do $x \ge 1$ nên $(n - 1)n < 1\,000\,000$, suy ra $n < 1001$ (2).

Do $x \le n$ nên $(n - 1)n + 2x < (n + 1)n$. Do đó $1\,000\,000 < (n + 1)n$, hay $n > 999$ (3). Kết hợp (1), (2), (3), ta có số hạng cần tìm là $1000$.

**Nhận xét:** Có $246$ bài giải, trong đó có $13$ bài giải sai. Có bài thậm chí cho đáp số là $250\,000\,000\,000$, bỏ qua điều nhận xét đơn giản là đương nhiên số hạng thứ $n$ phải bé hơn $n$. Nhiều bạn ở Thái Bình, Thái Nguyên, Nghệ An, Thanh Hóa, Hải Dương, Bắc Giang, Hà Nội... có lời giải tốt.

*Đặng Viễn*

## Bài T2/242

**Đề bài:** $a, b, c$ là ba số tùy ý thuộc $[\alpha; \beta]$ ($\alpha < \beta$) và thỏa mãn điều kiện: $a + b + c = \alpha + \beta + \gamma$ với $\alpha \le \gamma \le \beta$. Chứng minh rằng:
$$a^2 + b^2 + c^2 \le \alpha^2 + \beta^2 + \gamma^2.$$

**Lời giải:** Nhiều bạn có nhận xét: không cần tới giả thiết $\alpha \le \gamma \le \beta$ (một số bạn không dùng giả thiết này nhưng lại không bày tỏ ý kiến của mình?). Sau đây là lời giải không cần giả thiết $\alpha \le \gamma \le \beta$:

Vì $\alpha \le a; b; c \le \beta$ nên:
$$(a - \alpha)(b - \alpha)(c - \alpha) + (\beta - a)(\beta - b)(\beta - c) \ge 0$$
$$\Rightarrow (\beta - \alpha)\big[ab + bc + ca - (a + b + c)(\alpha + \beta) + \alpha^2 + \alpha\beta + \beta^2\big] \ge 0$$
$$\Rightarrow ab + bc + ca - (a + b + c)(\alpha + \beta) + \alpha^2 + \alpha\beta + \beta^2 \ge 0.$$

Nhân hai vế với $2$ rồi cộng từng vế nhận được với $a^2 + b^2 + c^2$ ta có:
$$(a + b + c)^2 - 2(a + b + c)(\alpha + \beta) + (\alpha + \beta)^2 + \alpha^2 + \beta^2 \ge a^2 + b^2 + c^2$$
$$\Rightarrow (a + b + c - \alpha - \beta)^2 + \alpha^2 + \beta^2 \ge a^2 + b^2 + c^2$$
$$\Rightarrow \gamma^2 + \alpha^2 + \beta^2 \ge a^2 + b^2 + c^2.$$

Nếu $\gamma \in [\alpha; \beta]$ thì đẳng thức xảy ra $\Leftrightarrow (a; b; c)$ là một hoán vị của $\alpha, \beta, \gamma$.

Nếu $\gamma \notin [\alpha; \beta]$ thì đẳng thức không xảy ra.

**Nhận xét:**
1. Có bạn nhận xét sai: $\gamma \in [\alpha; \beta]$ thì bất đẳng thức không đúng.
2. Có bạn mắc sai lầm: Dùng bất đẳng thức Bunhiacôpski dẫn đến $a^2 + b^2 + c^2 \ge \dfrac{(a+b+c)^2}{3}$ và $\alpha^2 + \beta^2 + \gamma^2 \ge \dfrac{(\alpha+\beta+\gamma)^2}{3}$ để từ đó suy ra $a^2 + b^2 + c^2 \le \alpha^2 + \beta^2 + \gamma^2$ (vì $a + b + c = \alpha + \beta + \gamma$) (?).
3. Một số bạn chia thành quá nhiều trường hợp nên lời giải quá phức tạp.
4. Các bạn có lời giải và nhận xét tốt tiêu biểu: Kim Đình Thái, Nguyễn Tuấn Tài (Vĩnh Phúc), Vũ Anh Tuấn (Thái Bình), Trần Đức Thịnh (Nam Định), Nguyễn Tiến Khải (Quảng Ngãi), Nguyễn Trung Quân (Nam Định), Vũ Thành Long (Hải Dương), Trần Tuấn Anh (Khánh Hòa)...
5. Lưu ý: một số bạn không ghi đủ họ và tên, lớp, trường, huyện, tỉnh ở từng bài giải nên không thể đoán là lời giải của ai! Mong các bạn lưu ý.

*Lê Thống Nhất*

## Bài T3/242

**Đề bài:** Giải hệ phương trình sau:
$$\begin{cases} x^2 + y^2 = \dfrac{1}{2} & (1) \\ 4x(x^3 - x^2 + x - 1) = y^2 + 2xy - 2 & (2) \end{cases}$$

**Lời giải** *(của Kim Đình Thái, 8B, Chuyên Yên Lạc, Vĩnh Phúc)*:

Ta có:
$$(2) \Leftrightarrow 4x^4 - 4x^3 + 4x^2 - 4x - y^2 - 2xy + 2 = 0, \tag{3}$$
$$(1) \Leftrightarrow 2x^2 + 2y^2 = 1. \tag{4}$$

Từ (3) và (4) ta có:
$$(4x^4 - 4x^3 + x^2) + (4x^2 - 4x + 1) + (y^2 - 2xy + x^2) = 0$$
$$\Leftrightarrow x^2(2x - 1)^2 + (2x - 1)^2 + (y - x)^2 = 0$$
$$\Leftrightarrow (2x - 1)^2(x^2 + 1) + (y - x)^2 = 0. \tag{5}$$

Do $(2x - 1)^2 \ge 0;\; x^2 + 1 > 0;\; (y - x)^2 \ge 0$ nên:
$$(5) \Leftrightarrow \begin{cases} (2x - 1)^2 = 0 \\ (y - x)^2 = 0 \end{cases} \Leftrightarrow \begin{cases} 2x - 1 = 0 \\ y - x = 0 \end{cases}$$

Từ đó ta rút ra $x = y = \dfrac{1}{2}$.

Thử lại ta thấy nghiệm $x = y = \dfrac{1}{2}$ thỏa mãn hệ phương trình đã cho.

**Nhận xét:**
1. Hầu hết các lời giải gửi đến đều đúng.
2. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Tây, Bắc Ninh, Hà Nội, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bạc Liêu... có lời giải tốt.

*Tổ Nguyên*

## Bài T4/242

**Đề bài:** Cho một hình chữ nhật có chu vi là $P$ và diện tích $S$. Hãy chứng minh:
$$P \ge \frac{32S}{2S + P + 2}.$$

**Lời giải:** Gọi hai cạnh hình chữ nhật là $a$ và $b$ ($a, b > 0$). Áp dụng bất đẳng thức Côsi cho các số dương ta có:
$$a + b \ge 2\sqrt{ab}, \qquad a + 1 \ge 2\sqrt{a}, \qquad b + 1 \ge 2\sqrt{b}.$$

Suy ra:
$$(a + b)(a + 1)(b + 1) \ge 8ab$$
$$\Rightarrow (a + b)(ab + a + b + 1) \ge 8ab$$
$$\Rightarrow 2(a + b) \ge \frac{32ab}{2ab + 2(a + b) + 2}$$
hay
$$P \ge \frac{32S}{2S + P + 2}.$$

Dấu $=$ xảy ra khi $a = b = 1$.

**Nhận xét:** Đông đảo các bạn học sinh THCS ở khắp các tỉnh thành trong cả nước (Yên Bái, Thái Nguyên, Quảng Ninh, Hải Phòng, Bắc Giang, Bắc Ninh, Hải Dương, Hưng Yên, Phú Thọ, Vĩnh Phúc, Hà Tây, Thái Bình, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên – Huế, Đà Nẵng, Quảng Nam, Bình Định, Quảng Ngãi, Khánh Hòa, Đắc Lắc, Bình Thuận, Tây Ninh, Bà Rịa – Vũng Tàu, Bình Dương, TP. Hồ Chí Minh, Long An, Bạc Liêu) đã gửi lời giải tốt.

*Vũ Kim Thủy*

## Bài T5/242

**Đề bài:** Trong mặt phẳng cho đường tròn $(O, R)$ và một điểm $P$ cố định không nằm trên đường tròn ($OP = d \ne R$). Một dây cung $MN$ thay đổi của đường tròn sao cho luôn được nhìn từ $P$ dưới một góc vuông: $\widehat{MPN} = 90^\circ$. Tìm quỹ tích điểm $Q$, đối xứng với $P$ qua $MN$. Biện luận.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-02-t5-242.svg' | relative_url }}" alt="Hình vẽ Bài T5/242">
  <figcaption>Hình vẽ Bài T5/242</figcaption>
</figure>

**Lời giải:** Gọi $H$ là hình chiếu (vuông góc) của $P$ trên $MN$, thế thì $H$ là trung điểm của $PQ$; $S$ là trung điểm dây cung $MN$ và $\omega$ là trung điểm của $OP$. Dễ thấy rằng:
$$\omega S = \omega H = \frac{1}{2}OQ. \tag{1}$$

Lại có (công thức đường trung tuyến):
$$2(SO^2 + SP^2) = OP^2 + 4\omega S^2. \tag{2}$$

Do đó:
$$\widehat{MPN} = 90^\circ \Leftrightarrow SP = \frac{1}{2}MN = SM$$
$$\Leftrightarrow SO^2 + SP^2 = SO^2 + SM^2 = OM^2$$
$$\Leftrightarrow SO^2 + SP^2 = R^2. \tag{3}$$

Từ (1), (2) và (3) suy ra:
$$\widehat{MPN} = 90^\circ \Leftrightarrow 4\omega S^2 = OQ^2 = 2R^2 - OP^2 \tag{4}$$
$$\Leftrightarrow OQ = 2\omega S = \sqrt{2R^2 - OP^2} \quad (\text{nếu } OP = d \le R\sqrt{2}).$$

Ta đi đến kết luận:
1. Nếu $OP = d < R\sqrt{2}$: $\{Q = Đ(P) \mid \widehat{MPN} = 90^\circ\}$ là đường tròn tâm $O$, bán kính $\rho = \sqrt{2R^2 - OP^2}$.
2. Nếu $OP = d = R\sqrt{2}$: $\{Q\} = \{O\}$ (đường tròn điểm).
3. Nếu $OP = d > R\sqrt{2}$: $\{Q\} = \varnothing$, tức không có quỹ tích.

**Nhận xét:**
1. Hầu hết các bạn tham gia giải bài toán này đều tách bạch hai phần chứng minh thuận đảo, nên lời giải thường dài dòng. Tuy nhiên, đối với bài toán này cũng như một số bài toán quỹ tích khác, không nhất thiết phải trình bày riêng rẽ hai phần thuận đảo nếu những định lý hình học được sử dụng trong chứng minh có định lý đảo cũng đúng. Chẳng hạn như đối với bài toán này chúng ta đã sử dụng định lý sau đây: *Một tam giác là vuông khi và chỉ khi có một đường trung tuyến ứng với một cạnh bằng nửa cạnh đó.*
2. Các bạn có lời giải tốt tiêu biểu: Nguyễn Đình Hà (Hà Nội), Hoàng Tùng (Bắc Ninh), Chu Mạnh Dũng (Bắc Giang), Tô Minh Hoàng (Hải Dương), Vũ Ngọc Minh, Nguyễn Hoàng Long, Phạm Đức Hiệp (Hải Phòng), Nguyễn Phi Lễ (Thanh Hóa), Huỳnh Minh Việt (Quảng Nam), Trần Thế Minh (Bạc Liêu).

*Nguyễn Đăng Phát*

## Bài T6/242

**Đề bài:** Giả sử $x$ và $y$ là các số nguyên dương sao cho $x^2 + y^2 + 6$ chia hết cho $xy$. Chứng minh rằng $\dfrac{x^2 + y^2 + 6}{xy}$ là lập phương của một số tự nhiên.

**Lời giải** *(của bạn Đoàn Mạnh Hà, 11CT Trần Phú, Hải Phòng)*:

Giả sử
$$x^2 + y^2 + 6 = pxy \quad (p \in \mathbb{Z}^+). \tag{1}$$

Trong tất cả các số nguyên dương $(x, y)$ thỏa mãn (1), giả sử $(x_0, y_0)$ là cặp số có $x_0 + y_0$ bé nhất. Không giảm tổng quát giả sử $x_0 \le y_0$.

Xét phương trình
$$y^2 - px_0 y + x_0^2 + 6 = 0. \tag{2}$$

Ta thấy $y_0$ là nghiệm của (2). Gọi $y_1$ là nghiệm còn lại của (2) thì theo định lí Vi-ét ta có:
$$\begin{cases} y_0 + y_1 = px_0 & (3) \\ y_0 y_1 = x_0^2 + 6 & (4) \end{cases}$$

Ta có $(x_0, y_1)$ thỏa mãn (1), do đó $y_0 \le y_1$.
- Nếu $x_0 = y_0$ thì từ (1): $p = 2 + \dfrac{6}{x_0^2} \Rightarrow x_0 = 1 \Rightarrow p = 8$.
- Nếu $y_0 = y_1$ thì từ (4) ta có $(y_0 - x_0)(y_0 + x_0) = 6$. Điều này không xảy ra vì $y_0 - x_0$ và $y_0 + x_0$ cùng tính chẵn lẻ mà $6 = 1 \cdot 6 = 2 \cdot 3$.
- Nếu $x_0 < y_0 < y_1 \Rightarrow y_0 \ge x_0 + 1,\; y_1 \ge x_0 + 2$. Từ (4) suy ra:
  $$x_0^2 + 6 \ge (x_0 + 1)(x_0 + 2) \Rightarrow 4 \ge 3x_0 \Rightarrow x_0 = 1 \Rightarrow y_0 y_1 = 7 \Rightarrow y_0 = 1 \text{ và } y_1 = 7,$$
  vô lý vì $x_0 < y_0$.

Tóm lại ta phải có $p = 8 = 2^3$.

**Nhận xét:** Bài toán này có nhiều bạn giải đúng và cũng nhiều bạn giải sai. Nhiều bạn khẳng định rằng chỉ có cặp $(1, 1)$ và $(1, 7)$ là thỏa mãn điều kiện bài toán. Thực ra có vô số cặp số nguyên dương $(x, y)$ thỏa mãn (1). Chẳng hạn xét dãy $(u_n)$ với $u_0 = u_1 = 1$, $u_{n+2} = 8u_{n+1} - u_n$ *(bản in gốc ghi nhầm là $8u_{n+n} - u_n$)*. Khi đó dễ dàng kiểm tra được $(u_n, u_{n+1})$ thỏa mãn (1) với mọi $n$. Nhiều bạn ở Bắc Giang, Vinh, Hải Phòng, Vĩnh Phú, Thanh Hóa, Thái Bình, Hà Tây, Đà Nẵng, Bắc Ninh, Hải Dương, Khánh Hòa, Hà Nội, TP. Hồ Chí Minh, Yên Bái có lời giải khá tốt.

*Đặng Hùng Thắng*

## Bài T7/242

**Đề bài:** Chứng minh rằng với đa thức tùy ý $P(x)$ bậc $n \ge 1$ có $n$ nghiệm thực khác nhau $x_1, x_2, \dots, x_n$ ta có đẳng thức:
$$\frac{P''(x_1)}{[P'(x_1)]^3} + \frac{P''(x_2)}{[P'(x_2)]^3} + \dots + \frac{P''(x_n)}{[P'(x_n)]^3} = 0.$$

**Lời giải:** Không mất tổng quát, giả sử $P(x) = (x - x_1)(x - x_2)\dots(x - x_n)$. Viết biểu thức $\dfrac{1}{P^2(x)}$ dưới dạng:
$$\frac{1}{P^2(x)} = \sum_{i=1}^n \left[\frac{a_i}{x - x_i} + \frac{b_i}{(x - x_i)^2}\right], \tag{1}$$
trong đó $a_i, b_i$ ($i = \overline{1, n}$) là các hằng số mà ta sẽ xác định ở sau.

Với mỗi $i = \overline{1, n}$, ta viết lại (1) dưới dạng:
$$1 = P^2(x) \cdot \frac{a_i}{x - x_i} + P^2(x) \cdot \frac{b_i}{(x - x_i)^2} + P^2(x) \sum_{\substack{j=1 \\ j \ne i}}^n \left[\frac{a_j}{x - x_j} + \frac{b_j}{(x - x_j)^2}\right]. \tag{2}$$

Cho $x \to x_i$, với lưu ý rằng:
$$\lim_{x \to x_i} P^2(x) \frac{a_i}{x - x_i} = 0, \qquad \lim_{x \to x_i} P^2(x) \sum_{\substack{j=1 \\ j \ne i}}^n \left[\frac{a_j}{x - x_j} + \frac{b_j}{(x - x_j)^2}\right] = 0,$$
và
$$\lim_{x \to x_i} P^2(x) \frac{b_i}{(x - x_i)^2} = b_i \lim_{x \to x_i} \left[\frac{P(x) - P(x_i)}{x - x_i}\right]^2 = b_i [P'(x_i)]^2,$$
từ (2) ta được:
$$b_i = \frac{1}{[P'(x_i)]^2} \quad \forall i = \overline{1, n}.$$

Lấy đạo hàm cả hai vế của (2) ta có:
$$0 = 2P(x)P'(x)\frac{a_i}{x - x_i} - P^2(x)\frac{a_i}{(x - x_i)^2} + 2P(x)P'(x)\frac{b_i}{(x - x_i)^2} - P^2(x)\frac{2b_i(x - x_i)}{(x - x_i)^4}$$
$$+ 2P(x)P'(x)\sum_{\substack{j=1 \\ j \ne i}}^n \left[\frac{a_j}{x - x_j} + \frac{b_j}{(x - x_j)^2}\right] - P^2(x)\sum_{\substack{j=1 \\ j \ne i}}^n \left[\frac{a_j}{(x - x_j)^2} + \frac{2b_j}{(x - x_j)^3}\right] \quad \forall i = \overline{1, n}. \tag{3}$$

Cho $x \to x_i$, với lưu ý rằng:
$$\lim_{x \to x_i} \frac{P(x)}{x - x_i} = P'(x_i), \qquad \lim_{x \to x_i} P(x) = 0,$$
và
$$\lim_{x \to x_i} \frac{P'(x) - \dfrac{P(x)}{x - x_i}}{x - x_i} = \lim_{x \to x_i} \frac{(x - x_i)P'(x) - P(x)}{(x - x_i)^2} = \lim_{x \to x_i} \frac{P'(x) + (x - x_i)P''(x) - P'(x)}{2(x - x_i)} = \frac{1}{2}P''(x_i)$$
(theo quy tắc Lôpitan), từ (3) ta được:
$$0 = a_i [P'(x_i)]^2 + b_i P'(x_i)P''(x_i) \quad \forall i = \overline{1, n}$$
$$\Rightarrow a_i = -b_i \frac{P''(x_i)}{P'(x_i)} = -\frac{P''(x_i)}{[P'(x_i)]^3} \quad \forall i = \overline{1, n}$$
$$\Rightarrow \sum_{i=1}^n a_i = -\sum_{i=1}^n \frac{P''(x_i)}{[P'(x_i)]^3}.$$

Mặt khác, sau khi nhân cả hai vế của (1) với $x$ rồi cho $x \to \infty$ ta sẽ được $\sum\limits_{i=1}^n a_i = 0$.

Suy ra:
$$\sum_{i=1}^n \frac{P''(x_i)}{[P'(x_i)]^3} = 0 \quad (\text{Đpcm}).$$

**Nhận xét:** Tòa soạn nhận được lời giải của $11$ bạn gửi tới. Trong số đó có $8$ bạn cho lời giải sai vì đã mắc phải sai lầm cơ bản sau: $\sum\limits_{i=1}^n A_i B_i = \left(\sum\limits_{i=1}^n A_i\right)\left(\sum\limits_{i=1}^n B_i\right)$ (!?). Trong $3$ bạn còn lại có $2$ bạn (ở TP. Hồ Chí Minh) cho lời giải thiếu chính xác và một bạn (ở Đông Anh – Hà Nội) cho lời giải quá rườm rà.

*Nguyễn Khắc Minh*

## Bài T8/242

**Đề bài:** Trong tam giác $ABC$ có một góc không nhỏ hơn $\dfrac{2\pi}{3}$. Chứng minh rằng:
$$\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} \ge 4 - \sqrt{3}.$$

**Lời giải** *(của đa số các bạn)*:

Giả sử $A \ge \dfrac{2\pi}{3}$. Khi đó $\dfrac{A}{2} \in \left[\dfrac{\pi}{3}, \dfrac{\pi}{2}\right)$. Ta có:
$$\operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} = \frac{\sin\dfrac{B+C}{2}}{\cos\dfrac{B}{2}\cos\dfrac{C}{2}} = \frac{\sin\dfrac{B+C}{2}}{\dfrac{1}{2}\left(\cos\dfrac{B+C}{2} + \cos\dfrac{B-C}{2}\right)}$$
$$\ge \frac{\sin\dfrac{B+C}{2}}{\dfrac{1}{2}\left(\cos\dfrac{B+C}{2} + 1\right)} = \frac{\sin\dfrac{B+C}{2}}{\cos^2\dfrac{B+C}{4}} = 2\operatorname{tg}\frac{B+C}{4} = 2\operatorname{tg}\left(\frac{\pi}{4} - \frac{A}{4}\right).$$

Do vậy:
$$\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} \ge \operatorname{tg}\frac{A}{2} + 2\operatorname{tg}\left(\frac{\pi}{4} - \frac{A}{4}\right). \tag{*}$$

Nhận xét rằng hàm số $f(A) = \operatorname{tg}\dfrac{A}{2} + 2\operatorname{tg}\left(\dfrac{\pi}{4} - \dfrac{A}{4}\right)$ đồng biến trong $\left[\dfrac{2\pi}{3}, \pi\right)$. Thật vậy:
$$f'(A) = \frac{1}{2\cos^2\dfrac{A}{2}} - \frac{1}{2\cos^2\left(\dfrac{\pi}{4} - \dfrac{A}{4}\right)} = \frac{\cos^2\left(\dfrac{\pi}{4} - \dfrac{A}{4}\right) - \cos^2\dfrac{A}{2}}{2\cos^2\dfrac{A}{2}\cos^2\left(\dfrac{\pi}{4} - \dfrac{A}{4}\right)} > 0.$$

Do đó, từ $(*)$ ta có:
$$\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} \ge \operatorname{tg}\frac{\pi}{3} + 2\operatorname{tg}\frac{\pi}{12} = 4 - \sqrt{3}$$
(do $\operatorname{tg}\dfrac{\pi}{12} = 2 - \sqrt{3}$).

Rõ ràng, dấu đẳng thức xảy ra khi và chỉ khi $A = \dfrac{2\pi}{3};\; B = C = \dfrac{\pi}{6}$.

**Nhận xét:**
1. Có rất nhiều bạn chứng minh trực tiếp bất đẳng thức $\operatorname{tg}\dfrac{A}{2} + 2\operatorname{tg}\left(\dfrac{\pi}{4} - \dfrac{A}{4}\right) \ge \operatorname{tg}\dfrac{\pi}{3} + 2\operatorname{tg}\dfrac{\pi}{12}$ không sử dụng đạo hàm.
2. Số lượng các bạn giải được bài này tương đối nhiều, từ nhiều tỉnh trong cả nước (Đồng Tháp, Cần Thơ, Phú Yên, Bến Tre, Sơn La, Khánh Hòa, Lâm Đồng, Bà Rịa – Vũng Tàu, Vĩnh Long, Quảng Nam, Bình Định, Ninh Bình, Nam Định, Quảng Bình, Hà Nội, TP. HCM, Hải Phòng, Thanh Hóa, Nghệ An, Đắc Lắc, Vĩnh Phúc, Yên Bái, Bắc Giang, Phú Thọ, Quảng Ngãi, Thái Bình, Thừa Thiên – Huế, Hải Dương, Đà Nẵng, Hà Tây).

*Nguyễn Văn Mậu*

## Bài T9/242

**Đề bài:** Giả sử $M$ là một điểm thuộc miền tam giác $ABC$. Chứng minh rằng $MA + MB + MC > 6r$, trong đó $r$ là bán kính đường tròn nội tiếp tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-02-t9-242.svg' | relative_url }}" alt="Hình vẽ Bài T9/242">
  <figcaption>Hình vẽ Bài T9/242</figcaption>
</figure>

**Lời giải:** Đặt $x, y, z$ là các khoảng cách từ $M$ tương ứng tới các cạnh $BC, CA, AB$. Hạ đường cao $AH$ và đường vuông góc $MA_1$ xuống $BC$, ta có $AM + MA_1 \ge AH$ hay là $AM \ge 2S_{ABC} : BC - x$ (dấu bằng xảy ra khi và chỉ khi $A_1 \equiv H$). Với $BM, CM$ ta cũng có các bất đẳng thức tương tự, và thu được kết quả sau đây bằng cách cộng chúng vế với vế *(bản in gốc in nhầm dấu $\le$ thành $\ge$ ở dòng đầu)*:
$$AM + BM + CM \ge 2S_{ABC}\left(\frac{1}{BC} + \frac{1}{CA} + \frac{1}{AB}\right) - (x + y + z)$$
$$= r(BC + CA + AB)\left(\frac{1}{BC} + \frac{1}{CA} + \frac{1}{AB}\right) - (x + y + z). \tag{1}$$

Mặt khác, theo bất đẳng thức Cauchy, ta có hạng tử thứ nhất của (1) lớn hơn hoặc bằng $9r$, còn theo bất đẳng thức Ecdốtsơ[^1] thì $0{,}5(MA + MB + MC) \ge x + y + z$ *(bản in gốc in nhầm vế trái là $0{,}5(BC + CA + AB)$)*. Đem thay vào (1), suy được đpcm (dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều, nhận $M$ làm tâm).

[^1]: *Tuyển Tập 30 năm Tạp chí TH & TT*, tr. 254.

**Nhận xét:** Có $115$ bài giải, tất cả đều giải đúng. Ngoài cách giải trên, còn nhiều cách giải khác trong đó phải dùng những bất đẳng thức tuy chứng minh không khó nhưng bài giải không nêu rõ tài liệu tham khảo, chẳng hạn $h_a + h_b + h_c \ge 9r$. Bài giải tốt gồm có: Nguyễn Ngọc Thắng (Phú Thọ), Phạm Tuấn Lê (Hà Nội), Trần Anh Quân (Yên Bái), Hoàng Tùng (Bắc Ninh), Nguyễn Duy Tân (Vĩnh Phúc), Lê Văn Cường (Ninh Bình), Trần Hữu Lực (Quảng Bình), Trần Bá Đôn (Huế), Lê Thế Tân (Đắc Lắc).

*Đặng Viễn*

## Bài T10/242

**Đề bài** *(bản in gốc ghi nhầm tiêu đề là Bài T10/2H2)*: Giả sử $M$ là một điểm chuyển động trong miền tam giác $ABC$, là đáy của tứ diện đều $ABCD$. Gọi $A', B'$ và $C'$ là hình chiếu vuông góc của $M$ lần lượt trên các mặt $BCD, CDA$ và $DAB$. Chứng minh rằng trọng tâm $G$ của tam giác $A'B'C'$ chuyển động trong một miền tam giác $A_1B_1C_1$ nằm trong tứ diện và song song với đáy $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-02-t10-242a.svg' | relative_url }}" alt="Tam giác đều ABC với điểm M và các khoảng cách x, y, z">
  <figcaption>Hình 1 — Bài T10/242</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-02-t10-242b.svg' | relative_url }}" alt="Tứ diện đều ABCD và miền tam giác A1B1C1">
  <figcaption>Hình 2 — Bài T10/242</figcaption>
</figure>

### Lời giải 1
Gọi $x, y$ và $z$ lần lượt là khoảng cách từ $M$ đến các cạnh $BC, CA, AB$ và $h$ là chiều cao của tam giác đều $ABC$. Thế thì ta có:
$$\overrightarrow{OM} = \frac{x}{h}\overrightarrow{OA} + \frac{y}{h}\overrightarrow{OB} + \frac{z}{h}\overrightarrow{OC} \quad (\forall O). \tag{1}$$

Lại gọi $A_0, B_0$ và $C_0$ lần lượt là trọng tâm các mặt (tam giác đều) $BCD, CDA$ và $DAB$; thế thì ta có:
$$\frac{MA'}{AA_0} = \frac{V(MBCD)}{V(ABCD)} = \frac{S(MBC)}{S(ABC)} = \frac{x}{h}.$$

Vì $\overrightarrow{MA'} \parallel \overrightarrow{AA_0}$, nên ta được:
$$\overrightarrow{MA'} = \frac{x}{h}\overrightarrow{AA_0} = -\frac{4}{3}\frac{x}{h}\overrightarrow{OA}.$$

Tương tự, ta được:
$$\overrightarrow{MB'} = -\frac{4}{3}\frac{y}{h}\overrightarrow{OB}, \qquad \overrightarrow{MC'} = -\frac{4}{3}\frac{z}{h}\overrightarrow{OC}. \tag{2}$$

Từ (1) và (2) ta được:
$$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = -\frac{4}{3}\overrightarrow{OM}. \tag{3}$$

Vì $G$ là trọng tâm tam giác $A'B'C'$, nên:
$$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = 3\overrightarrow{MG}. \tag{4}$$

Từ (3) và (4) suy ra: $G$ là trọng tâm tam giác $A'B'C'$ cần và đủ là:
$$3\overrightarrow{MG} = -\frac{4}{3}\overrightarrow{OM}, \quad \text{hay:} \quad \overrightarrow{OG} = \frac{5}{9}\overrightarrow{OM}. \tag{5}$$

Vậy $G = V_O^{5/9}(M)$ là ảnh của $M$ trong phép vị tự tâm $O$, tỉ số $k = \dfrac{5}{9}$. Ta đi đến kết luận:

Khi $M$ chuyển động trong miền tam giác $ABC$ thì $G$ chuyển động trong miền tam giác $A_1B_1C_1$ nằm trong tứ diện và song song với đáy $ABC$, trong đó $A_1, B_1$ và $C_1$ được xác định bởi:
$$\frac{\overline{OA_1}}{\overline{OA}} = \frac{\overline{OB_1}}{\overline{OB}} = \frac{\overline{OC_1}}{\overline{OC}} = \frac{5}{9}.$$

### Lời giải 2 *(của Đoàn Mạnh Hà, 11T, PTTHNK Trần Phú, Hải Phòng)*
Giả sử $M$ là một điểm tùy ý nằm trong tứ diện đều $ABCD$; $A', B', C'$ và $D'$ lần lượt là hình chiếu của $M$ trên các mặt $BCD, CDA, DAB$ và $ABC$. Gọi $O$ là trọng tâm của tứ diện đều $ABCD$ và $D_0 = (DO) \cap (ABC)$ ($D_0$ cũng là trọng tâm của mặt $ABC$). Thế thì ta có:
$$\frac{MD'}{OD_0} = \frac{V(MABC)}{V(OABC)} = \frac{V(MABC)}{\dfrac{1}{4}V(ABCD)},$$
hay là:
$$V(ABCD)\cdot MD' = \frac{4}{3}V(MABC)\cdot DO.$$

Vì $\overrightarrow{MD'} \parallel \overrightarrow{DO}$, nên ta được:
$$V(ABCD)\overrightarrow{MD'} = \frac{4}{3}V(MABC)(\overrightarrow{MO} - \overrightarrow{MD}).$$

Chứng minh tương tự ta được các hệ thức sau:
$$V(ABCD)\overrightarrow{MA'} = \frac{4}{3}V(MBCD)(\overrightarrow{MO} - \overrightarrow{MA}),$$
$$V(ABCD)\overrightarrow{MB'} = \frac{4}{3}V(MCDA)(\overrightarrow{MO} - \overrightarrow{MB}),$$
$$V(ABCD)\overrightarrow{MC'} = \frac{4}{3}V(MDAB)(\overrightarrow{MO} - \overrightarrow{MC}).$$

Mặt khác, lại có (vì $M \in$ miền tứ diện $ABCD$):
$$V(MBCD)\overrightarrow{MA} + V(MCDA)\overrightarrow{MB} + V(MDAB)\overrightarrow{MC} + V(MABC)\overrightarrow{MD} = \vec{0}$$
và $V(MBCD) + V(MCDA) + V(MDAB) + V(MABC) = V(ABCD)$.

Từ các hệ thức trên ta được:
$$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} + \overrightarrow{MD'} = \frac{4}{3}\overrightarrow{MO}.$$

Đặc biệt, $M \in$ miền tam giác $[ABC]$ thì $M \equiv D'$ và ta được:
$$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = \frac{4}{3}\overrightarrow{MO}.$$

Do đó: $G$ là trọng tâm $A'B'C' \Leftrightarrow 3\overrightarrow{MG} = \dfrac{4}{3}\overrightarrow{MO} \Leftrightarrow \overrightarrow{OG} = \dfrac{5}{9}\overrightarrow{OM}$.

Từ đó suy ra: $\{M\} = \text{Miền } [ABC] \Leftrightarrow \{G\} = \text{Miền } [A_1B_1C_1] = V_O^{5/9}(\text{Miền } [ABC])$.

**Nhận xét:**
1. Tuy bài toán không hỏi quỹ tích của $G$, nhưng nhiều bạn đã đặt vấn đề tìm quỹ tích của $G$ và cho lời giải đúng và chặt chẽ. Có ba bạn sử dụng phương pháp tọa độ cũng đi đến kết quả. Đáng tiếc, cũng còn một đôi bạn giải sai.
2. Bạn Đỗ Đức Hạnh (11T, ĐHKHTN – ĐHQG Hà Nội) còn sử dụng phương pháp tâm tỉ cự, đặc biệt sử dụng tính chất chiếu được của tâm tỉ cự vào việc giải bài toán trên. Bạn Nguyễn Công Minh (11T, trường PTTH Hà Nội – Amsterdam) còn đề xuất bài toán tổng quát: *Thay tứ diện đều bằng tứ diện bất kì, thay phép chiếu vuông góc bằng phép chiếu song song lên các mặt theo phương ảnh đường trọng tuyến tương ứng.*
3. Ngoài ba bạn Hà, Hạnh và Công, các bạn có lời giải tốt gồm: Nguyễn Tiến Mạnh (Bắc Giang), Đặng Anh Tuấn (Hải Phòng), Trần Nam Dũng (Nghệ An), Lê Quang Nẫm (TP. Hồ Chí Minh).

*Nguyễn Đăng Phát*

## Bài L1/242

**Đề bài:** Khi quả bóng tennis rơi từ độ cao $H$ xuống va chạm vào chiếc vợt tennis đứng yên, thì nó nảy lên đến độ cao nhỏ hơn, chỉ bằng $0{,}9H$. Hỏi phải cho chiếc vợt tennis chuyển động lên phía trên với vận tốc lúc sắp va chạm bằng bao nhiêu để quả bóng lại nảy lên đến độ cao $H$ như trước.

**Hướng dẫn giải:** Gọi $W$ là cơ năng của quả bóng lúc trước khi va chạm. Theo đề bài, sau khi va chạm cơ năng của quả bóng chỉ còn bằng $0{,}9W$, còn $0{,}1W$ biến thành nhiệt. Để khảo sát chuyển động của quả bóng, chọn hệ quy chiếu chuyển động cùng với vợt lên trên với vận tốc $u$ ($u$ là vận tốc phải tìm); trong hệ quy chiếu này, vợt đứng yên, còn quả bóng ở độ cao $H$ có vận tốc $u$ hướng xuống. Áp dụng định luật bảo toàn cơ năng (xét lúc trước va chạm) ta có:
$$0{,}9\left(mgH + \frac{mu^2}{2}\right) = mgH.$$

Suy ra:
$$u = \frac{\sqrt{2gH}}{3}.$$

**Nhận xét:** Các em có lời giải đúng và gọn: Ngô Trí Lê Minh (Nghệ An), Nguyễn Phúc Hải (Quảng Ninh).

*Mai Anh*

## Bài L2/242

**Đề bài:** Nhờ hệ gương cầu đồng tâm người ta nhận được ảnh của Mặt trời trên màn (hình vẽ). Có thể thay hệ bằng một thấu kính hội tụ mỏng có tiêu cự $f$ bằng bao nhiêu để cũng cho ảnh cùng kích thước? Biết rằng bán kính của các gương $R_1 = 12\text{ cm}$, $R_2 = 30\text{ cm}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-02-l2-242.svg' | relative_url }}" alt="Hệ gương cầu đồng tâm Bài L2/242">
  <figcaption>Hệ gương cầu đồng tâm Bài L2/242</figcaption>
</figure>

**Hướng dẫn giải:** Từ sơ đồ tạo ảnh qua hệ gương ($AB \xrightarrow{G_1} A_1B_1 \xrightarrow{G_2} A_2B_2$) và qua thấu kính ($AB \xrightarrow{L} A'B'$), tính độ phóng đại $k$ qua hệ và $k'$ qua thấu kính. Từ điều kiện để $A_2B_2 = A'B'$, suy ra phải có $|k| = |k'|$.

Muốn vậy $\left|\dfrac{d_1' d_2'}{d_1 d_2}\right| = \left|-\dfrac{f}{d_1}\right|$, tìm được:
$$f = \frac{R_1 R_2}{2(R_2 - R_1)} = 10\text{ cm}.$$

**Nhận xét:** Các em có lời giải đúng và gọn: Nguyễn Trung Dũng (Nam Ninh), Hồ Linh Phi (Nghệ An), Trịnh Minh Tuấn (Thanh Hóa), Lưu Thị Minh Nguyệt (Vĩnh Phú), Lê Hải Thành (Quảng Bình).

*Mai Anh*
