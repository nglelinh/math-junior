---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10, THPT chuyên KHTN, ĐHQG Hà Nội, năm học 2020–2021"
slug: "02-huong-dan-giai-de-thi-vao-10-chuyen-khtn-dhqg-ha-noi"
section: "Đề thi & Lời giải"
author: "Nguyễn Vũ Lương – Phạm Văn Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội) giới thiệu"
issue: 519
month: 9
year: 2020
magazine_pages: "11–14, 15"
pages: "11–14, 15"
lang: vi
permalink: /thtt/519/02-huong-dan-giai-de-thi-vao-10-chuyen-khtn-dhqg-ha-noi/
---

## Vòng 1

### Câu I

**1)** Phương trình thứ hai của hệ tương đương với:
$$9x^3 = xy^2 + 10(x - y)(x^2 + xy + y^2) \iff 9x^3 = xy^2 + 10(x^3 - y^3) \iff x^3 + xy^2 - 10y^3 = 0 \quad (*).$$
- Nếu $y = 0$, hệ trở thành $\begin{cases} x^2 = 7 \\ 9x^3 = 70x \end{cases}$, vô nghiệm.
- Với $y \neq 0$, chia hai vế $(*)$ cho $y^3$ và đặt $t = \dfrac{x}{y}$:
$$t^3 + t - 10 = 0 \iff (t - 2)(t^2 + 2t + 5) = 0 \iff t = 2 \iff x = 2y.$$
Thay vào phương trình thứ nhất ta được $\begin{cases} x = 2y \\ 7y^2 = 7 \end{cases}$.

**Đáp số:** $(x, y) \in \{(2, 1),\; (-2, -1)\}$.

**2)** Điều kiện xác định: $\begin{cases} 5 - x \ge 0 \\ 2x - 1 \ge 0 \end{cases} \iff \dfrac{1}{2} \le x \le 5$.
Đặt $u = \sqrt{5 - x}$ và $v = \sqrt{2x - 1}$ ($u, v \ge 0$). Ta có hệ:
$$\begin{cases} 2u^2 + v^2 = 9 \\ 11u + 8v = 24 + 3uv \end{cases} \iff \begin{cases} 2u^2 + v^2 = 9 \\ 11u + 8v = 15 + 2u^2 + v^2 + 3uv \end{cases}$$
$$\iff \begin{cases} 2u^2 + v^2 = 9 \\ 3(2u + v) + 5(u + v) = 15 + (2u + v)(u + v) \end{cases} \iff \begin{cases} 2u^2 + v^2 = 9 \\ (2u + v - 5)(u + v - 3) = 0. \end{cases}$$

- Trường hợp $\begin{cases} 2u + v = 5 \\ 2u^2 + v^2 = 9 \end{cases} \iff \begin{cases} v = 5 - 2u \\ 3u^2 - 10u + 8 = 0 \end{cases} \iff (u, v) = (2, 1)$ hoặc $(u, v) = \left(\dfrac{4}{3}, \dfrac{7}{3}\right)$.
  Suy ra $x = 1$ hoặc $x = \dfrac{29}{9}$ (đều thỏa mãn ĐK).
- Trường hợp $\begin{cases} u + v = 3 \\ 2u^2 + v^2 = 9 \end{cases} \iff \begin{cases} v = 3 - u \\ u^2 - 2u = 0 \end{cases} \iff (u, v) = (2, 1)$ hoặc $(u, v) = (0, 3)$.
  Suy ra $x = 1$ hoặc $x = 5$ (đều thỏa mãn ĐK).

Vậy phương trình có ba nghiệm: $x = 1,\; x = 5,\; x = \dfrac{29}{9}$.

### Câu II

**1)** Biến đổi phương trình:
$$x^2y^2 - 16xy + 99 = 9x^2 + 36y^2 + 13x + 26y$$
$$\iff x^2y^2 + 20xy + 100 = 9x^2 + 36xy + 36y^2 + 13(x + 2y) + 1$$
$$\iff (xy + 10)^2 = 9(x + 2y)^2 + 13(x + 2y) + 1.$$
Đặt $m = x + 2y$ ($m \in \mathbb{N}^*$), suy ra $9m^2 + 13m + 1$ là số chính phương. Do:
$$(3m + 1)^2 = 9m^2 + 6m + 1 < 9m^2 + 13m + 1 < 9m^2 + 18m + 9 = (3m + 3)^2,$$
ta buộc phải có $9m^2 + 13m + 1 = (3m + 2)^2 \iff m = 3$.
Từ đó $\begin{cases} x + 2y = 3 \\ (xy + 10)^2 = 11^2 \end{cases} \iff \begin{cases} x + 2y = 3 \\ xy = 1 \end{cases} \iff x = y = 1$.

**Đáp số:** $x = y = 1$.

**2)** Từ giả thiết $(a + b)(2a + 3b) + 10 \ge 4(2a + 3b)$, chia hai vế cho $2(2a + 3b)$ ta được:
$$\frac{a + b}{2} + \frac{5}{2a + 3b} \ge 2.$$
Bất đẳng thức cần chứng minh $3a^2 + 8b^2 + 10ab \le 21$ tương đương với:
$$(a + b)^2 + 5^2 \ge 2^2 + (2a + 3b)^2.$$
Thật vậy, ta viết:
$$(a + b)^2 + 5^2 = 2^2\left(\frac{(a + b)^2}{2^2} + \frac{5^2}{(2a + 3b)^2}\right) + \left((2a + 3b)^2 - 2^2\right)\frac{5^2}{(2a + 3b)^2}$$
$$\ge 2\cdot 2^2\left(\frac{\dfrac{a + b}{2} + \dfrac{5}{2a + 3b}}{2}\right)^2 + \left((2a + 3b)^2 - 2^2\right)\frac{5^2}{(2a + 3b)^2}$$
$$\ge 2\cdot 2^2 + (2a + 3b)^2 - 2^2 = 2^2 + (2a + 3b)^2.$$
(Lưu ý: khi $2a + 3b \ge 5$, phân số $\dfrac{5^2}{(2a+3b)^2} \le 1$, còn tổng quát đánh giá trên cần xét đúng chiều dấu theo hệ số $(2a + 3b)^2 - 2^2$.)

### Câu III

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-02-khtn-v1-hinh.svg' | relative_url }}" alt="Hình vẽ Câu III Vòng 1 THPT chuyên KHTN">
  <figcaption>Hình minh họa Câu III — Vòng 1.</figcaption>
</figure>

**1)** Ta có $\widehat{NBA} = \widehat{DAB} = \widehat{DAC} = \widehat{ACM}$, nên hai cung $AM$ và $AN$ bằng nhau, suy ra $AM = AN$.

**2)** Ta có:
$$\widehat{AFM} = \frac{1}{2}(\operatorname{sđ}\overset{\frown}{AM} + \operatorname{sđ}\overset{\frown}{BN}) = \frac{1}{2}(\operatorname{sđ}\overset{\frown}{AN} + \operatorname{sđ}\overset{\frown}{BN}) = \frac{1}{2}\operatorname{sđ}\overset{\frown}{AB} = \widehat{ACB}.$$
Suy ra tứ giác $BCEF$ nội tiếp.

**3)** Gọi $S = AD \cap PQ$ và $T = AD \cap MN$. Ta có $\widehat{AQP} = \widehat{ANM} = \widehat{ACM} = \widehat{CAD}$ và:
$$\widehat{SAQ} = \widehat{SAB} + \widehat{BAN} = \frac{1}{2}(\operatorname{sđ}\overset{\frown}{AN} + \operatorname{sđ}\overset{\frown}{BN}) = \widehat{ACB}.$$
Do đó $\triangle AQS \sim \triangle CAD$ (g.g) và tương tự $\triangle APS \sim \triangle BAD$ (g.g). Suy ra:
$$\frac{SP}{DA} = \frac{AP}{BA}, \qquad \frac{DA}{SQ} = \frac{AC}{AQ}.$$
Theo câu 1), $AM = AN$ nên $AP = AQ$, suy ra $\dfrac{SP}{SQ} = \dfrac{AC}{AB}$.
Vì $BCEF$ nội tiếp nên $\dfrac{AC}{AB} = \dfrac{AF}{AE}$. Mặt khác theo tính chất phân giác $\dfrac{AF}{AE} = \dfrac{TF}{TE}$, dẫn tới:
$$\frac{SP}{SQ} = \frac{TF}{TE}.$$
Theo định lý Thales đảo (hoặc hệ thức tỉ số trên hai cạnh song song), suy ra $ST, QE, PF$ đồng quy.

### Câu IV

Áp dụng bất đẳng thức Cauchy–Schwarz dạng Engel:
$$M = \frac{a^2(a + bc)^2}{ab(ab + 2c^2)} + \frac{b^2(b + ca)^2}{bc(bc + 2a^2)} + \frac{c^2(c + ab)^2}{ca(ca + 2b^2)}$$
$$\ge \frac{(a^2 + b^2 + c^2 + 3abc)^2}{a^2b^2 + b^2c^2 + c^2a^2 + 2abc(a + b + c)} = \frac{(a^2 + b^2 + c^2 + 3abc)^2}{(ab + bc + ca)^2}. \quad (1)$$
Giả sử $c = \min(a, b, c)$. Vì $\dfrac{a^2 + b^2 + c^2}{ab + bc + ca} \ge 1$, ta có:
$$\frac{a^2 + b^2 + c^2}{ab + bc + ca} \ge \frac{a^2 + b^2 + 2c^2}{ab + bc + ca + c^2} = \frac{a^2 + b^2 + 2c^2}{(c + a)(c + b)}.$$
Do đó:
$$\frac{a^2 + b^2 + c^2}{ab + bc + ca} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge \frac{a^2 + b^2 + 2c^2}{(c + a)(c + b)} + \frac{8abc}{(a + b)(b + c)(c + a)} = P.$$
Chứng minh $P \ge 2$:
$$(a^2 + b^2 + 2c^2)(a + b) + 8abc \ge 2(a + b)(b + c)(c + a)$$
$$\iff (a^2 + b^2 + 2c^2)(a + b) + 8abc \ge 2a^2(b + c) + 2b^2(c + a) + 2c^2(a + b) + 4abc$$
$$\iff a^3 + b^3 + 4abc \ge ab(a + b) + 2c(a^2 + b^2) \iff (a + b)(a - b)^2 \ge 2c(a - b)^2$$
$$\iff (a - b)^2(a + b - 2c) \ge 0 \quad (\text{đúng vì } c \le a, c \le b).$$
Suy ra $\dfrac{a^2 + b^2 + c^2}{ab + bc + ca} + \dfrac{8abc}{(a + b)(b + c)(c + a)} \ge 2$.
Kết hợp với bất đẳng thức quen thuộc $8(a + b + c)(ab + bc + ca) \le 9(a + b)(b + c)(c + a)$ (với $a + b + c = 3$):
$$2 \le \frac{a^2 + b^2 + c^2}{ab + bc + ca} + \frac{8abc}{\frac{8}{9}(a + b + c)(ab + bc + ca)} = \frac{a^2 + b^2 + c^2 + 3abc}{ab + bc + ca}$$
$$\iff 2(ab + bc + ca) \le a^2 + b^2 + c^2 + 3abc. \quad (2)$$
Từ $(1)$ và $(2)$ suy ra $M \ge 4$. Dấu bằng xảy ra khi và chỉ khi $a = b = c = 1$.

---

## Vòng 2

### Câu I

**1)** Từ phương trình thứ nhất của hệ suy ra $x^2 + xy + x + y = 4$. Do đó:
$$y^2 + xy + x + y + 5 = y^2 + xy + x + y + (x^2 + xy + x + y) + 1 = (x + y + 1)^2,$$
và:
$$x^3 + y^3 + 12y + 13 = x^3 + y^3 + 1 + 12(y + 1) = x^3 + y^3 + 1 + 3(x + y)(x + 1)(y + 1) = (x + y + 1)^3.$$
Phương trình thứ hai trở thành $(x + y + 1)^5 = 3^5 \iff x + y + 1 = 3$.
Kết hợp phương trình thứ nhất thu được $\begin{cases} x + y = 2 \\ x + 1 = 2 \end{cases} \iff x = y = 1$.

**Đáp số:** $x = y = 1$.

**2)** Đặt $u = x - 12,\; v = 2x - 12,\; t = 24 - 3x$, ta có $u + v + t = 0$, nên $u^3 + v^3 + t^3 = 3uvt$.
Phân tích:
$$u^7 + v^7 + t^7 = (u^3 + v^3 + t^3)(u^4 + v^4 + t^4) - u^3v^3(u + v) - v^3t^3(v + t) - t^3u^3(t + u)$$
$$= 3uvt(u^4 + v^4 + t^4) - u^3v^3(-t) - v^3t^3(-u) - t^3u^3(-v)$$
$$= uvt\left[3(u^4 + v^4 + t^4) + u^2v^2 + v^2t^2 + t^2u^2\right].$$
Vì $u, v, t$ không đồng thời bằng $0$ nên biểu thức trong ngoặc vuông luôn dương. Do đó:
$$u^7 + v^7 + t^7 = 0 \iff uvt = 0 \iff x \in \{6,\; 8,\; 12\}.$$

### Câu II

**1)** Đặt $A = 4a^2 + 5b,\; B = 4b^2 + 5c,\; C = 4c^2 + 5a$. Không mất tính tổng quát, giả sử $c = \max\{a, b, c\}$.
Khi đó:
$$(2c)^2 < 4c^2 + 5a \le 4c^2 + 5c < (2c + 2)^2 \implies 4c^2 + 5a = (2c + 1)^2 \implies 5a = 4c + 1.$$
Suy ra $A = 4a^2 + 5b$ và $B = 4b^2 + 5\cdot\dfrac{5a - 1}{4}$.

- **Trường hợp 1 ($a \le b$):**
$$(2b)^2 < B \le 4b^2 + 5\cdot\frac{5b - 1}{4} < (2b + 2)^2 \implies B = 4b^2 + 5\cdot\frac{5a - 1}{4} = (2b + 1)^2 \implies 25a = 16b + 9.$$
Thay $b = \dfrac{25a - 9}{16}$ vào $A$:
$$(2a)^2 < A = 4a^2 + 5\cdot\frac{25a - 9}{16} < (2a + 2)^2 \implies A = (2a + 1)^2 \implies a = 1 \implies b = c = 1.$$
- **Trường hợp 2 ($a > b$):**
Tương tự có $(2a)^2 < A = 4a^2 + 5b < 4a^2 + 5a < (2a + 2)^2 \implies A = (2a + 1)^2 \implies 5b = 4a + 1$.
Khi đó:
$$(2b)^2 < B = 4b^2 + \frac{25}{4}\cdot\frac{5b - 1}{4} - \frac{5}{4} < (2b + 2)^2 \implies B = (2b + 1)^2 \implies b = 1 \implies a = c = 1,$$
loại vì $a > b$.

Vậy $a = b = c = 1$.

**2)** Gọi bộ bốn số sau $n$ phép biến đổi là $(a_n, b_n, c_n, d_n)$ với $(a_0, b_0, c_0, d_0) = (a, b, c, d)$, và đặt $A_n = a_n + b_n + c_n + d_n$.
Theo quy tắc biến đổi, $A_n = 2A_{n-1} = \dots = 2^n A_0$. Nếu thu được hai bộ số trùng nhau tại hai thời điểm khác nhau $i \neq j$ thì $2^i A_0 = 2^j A_0 \implies A_0 = 0 \implies A_n = 0$ với mọi $n$.
Đặt $B_n = a_n^2 + b_n^2 + c_n^2 + d_n^2$. Ta có:
$$B_{n+1} = (a_n + b_n)^2 + (b_n + c_n)^2 + (c_n + d_n)^2 + (d_n + a_n)^2 = 2B_n + 2(a_n + c_n)(b_n + d_n).$$
Với $n \ge 1$, chú ý $a_n + c_n = (a_{n-1} + b_{n-1}) + (c_{n-1} + d_{n-1}) = A_{n-1} = 0$, nên $B_{n+1} = 2B_n = \dots = 2^n B_1$.
Lập luận tương tự suy ra $B_1 = 0$, tức:
$$(a + b)^2 + (b + c)^2 + (c + d)^2 + (d + a)^2 = 0 \implies a + b = b + c = c + d = d + a = 0$$
$$\implies b = -a,\; c = -b = a,\; d = -c = -a \quad (\text{đpcm}).$$

### Câu III

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-02-khtn-v2-hinh1.svg' | relative_url }}" alt="Hình vẽ Câu III ý 1 và 2 Vòng 2 KHTN">
  <figcaption>Hình vẽ Câu III (ý 1, 2) — Vòng 2.</figcaption>
</figure>

**1)** Dễ thấy $AP$ là phân giác $\widehat{BAC}$ và tứ giác $AQKF$ nội tiếp, suy ra:
$$\widehat{KFQ} = \widehat{KAQ} = \widehat{PAE},$$
do đó tứ giác $AEPF$ nội tiếp.

**2)** Vì $AQKF$ và $AEPF$ nội tiếp nên $\widehat{QKP} = \widehat{QAF} = \widehat{QEP}$, suy ra $FKEL$ nội tiếp.
Từ đó $\widehat{QLE} = \widehat{QFK} = \widehat{QAK} = \widehat{QAE}$, suy ra $ALEQ$ nội tiếp, nên $LA \perp LE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-02-khtn-v2-hinh2.svg' | relative_url }}" alt="Hình vẽ Câu III ý 3 Vòng 2 KHTN">
  <figcaption>Hình vẽ Câu III (ý 3) — Vòng 2.</figcaption>
</figure>

**3)** Gọi $H = KP \cap BC$. Khi đó $H$ là trực tâm $\triangle PAB$, nên $R$ nằm trên đường tròn $(BPH)$; ta cần chứng minh $(PBH)$ tiếp xúc với $(AST)$.
Từ câu 2), tứ giác $FKEL$ nội tiếp nên:
$$\widehat{SKE} = \widehat{FKE} - 90^\circ = 90^\circ - \widehat{ELF} = \widehat{SLA},$$
do đó $SLTK$ nội tiếp. Suy ra $\dfrac{AS}{AT} = \dfrac{AL}{AK} = \dfrac{AB}{AH}$, kéo theo $ST \parallel BH$ $(1)$.
Cũng do $SLTK$ nội tiếp nên $\triangle FSK \sim \triangle ETL$, dẫn đến:
$$\frac{SK}{LT} = \frac{FK}{EL} = \frac{AK}{AL} = \frac{HK}{BL}.$$
Hai tam giác vuông $KSH$ và $LTB$ đồng dạng, nên $\widehat{LBT} = \widehat{SHK}$. Gọi $X = BT \cap HS$, khi đó tứ giác $BHXP$ nội tiếp, tức $X \in (BPH)$ $(2)$.
Từ $(2)$ suy ra $\widehat{SXT} = \widehat{BXH} = 180^\circ - \widehat{BAH}$, nên $X \in (AST)$ $(3)$.
Từ $(1)$ và $(3)$ suy ra hai đường tròn $(AST)$ và $(BPH)$ tiếp xúc nhau tại $X$.

### Câu IV

**Bước 1.** Chứng minh:
$$\left[(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 3\right]^2 \ge \frac{4(a + b + c)(a^2 + b^2 + c^2)}{abc}.$$
Biến đổi tương đương:
$$\left[\frac{b + c}{a} + \frac{c + a}{b} + \frac{a + b}{c}\right]^2 \ge \frac{4(a + b + c)(a^2 + b^2 + c^2)}{abc}$$
$$\iff \big(bc(b + c) + ca(c + a) + ab(a + b)\big)^2 \ge 4abc(a + b + c)(a^2 + b^2 + c^2).$$
Khai triển hai vế và giản ước, bất đẳng thức tương đương với:
$$\frac{1}{2}a^4(b - c)^2 + \frac{1}{2}b^4(c - a)^2 + \frac{1}{2}c^4(a - b)^2 + a^2b^2(c - a)(c - b) + b^2c^2(a - b)(a - c) + c^2a^2(b - c)(b - a) \ge 0.$$
Ta chỉ cần chứng minh:
$$M = b^2c^2(b - a)(c - a) + c^2a^2(c - b)(a - b) + a^2b^2(a - c)(b - c) \ge 0.$$
Giả sử $a \ge b \ge c$. Viết $a^2b^2(a - c)(b - c) = a^2b^2(a - b)(b - c) + a^2b^2(b - c)^2$, suy ra:
$$M = b^2c^2(b - a)(c - a) + a^2b^2(b - c)^2 + (a - b)(b - c)(a^2b^2 - c^2a^2) \ge 0,$$
luôn đúng vì từng số hạng đều không âm.
Thay $a + b + c = 3$, ta thu được:
$$3abc\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} - 1\right)^2 \ge 4(a^2 + b^2 + c^2). \quad (1)$$

**Bước 2.** Chứng minh $a^2 + b^2 + c^2 + abc \ge 4$ (với $a + b + c = 3$).
Xét:
$$Q = \frac{a}{3a + bc} + \frac{b}{3b + ca} + \frac{c}{3c + ab} = \frac{a}{(a + b)(a + c)} + \frac{b}{(b + c)(b + a)} + \frac{c}{(c + a)(c + b)}$$
$$= \frac{2(ab + bc + ca)}{(a + b)(b + c)(c + a)} \le \frac{2(ab + bc + ca)}{\frac{8}{9}(a + b + c)(ab + bc + ca)} = \frac{3}{4}.$$
Áp dụng bất đẳng thức Cauchy–Schwarz:
$$9 = (a + b + c)^2 = \left(\sum_{\text{cyc}} \sqrt{\frac{a}{3a + bc}}\cdot\sqrt{a(3a + bc)}\right)^2 \le Q\big(3(a^2 + b^2 + c^2) + 3abc\big) \le \frac{9}{4}(a^2 + b^2 + c^2 + abc).$$
Suy ra $a^2 + b^2 + c^2 + abc \ge 4$ $(2)$.

**Kết luận.** Cộng $(1)$ và $(2)$ (đúng hơn là từ $(1)$ và $(2)$ suy ra):
$$3abc\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} - 1\right)^2 + abc \ge 4 + 3(a^2 + b^2 + c^2)$$
$$\iff 3\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} - 1\right)^2 + 1 \ge \frac{4}{abc} + 3\left(\frac{a}{bc} + \frac{b}{ca} + \frac{c}{ab}\right) \quad (\text{đpcm}).$$
