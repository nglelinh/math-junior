---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/228 – Bài T10/228 và L1/228 – L2/228)"
slug: "03-giai-bai-ky-truoc-228"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 232
month: "10"
year: 1996
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/232/03-giai-bai-ky-truoc-228/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 232">
</figure>

## Bài T1/228

*Tìm $m, n \in \mathbb{N}$ để $A = 3^{3m^2 + 6n - 61} + 4$ là số nguyên tố.*

**Lời giải** *(Dựa trên bài giải của bạn Đỗ Mai Linh, 8 Từ Liêm, Hà Nội).*

Vì $A \in \mathbb{N}^*$ nên $3m^2 + 6n - 61 \ge 0$.

$3m^2 + 6n - 61$ chia $3$ dư $2$. Vậy $3m^2 + 6n - 61 = 3k + 2$ ($k \in \mathbb{N}$).

Từ đó $A = 3^{3k + 2} + 4 = 27^k \cdot 9 + 4$.

Vì $27 \equiv 1 \pmod{13} \implies 27^k \cdot 9 \equiv 9 \pmod{13} \implies A \mathrel{\vdots} 13$.

Vì $A$ nguyên tố suy ra $A = 13 \iff 3^{3k + 2} = 9 \iff 3m^2 + 6n - 61 = 2 \iff 3m^2 + 6n = 63 \iff m^2 + 2n = 21 \implies m^2 < 21$ và $m$ lẻ $\implies m^2 = 1$ hoặc $9$.

- Nếu $m^2 = 1 \implies m = 1 \implies n = 10$.
- Nếu $m^2 = 9 \implies m = 3 \implies n = 6$.

*Nhận xét:* Tất cả các bạn gửi lời giải đều giải đúng (tiêu biểu: Trần Vĩnh Hưng, Nguyễn Xuân Nguyên — Hà Nội; Đặng Duy Diễn Hải — Hà Tĩnh; Mai Hậu Giang — Quảng Ngãi; Nguyễn Chu Chính — Nghệ An; Đặng Ngọc Tuấn — Thái Bình; Tống Thành Vũ — Thanh Hóa; Lê Chí Thành — Hải Phòng; Nguyễn Văn Khiêm — TP HCM; ...). — **Đặng Hùng Thắng**

---

## Bài T2/228

*Tìm nghiệm dương của hệ phương trình:*
$$\begin{cases}
x_1 + x_2 = x_3^{1996} \\
x_2 + x_3 = x_4^{1996} \\
\dots\dots\dots\dots\dots \\
x_{1995} + x_{1996} = x_1^{1996} \\
x_{1996} + x_1 = x_2^{1996}.
\end{cases}$$

**Lời giải** *(của Nguyễn Nhật Anh, 8T, Chuyên Nguyễn Nghiêm, Đức Phổ, Quảng Ngãi).*

Gọi $X$ là giá trị lớn nhất của các nghiệm $x_i$ ($i = 1, \dots, 1996$) và $Y$ là giá trị bé nhất của chúng. Thế thì từ phương trình đầu ta có:
$$2X \ge x_1 + x_2 = x_3^{1996}.$$

Từ đó, đối với các phương trình của hệ ta có $2X \ge x_k^{1996}$ với mọi $k = 1, 2, \dots, 1996$. Hay là ta có $2X \ge X^{1996}$. Suy ra:
$$2 \ge X^{1995} \quad (\text{vì } X > 0). \tag{1}$$

Lập luận một cách tương tự ta cũng đi đến:
$$2 \le Y^{1995}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $X^{1995} = Y^{1995} = 2$. Nghĩa là ta có:
$$x_1 = x_2 = \dots = x_{1996} = \sqrt[1995]{2}.$$

Bài này cũng có thể tổng quát hóa bằng cách thay $1996$ bởi số $n$ nguyên dương.

*Nhận xét:* Nhiều bạn gửi lời giải tốt (Hoàng Tùng — Hà Bắc; Phạm Tuấn Anh — Hà Nội; Hồng Phương Đông — Thanh Hóa; Nguyễn Bằng — Nghệ An; Dương Chí Vinh — Hà Tĩnh; Đinh Thái Minh Tâm — Khánh Hòa; Phạm Ngọc Huy — Đồng Nai; Nguyễn Chí Thành — Vĩnh Long; ...). — **Tố Nguyên**

---

## Bài T3/228

*Tìm các nghiệm nguyên $(x; n)$ của phương trình:*
$$x + \sqrt{x + \frac{1}{2} + x + \frac{1}{4}} = n.$$

**Lời giải.** Đặt $y = x + \dfrac{1}{4} \ge 0$ (và viết $x + \dfrac{1}{2} + x + \dfrac{1}{4}$ dưới dạng $x + \dfrac{1}{4} + \sqrt{\dots}$ — ở đây $y = \sqrt{x + \frac{1}{4}} \ge 0$, tức $y^2 = x + \dfrac{1}{4}$ hay $x = y^2 - \dfrac{1}{4}$). Phương trình đã cho trở thành:
$$n = y^2 - \frac{1}{4} + \sqrt{y^2 + y + \frac{1}{4}} = y^2 - \frac{1}{4} + \sqrt{\left(y + \frac{1}{2}\right)^2} = y^2 + y + \frac{1}{4} = \left(y + \frac{1}{2}\right)^2.$$

Từ đó ta có $n \ge \dfrac{1}{4}$ (vì $y \ge 0$). Với $n \ge \dfrac{1}{4}$ thì ta có:
$$y = \sqrt{n} - \frac{1}{2} \quad \text{hay} \quad \sqrt{x + \frac{1}{4}} = \sqrt{n} - \frac{1}{2},$$
suy ra:
$$x = n + \frac{1}{4} - \sqrt{n} - \frac{1}{4} = n - \sqrt{n}.$$

Để $x$ nguyên với giá trị nguyên của $n$ thì $n$ phải là số chính phương, nghĩa là $n = t^2$ với $t \in \mathbb{Z}$. Hơn nữa $t \ne 0$ (vì $n \ne 0$ do $n \ge 0{,}25$). Vậy nghiệm nguyên của phương trình đó là:
$$x = t^2 - t; \qquad n = t^2 \quad (\text{với } t \in \mathbb{Z},\; t \ne 0).$$

*Nhận xét:* Các bạn Nguyễn Thanh Tuấn (Hòa Bình), Nguyễn Thế Vinh (Hà Tây), Nguyễn Đức Minh (Vĩnh Phú), Trần Tuấn Anh (Khánh Hòa), Lâm Thành Đạt (Minh Hải), Hoàng Thanh Lâm (An Giang), Võ Quang Mẫn (Bình Định), Lê Phương Thảo (Hải Phòng), Lê Hồng Linh (Ninh Bình), Nguyễn Văn Khiêm (TP HCM) có lời giải tốt. — **Đặng Viễn**

---

## Bài T4/228

*Cho tam giác $ABC$ ($AB < AC$) và các tam giác cân $BAD$, $CAE$ ($BA = BD$, $CA = CE$) sao cho $D$ nằm khác phía với $C$ đối với $AB$, $E$ nằm khác phía với $B$ đối với $AC$ và $\widehat{ABD} = \widehat{ACE}$. Gọi $M$ là trung điểm của $BC$. Hãy so sánh $MD$ với $ME$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-05-t4-228.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/228">
  <figcaption>Minh họa lời giải Bài T4/228</figcaption>
</figure>

**Lời giải tóm tắt.** Gọi $F$ là điểm đối xứng của $A$ qua $M$. Suy ra $ABFC$ là hình bình hành.

Từ đó suy ra $\triangle DBF = \triangle FCE$ (c.g.c) $\implies FD = FE$.

Mặt khác, do $\triangle ABD \sim \triangle ACE$ mà $AB < AC$ nên $AD < AE$. Xét hai tam giác $ADF$ và $AEF$ có $DF = EF$, $AF$ chung và $AD < AE$ nên $\widehat{AFD} < \widehat{AFE}$.

Xét hai tam giác $MDF$ và $MEF$ có $DF = EF$, $MF$ chung và $\widehat{AFM} < \widehat{EFM}$ (tức $\widehat{DFM} < \widehat{EFM}$), suy ra $MD < ME$.

*Nhận xét:*
1. Rất nhiều bạn trên cả nước gửi lời giải tốt (Hà Bắc, Bắc Thái, Vĩnh Phú, Hải Phòng, Hải Hưng, Hà Nội, Hà Tây, Thái Bình, Nam Hà, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Ngãi, Bình Định, Lâm Đồng, Khánh Hòa, Vĩnh Long).
2. Một bạn ở trường Lê Quý Đôn, Tuyên Quang đã sai khi cho rằng từ $DB < EC$, $DM < DB + BM$, $ME < EC + MC$, $BM = MC$ suy ra $DM < ME$. — **Vũ Kim Thủy**

---

## Bài T5/228

*Trên mặt phẳng cho tam giác $ABC$ có $AB = 3$, $AC = 4$, $\widehat{BAC} = 150^\circ$. Trên đường trung trực của đoạn $BC$, ta lấy điểm $D$ ở cùng phía với $A$ đối với $BC$, sao cho $AD = 5$. Hãy tính các góc của tam giác $DBC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-06-t5-228.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/228">
  <figcaption>Minh họa lời giải Bài T5/228</figcaption>
</figure>

**Lời giải.** Gọi $M$ là trung điểm của $BC$. Kẻ tia $AE$ nằm giữa hai tia $AB, AC$ sao cho $\widehat{BAE} = 90^\circ$ và $AE = 4$. Suy ra $\widehat{EAC} = 150^\circ - 90^\circ = 60^\circ$, và $\triangle AEC$ đều, do đó $CA = CE$ $(1)$.

Trên nửa mặt phẳng bờ $BC$ có chứa điểm $A$, lấy điểm $D'$ sao cho tam giác $D'BC$ đều, ta có $D'$ nằm trên tia $MD$ $(*)$ và $CD' = CB$, $\widehat{D'CA} = 60^\circ - \widehat{ACB} = \widehat{BCE}$ $(2)$.

Kết hợp $(2)$ với $(1)$, ta có $\triangle D'CA = \triangle BCE$, do đó:
$$AD' = BE = \sqrt{BA^2 + EA^2} = \sqrt{3^2 + 4^2} = 5. \tag{**}$$

Kết hợp $(**)$ với $(*)$, ta có $D'$ trùng với $D$, hay cả ba góc cần tìm cùng bằng $60^\circ$.

*Nhận xét:* Có $64$ bài giải, tất cả đều giải đúng. Một số bạn giải bằng phép quay một cách chính xác (tiêu biểu: Nguyễn Bích Khiêm — Vĩnh Long; Trần Tuấn Anh — Khánh Hòa; Hoàng Thanh Lâm — An Giang; Lê Hồng Linh — Ninh Bình; Võ Thanh Việt — Quy Nhơn; Lương Việt Tường — Hải Phòng; Lê Trung Kiên — Thừa Thiên – Huế; Bùi Mạnh Hùng — Hà Nội; Nguyễn Ngọc Hòa — Bến Tre; ...). — **Đặng Viễn**

---

## Bài T6/228

*Cho $p$ là số nguyên tố. Chứng minh rằng với mọi số $m$ nguyên không âm bất kì, tồn tại một đa thức $Q$ có hệ số nguyên sao cho $p^m$ là ước chung lớn nhất của tất cả các số $a_n = (p + 1)^n + Q(n)$ ($n = 1, 2, 3, \dots$).*

**Lời giải.** Trước hết ta chứng minh bổ đề sau:

*Bổ đề:* Với mọi $k \in \mathbb{N}$, $k < m$, tồn tại $b_k \in \mathbb{Z}$ sao cho $b_k p^m + p^k \mathrel{\vdots} k!$.

*Chứng minh bổ đề:* Giả sử $k! = p^{\alpha_k} M_k$ với $(M_k, p) = 1$. Xét các số $\{e p^{m - k}\}$ ($e = 0, 1, \dots, M_k - 1$). Dễ thấy chúng lập thành một hệ thặng dư đầy đủ $\pmod{M_k}$. Thành thử tồn tại $b_k \in \mathbb{Z}$ sao cho $b_k p^{m - k} \equiv -1 \pmod{M_k}$, tức là $b_k p^{m - k} + 1 \mathrel{\vdots} M_k \implies b_k p^m + p^k \mathrel{\vdots} p^k \cdot M_k$.

Mặt khác:
$$\alpha_k = \sum_{i = 1}^{\infty} \left[\frac{k}{p^i}\right] < \sum_{i = 1}^{\infty} \frac{k}{p^i} = \frac{k}{p - 1} \le k.$$

Vậy $b_k p^m + p^k \mathrel{\vdots} p^{\alpha_k} M_k = k!$. Bổ đề được chứng minh.

Kí hiệu $f_i(x) = \dfrac{x(x - 1)\cdots(x - i + 1)}{i!}$. Ta có:
$$f_i(n) = \begin{cases} C_n^i & \text{nếu } n \ge i \\ 0 & \text{nếu } n < i. \end{cases}$$

Đặt:
$$R(x) = -\sum_{i = 0}^{m - 1} f_i(x)(b_i p^m + p^i).$$

Theo bổ đề trên $R(x)$ là đa thức có hệ số nguyên. Ta có:
$$\begin{aligned}
u_n &= (p + 1)^n + R(n) = \sum_{i = 0}^{n} C_n^i p^i - \sum_{i = 0}^{m - 1} f_i(n) p^i - p^m \sum_{i = 0}^{m - 1} f_i(n) b_i \\
&\equiv \sum_{i = 0}^{\infty} f_i(n) p^i - \sum_{i = 0}^{m - 1} f_i(n) p^i \pmod{p^m} \\
&\equiv \sum_{i = m}^{\infty} f_i(n) p^i \equiv 0 \pmod{p^m} \quad \forall n.
\end{aligned}$$

Đặc biệt $u_1 = (p + 1) + R(1) = e p^m$.

Ta chứng minh đa thức $Q(x) = R(x) + p^m(1 - e)$ là đa thức cần tìm. Quả vậy:
$$a_n = (p + 1)^n + Q(n) = u_n + p^m(1 - e) \mathrel{\vdots} p^m \quad \forall n,$$
mà:
$$a_1 = (p + 1) + Q(1) = (p + 1) + R(1) + p^m(1 - e) = e p^m + p^m(1 - e) = p^m.$$

Do đó $p^m$ là ƯCLN của $a_1, a_2, \dots$.

*Nhận xét:* Đây là một bài toán khó. Chỉ có rất ít bài giải gửi đến. Hai bạn Phạm Anh Huy (11 Lê Quý Đôn, Quảng Nam – Đà Nẵng) và Nguyễn Sỹ Phong (11 CT ĐHSP Hà Nội) có lời giải tương đối tốt. Các lời giải khác hoặc sai, hoặc chỉ mới có ý đúng. — **Đặng Hùng Thắng**

---

## Bài T7/228

*Giải phương trình:*
$$729x^4 + 8\sqrt{1 - x^2} = 36. \tag{1}$$

**Lời giải** *(của đa số các bạn).*

Điều kiện có nghĩa: $-1 \le x \le 1$.

Đặt $\sqrt{1 - x^2} = y$ ($0 \le y \le 1$) và viết $(1)$ dưới dạng:
$$729(1 - y^2)^2 + 8y = 36$$
$$\iff \left[27^2(1 - y^2)^2 - 36(1 - y^2) + \frac{4}{9}\right] - \left[36y^2 - 8y + \frac{4}{9}\right] = 0$$
$$\iff \left[27(1 - y^2) - \frac{2}{3}\right]^2 - \left(6y - \frac{2}{3}\right)^2 = 0$$
$$\iff \big[27(1 - y^2) - 6y\big]\left[27(1 - y^2) + 6y - \frac{4}{3}\right] = 0.$$

Giải:

i) $27(1 - y^2) - 6y = 0 \iff \begin{cases} y_1 = \dfrac{1}{9}(-1 - \sqrt{82}) < 0 \text{ (loại)} \\[6pt] y_2 = \dfrac{1}{9}(-1 + \sqrt{82}) \text{ (thỏa mãn).} \end{cases}$

Vậy $\sqrt{1 - x^2} = \dfrac{1}{9}(-1 + \sqrt{82}) \iff x = \pm\dfrac{1}{9}\sqrt{-2 + 2\sqrt{82}}$.

ii) $27(1 - y^2) + 6y - \dfrac{4}{3} = 0 \iff \begin{cases} y_3 = \dfrac{1}{9}(1 - \sqrt{78}) < 0 \text{ (loại)} \\[6pt] y_4 = \dfrac{1}{9}(1 + \sqrt{78}) > 1 \text{ (loại).} \end{cases}$

**Kết luận:** Phương trình có nghiệm $x = \pm\dfrac{1}{9}\sqrt{-2 + 2\sqrt{82}}$.

*Nhận xét:* Có rất nhiều bạn ở bậc phổ thông cơ sở cũng tham gia giải và giải đúng bài này. Đại đa số giải theo phương pháp trên; một số bạn chuyển về hệ đại số hai ẩn nhưng dài dòng hơn đôi chút. — **Nguyễn Văn Mậu**

---

## Bài T8/228

*Giả sử $S_n = \displaystyle\sum_{k = 0}^{n} \binom{3n}{3k}$, trong đó $\dbinom{m}{s} = \dfrac{m(m - 1)\cdots(m - s + 1)}{1 \cdot 2 \cdots s}$. Tìm $\displaystyle\lim_{n \to +\infty} \sqrt[3n]{S_n}$.*

**Lời giải** *(của Phạm Minh Hoàng, $12\text{A}_1$, PTTH Kim Liên – Hà Nội).*

Ta có:
$$\begin{aligned}
\binom{3n}{3k} &= \binom{3n - 1}{3k} + \binom{3n - 1}{3k - 1} \\
&= \binom{3n - 2}{3k} + \binom{3n - 2}{3k - 1} + \binom{3n - 2}{3k - 1} + \binom{3n - 2}{3k - 2} \\
&> \binom{3n - 2}{3k} + \binom{3n - 2}{3k - 1} + \binom{3n - 2}{3k - 2}.
\end{aligned}$$

Suy ra:
$$S_n > \sum_{k = 0}^{n} \left[\binom{3n - 2}{3k} + \binom{3n - 2}{3k - 1} + \binom{3n - 2}{3k - 2}\right] = 2^{3n - 2}. \tag{1}$$

Mặt khác, lại có:
$$S_n < \sum_{k = 0}^{3n} \binom{3n}{k} = 2^{3n}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:
$$\sqrt[3n]{2^{3n - 2}} < \sqrt[3n]{S_n} < 2. \tag{3}$$

Mà $\displaystyle\lim_{n \to +\infty} \sqrt[3n]{2^{3n - 2}} = \lim_{n \to +\infty} 2^{1 - \frac{2}{3n}} = 2$, nên từ $(3)$ ta được:
$$\lim_{n \to +\infty} \sqrt[3n]{S_n} = 2.$$

*Nhận xét:*
1. Ngoài bạn Phạm Minh Hoàng, các bạn Vũ Duy Tuấn (Hà Bắc), Đặng Đức Hạnh (Nghệ An), Trương Vĩnh Lân, Trần Hữu Lực (Quảng Bình) và Nguyễn Tiến Dũng (Quảng Nam – Đà Nẵng) có lời giải tương đối tốt.
2. Xuất phát từ ý tưởng và phương pháp trên, bạn Phạm Minh Hoàng đã đề xuất và giải quyết tốt **Bài toán khái quát** sau: *Cho số nguyên dương $a$ và số thực $b \ne 0$. Với mỗi $n \in \mathbb{N}$ đặt $S_n = \displaystyle\sum_{k = 0}^{n} C_{an}^{ak}$. Hãy tìm $\displaystyle\lim_{n \to +\infty} (S_n)^{\frac{1}{bn}}$.* — **Nguyễn Khắc Minh**

---

## Bài T9/228

*Chứng tỏ rằng với $n$ vectơ đơn vị của mặt phẳng có thể chọn ra được các chỉ số $i_1, i_2, \dots, i_k$ sao cho:*
$$\left|\overrightarrow{a_{i_1}} + \overrightarrow{a_{i_2}} + \dots + \overrightarrow{a_{i_k}}\right| \ge \frac{n}{4\sqrt{2}}.$$

**Lời giải.** *(Tòa soạn ghi nhận lỗi in ấn ở vế phải đề bài kì trước; vế phải đúng là $\dfrac{n}{4\sqrt{2}}$.)*

Hai trục tọa độ của hệ tọa độ $Oxy$ chia mặt phẳng ra làm $4$ góc phần tư và bộ $n$ vectơ có thể sắp đặt sao cho chung điểm gốc $O$, còn các vectơ này nằm trong từng góc phần tư (có thể kể cả biên). Ta tính tổng độ dài của các vectơ ấy. Kí hiệu lại, nếu cần, ta có thể giả thiết trong góc phần tư thứ nhất có chứa $k$ vectơ đầu $\overrightarrow{a_1}, \overrightarrow{a_2}, \dots, \overrightarrow{a_k}$ với tổng độ dài của chúng không nhỏ hơn các tổng độ dài của các vectơ ở từng góc phần tư khác. Vậy:
$$k = |\overrightarrow{a_1}| + |\overrightarrow{a_2}| + \dots + |\overrightarrow{a_k}| \ge \frac{n}{4}.$$

Xét đường phân giác thứ nhất $l$ có phương trình $y = x$, và kí hiệu $b_i, \varphi_i$ lần lượt là độ dài hình chiếu của $\overrightarrow{a_i}$ trên $l$ và góc giữa $\overrightarrow{a_i}$ và $l$; thế thì $b_i = |\overrightarrow{a_i}|\cos\varphi_i$. Vì $0^\circ \le \varphi_i \le 45^\circ$ nên $\cos\varphi_i \ge \dfrac{1}{\sqrt{2}}$. Do đó:
$$k = |\overrightarrow{a_1}| + \dots + |\overrightarrow{a_k}| = \frac{b_1}{\cos\varphi_1} + \dots + \frac{b_k}{\cos\varphi_k} \le \sqrt{2}(b_1 + b_2 + \dots + b_k) = \sqrt{2}\, h_c/l\left(\overrightarrow{a_1} + \dots + \overrightarrow{a_k}\right)$$
(trong đó $h_c/l(\vec{a})$ là kí hiệu độ dài hình chiếu của $\vec{a}$ trên $l$).

Do đó:
$$k \le \sqrt{2}\, h_c/l\left(\overrightarrow{a_1} + \dots + \overrightarrow{a_k}\right) \le \sqrt{2}\left|\overrightarrow{a_1} + \overrightarrow{a_2} + \dots + \overrightarrow{a_k}\right|.$$

Từ đó suy ra:
$$\left|\overrightarrow{a_1} + \overrightarrow{a_2} + \dots + \overrightarrow{a_k}\right| \ge \frac{k}{\sqrt{2}} \ge \frac{n}{4\sqrt{2}}.$$

*Nhận xét:* Các bạn Lê Văn An (12T Phan Bội Châu, Nghệ An) và Trương Vĩnh Lân (10T Đào Duy Từ, Quảng Bình) có lời giải tốt. — **Nguyễn Đăng Phát**

---

## Bài T10/228

*Hình chóp $SABC$ có tổng các mặt (góc ở đỉnh) của tam diện đỉnh $S$ bằng $180^\circ$ và các cạnh bên $SA = SB = SC = 1$. Chứng minh rằng diện tích toàn phần của chóp này không lớn hơn $\sqrt{3}$.*

**Lời giải 1.** Kí hiệu độ lớn các mặt của góc tam diện đỉnh $S$ là $\widehat{BSC} = \alpha$, $\widehat{CSA} = \beta$, $\widehat{ASB} = \gamma$. Vì $\alpha + \beta + \gamma = 180^\circ$ nên có thể xem $\alpha, \beta, \gamma$ là ba góc của một tam giác nào đó.

Tổng diện tích ba mặt bên của hình chóp bằng:
$$\frac{1}{2}(\sin\alpha + \sin\beta + \sin\gamma) \le \frac{1}{2} \cdot \frac{3\sqrt{3}}{2} = \frac{3\sqrt{3}}{4}.$$

Đặt $BC = a$, $CA = b$, $AB = c$, $a + b + c = 2p$; sử dụng định lí hàm số cosin, ta tính được:
$$a = 2\sin\frac{\alpha}{2}, \qquad b = 2\sin\frac{\beta}{2}, \qquad c = 2\sin\frac{\gamma}{2}.$$

Ta tính được diện tích đáy $ABC$ của chóp theo công thức Hêrông:
$$S = S_{\triangle ABC} = \sqrt{p(p - a)(p - b)(p - c)} \le \sqrt{p\left[\frac{(p - a) + (p - b) + (p - c)}{3}\right]^3} = \sqrt{\frac{p^4}{27}},$$
hay là:
$$S \le \frac{p^2}{3\sqrt{3}} = \frac{\left(\sin\dfrac{\alpha}{2} + \sin\dfrac{\beta}{2} + \sin\dfrac{\gamma}{2}\right)^2}{3\sqrt{3}} \le \frac{9}{4 \times 3\sqrt{3}} = \frac{\sqrt{3}}{4}.$$

Từ đó suy ra diện tích toàn phần của chóp:
$$S_{tp} \le \frac{3\sqrt{3}}{4} + \frac{\sqrt{3}}{4} = \sqrt{3}.$$

Dấu đẳng thức đạt được khi và chỉ khi $\alpha = \beta = \gamma = 60^\circ$, tức là khi chóp $SABC$ là một tứ diện đều.

**Lời giải 2** *(của Đặng Đức Hạnh, 10T, Phan Bội Châu, Nghệ An và Triệu Văn Sơn, 12F, Hùng Vương, Việt Trì, Vĩnh Phú).*

Sử dụng bất đẳng thức quen thuộc $a^2 + b^2 + c^2 \ge 4S\sqrt{3}$, trong đó $S$ là diện tích của một tam giác có độ dài ba cạnh là $a, b, c$, ta được bất đẳng thức sau đây:
$$4S_{tp}\sqrt{3} \le 2(SA^2 + SB^2 + SC^2 + BC^2 + CA^2 + AB^2), \tag{1}$$
trong đó $S_{tp}$ là diện tích toàn phần của hình chóp $SABC$.

Lại có:
$$BC^2 = 2 - 2\cos\alpha, \qquad CA^2 = 2 - 2\cos\beta, \qquad AB^2 = 2 - 2\cos\gamma; \tag{2}$$
và:
$$\cos\alpha + \cos\beta + \cos\gamma \le \frac{3}{2} \tag{3}$$
(chính xác hơn trong lời giải 2, bất đẳng thức $(3)$ dùng dấu ngược lại không đúng nếu viết $\ge$; thực chất vì $\alpha + \beta + \gamma = 180^\circ$, ta cần $\cos\alpha + \cos\beta + \cos\gamma \le \frac{3}{2}$ và ở đây $2\sqrt{3}S_{tp} \le 9 - 2(\cos\alpha + \cos\beta + \cos\gamma)$ sẽ đòi hỏi $\cos\alpha + \cos\beta + \cos\gamma \ge \frac{3}{2}$ — trong bài báo gốc tác giả ghi nhầm chiều của $(3)$! Bản gốc viết: "$\cos\alpha + \cos\beta + \cos\gamma \ge \frac{3}{2}$, suy ra $2\sqrt{3}S_{tp} \le 9 - 2(\cos\alpha + \cos\beta + \cos\gamma) \le 6 \Rightarrow S_{tp} \le \sqrt{3}$".)

Dấu đẳng thức xảy ra khi và chỉ khi chóp $SABC$ là tứ diện đều.

*Nhận xét:*
1. Nhiều bạn trên cả nước có lời giải tốt (Đào Ngọc Luân, Phạm Minh Hoàng — Hà Nội; Nguyễn Minh Phương — Vĩnh Phú; Vũ Duy Tuấn — Hà Bắc; Nguyễn Anh Hoa — Nam Hà; Đinh Trung Hoàng — Thừa Thiên – Huế; Lê Chí Nguyên — Minh Hải; ...).
2. Đặc biệt, bạn **Bùi Mạnh Hùng** (lớp 9H, PTCS Trưng Vương, Hà Nội) đã đề xuất và giải đúng bài toán tổng quát hơn sau đây: *Hình chóp $SABC$ có tổng các mặt (góc ở đỉnh) của tam diện đỉnh $S$ bằng $n^\circ$ và các cạnh bên bằng nhau và bằng $a$. Chứng minh rằng:*
$$S_{tp} \le a^2\left(\frac{3}{2}\sin\frac{n}{3} + \sqrt{3}\sin^2\frac{n}{6}\right).$$ — **Nguyễn Đăng Phát**

---

## Bài L1/228

*Thước gỗ $AB$, đầu $A$ được xuyên qua một trục quay, trục này ở phía trên mặt nước. Thả thước xuống nước, khi thước đứng yên thì phần thước ngập trong nước là $CB = \dfrac{3}{5}AB$. Tìm lực đẩy Ácsimét tác dụng vào thước. Tìm lực ép của thước lên trục quay. Trọng lượng thước là $P$. Ma sát ở trục quay được bỏ qua.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-07-l1-228.svg' | relative_url }}" alt="Hình vẽ phân tích lực Bài L1/228">
  <figcaption>Phân tích lực tác dụng lên thước gỗ AB</figcaption>
</figure>

**Hướng dẫn giải.** Gọi chiều dài thước là $AB = l = 5a$. Điều kiện cân bằng của thước:
$$\overrightarrow{F'} + \overrightarrow{F_A} + \overrightarrow{P} = \overrightarrow{0} \quad \text{và} \quad F' \cdot l' = F_A \cdot l_A$$
(với $F' = F$ là độ lớn lực ép của thước lên trục). Suy ra $F' + F_A = P$ và (lấy mômen đối với trọng tâm $G$, khoảng cách từ $A$ đến $G$ là $2{,}5a$ và từ điểm đặt lực đẩy Ácsimét đến $G$ là $a$):
$$F' \cdot 2{,}5a\cos\alpha = F_A \cdot a\cos\alpha.$$

Rút ra:
$$F_A = \frac{5}{7}P; \qquad F = F' = \frac{2}{7}P.$$

*Nhận xét:* Các em có lời giải tốt: Lê Thanh Hải (Nam Hà), Trần Đức Minh (Lâm Đồng), Nguyễn Đức Minh Hoàng (Huế), Đàm Hữu Thu (Phú Yên), Nguyễn Cảnh Linh (Nghệ An), Nguyễn Văn Linh (Bình Định), Hoàng Kì Sơn (Nansi – Amsterdam), Lưu Hoàng Minh (Quảng Bình), Nguyễn Thịnh Vượng (Nam Hà). — **Mai Anh**

---

## Bài L2/228

*Cho mạch điện như hình vẽ. $R_2 = R_1$; $R_3 = 3R_1$. $U$ không đổi. Bỏ qua giá trị điện trở của dây nối, khóa $K$ và ampe kế. Khi $K$ mở, đèn $Đ$ đạt công suất tiêu thụ cực đại, $(A)$ chỉ $1\,\text{A}$.*

*1) Xác định số chỉ $(A)$ khi $K$ đóng.*  
*2) Với $U = 150\,\text{V}$, hãy xác định $P_Đ$, $U_Đ$ lúc $K$ mở và lúc $K$ đóng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-08-l2-228.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/228">
  <figcaption>Sơ đồ mạch điện Bài L2/228</figcaption>
</figure>

**Hướng dẫn giải.**

1) Khi $K$ mở, mạch điện mắc theo sơ đồ $\big[(R_1 + R_3) \parallel R_Đ\big] \text{ nt } R_2$ và $(A)$ chỉ dòng mạch chính $I_c$:
$$I_c = \frac{U}{R_{tm}} = \frac{U(4R_1 + R_Đ)}{4R_1^2 + 5R_1 R_Đ} \implies I_Đ = I_c \cdot \frac{R_{13Đ}}{R_Đ} = \frac{4U}{4R_1 + 5R_Đ}$$
$$\implies P_Đ = I_Đ^2 R_Đ = \frac{16U^2 R_Đ}{(4R_1 + 5R_Đ)^2}.$$

$P_Đ$ đạt cực đại khi $R_Đ = \dfrac{4}{5}R_1$ $(1)$, suy ra:
$$I_c = \frac{3U}{5R_1} = 1\,\text{A} \quad (\text{theo đề bài}) \implies \frac{U}{R_1} = \frac{5}{3}. \tag{2}$$

Khi $K$ đóng, mạch điện có sơ đồ $\big[(R_2 \parallel R_3) \text{ nt } R_Đ\big] \parallel R_1$, $(A)$ chỉ dòng qua $R_2$ là $I_2$:
$$I_Đ = \frac{U}{R_{23Đ}} = \frac{20U}{31R_1} = \frac{100}{93}\,\text{A} \implies I_2 = I_Đ \cdot \frac{R_{23}}{R_2} = \frac{25}{31}\,\text{A} \quad (\text{số chỉ } (A)).$$

2) Với $U = 150\,\text{V} \implies R_1 = 90\,\Omega$, $R_Đ = 72\,\Omega$.

- Khi $K$ mở: $P_Đ = 50\,\text{W}$, $U_Đ = 60\,\text{V}$.
- Khi $K$ đóng: $P_Đ = 84\,\text{W}$, $U_Đ = 77{,}8\,\text{V}$.

*Nhận xét:* Các em có lời giải tốt: Nguyễn Đức Hải (11 Lí, PTTH Lê Hồng Phong, Nam Định, Nam Hà); Trần Đức Minh (12L, PTTH Thăng Long, Đà Lạt, Lâm Đồng). — **Mai Anh**
