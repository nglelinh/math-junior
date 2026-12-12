---
layout: thtt_article
title: "Giải bài kỳ trước (Số 506)"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
pages: "24–32"
permalink: /thtt/510/giai-bai-ky-truoc-506/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/510/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

### Bài T1/506

**Đề bài.** Tìm tất cả các số nguyên $x, y, z$ thỏa mãn $3x^2 + 6y^2 + 2z^2 + 3y^2z^2 - 18x = 6$.

**Lời giải.** (*Nguyễn Việt Hải* phụ trách)

Biến đổi phương trình về dạng tổng các bình phương:
$$3(x - 3)^2 + 6y^2 + 2z^2 + 3y^2z^2 = 33. \tag{1}$$
Từ $(1)$ suy ra $2z^2 \vdots 3$, nên $z \vdots 3$. Mặt khác $2z^2 \le 33 \Rightarrow z^2 < 17$, do đó chỉ có thể $z^2 = 0$ hoặc $z^2 = 9$.

1. **Trường hợp $z^2 = 0$ ($z = 0$):** $(1)$ trở thành $(x - 3)^2 + 2y^2 = 11$. Vì $2y^2 \le 11$ nên $y^2 \in \{0, 1, 4\}$.
   - $y^2 = 0 \Rightarrow (x - 3)^2 = 11$ (vô nghiệm nguyên).
   - $y^2 = 4 \Rightarrow (x - 3)^2 = 3$ (vô nghiệm nguyên).
   - $y^2 = 1 \Rightarrow (x - 3)^2 = 9 \Rightarrow x \in \{0, 6\},\; y \in \{1, -1\}$.
2. **Trường hợp $z^2 = 9$:** $(1)$ trở thành $(x - 3)^2 + 11y^2 = 5$, suy ra $y = 0$ và $(x - 3)^2 = 5$ (vô nghiệm nguyên).

Vậy có $4$ bộ nghiệm nguyên $(x; y; z)$ là $(0; 1; 0)$, $(0; -1; 0)$, $(6; 1; 0)$, $(6; -1; 0)$.

### Bài T2/506

**Đề bài.** Cho tam giác $ABC$ cân tại $A$. Gọi $H$ là điểm thuộc miền trong góc $A$ sao cho $HB \perp BA$ và $HC \perp CA$. Trên đoạn $BC$ lấy điểm $M$ sao cho $BM = \frac{1}{4}BC$. Gọi $N$ là trung điểm $AC$. Tính số đo góc $\widehat{HMN}$.

**Lời giải.** (*Nguyễn Hiệp* phụ trách)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-04-t2-506.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/506">
  <figcaption>Hình vẽ Bài T2/506.</figcaption>
</figure>

Gọi $I = AH \cap BC$, $J = MN \cap AB$, và dựng điểm $K$ sao cho $N$ là trung điểm của $IK$.
- Hai tam giác vuông $\triangle ABH = \triangle ACH$ (cạnh huyền – cạnh góc vuông vì $AH$ chung và $AB = AC$), suy ra $HB = HC$.
- Vì $AB = AC$ và $HB = HC$ nên $AH$ là đường trung trực của $BC$, do đó $I$ là trung điểm $BC$. Kết hợp $BM = \frac{1}{4}BC$ suy ra $BM = IM$.
- Xét $\triangle ANK = \triangle CNI$ (c.g.c) $\Rightarrow AK = CI = IB$ và $\widehat{KAC} = \widehat{ICA}$, suy ra $AK \parallel BC$.
- Từ đó $\triangle AKB = \triangle IBK$ (c.g.c) $\Rightarrow \widehat{ABK} = \widehat{IKB}$ và $AB = IK$, nên $IN \parallel AB$ và $IN = \frac{1}{2}IK = \frac{1}{2}AB$.
- Xét $\triangle BMJ = \triangle IMN$ (g.c.g vì $MB = MI$, $\widehat{JBM} = \widehat{NIM}$, $\widehat{BMJ} = \widehat{IMN}$) $\Rightarrow MJ = MN$ và $BJ = IN = \frac{1}{2}AB = \frac{1}{2}AC = NC$.
- Xét hai tam giác vuông $\triangle HJB = \triangle HNC$ (c.g.c vì $HB = HC,\; BJ = NC,\; \widehat{HBJ} = \widehat{HCN} = 90^\circ$) $\Rightarrow HJ = HN$.

Tam giác $HJN$ cân tại $H$ có $HM$ là trung tuyến nên $HM$ cũng là đường cao. Vậy $\widehat{HMN} = 90^\circ$.

### Bài T3/506

**Đề bài.** Tìm các cặp số nguyên $(x, y)$ thỏa mãn:
$$y^3 - 2(x - 4)y^2 + (x^2 - 9x - 1)y + 3x^2 + x = 0. \tag{1}$$

**Lời giải.** (*Phạm Thị Bạch Ngọc* phụ trách)

Đặt $x = y + t$ với $t \in \mathbb{Z}$. Thay vào $(1)$ và rút gọn, ta thu được phương trình bậc hai ẩn $y$:
$$2y^2 - t(3 - t)y + 3t^2 + t = 0. \tag{2}$$
Biệt thức của $(2)$ là:
$$\Delta = t^2(3 - t)^2 - 8(3t^2 + t) = t(t + 1)^2(t - 8).$$
- Nếu $\Delta = 0 \Leftrightarrow t \in \{-1, 0, 8\}$:
  - $t = 0 \Rightarrow y = 0, x = 0$.
  - $t = 8 \Rightarrow y = -10, x = -2$.
  - $t = -1 \Rightarrow y = -1, x = -2$.
- Nếu $t \notin \{-1, 0, 8\}$: để $(2)$ có nghiệm nguyên thì $t(t - 8) = a^2$ ($a \in \mathbb{N}^*$) $\Leftrightarrow (t - 4 + a)(t - 4 - a) = 16$. Vì hai thừa số cùng chẵn và $t - 4 + a > t - 4 - a$, ta chỉ có hai khả năng:
  1. $t - 4 + a = 8,\; t - 4 - a = 2 \Rightarrow t = 9,\; a = 3$, tìm được $(x, y) \in \{(3, -6),\; (-12, -21)\}$.
  2. $t - 4 + a = -2,\; t - 4 - a = -8 \Rightarrow t = -1$ (loại).

Vậy có $5$ cặp số nguyên thỏa mãn là $(0; 0)$, $(-2; -1)$, $(-2; -10)$, $(3; -6)$, $(-12; -21)$.

### Bài T4/506

**Đề bài.** Cho tam giác nhọn $ABC$ có hai đường cao $BE$ và $CF$. Kẻ $FH$ và $EK$ cùng vuông góc với $BC$ ($H, K \in BC$). Kẻ $HM \parallel AC$ ($M \in AB$) và $KN \parallel AB$ ($N \in AC$). Chứng minh rằng $EF \parallel MN$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-05-t4-506.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/506">
  <figcaption>Hình vẽ Bài T4/506.</figcaption>
</figure>

Kẻ đường cao $AD$ của tam giác $ABC$ ($D \in BC$); ba đường cao $AD, BE, CF$ đồng quy tại $I$.
- Vì tứ giác $ABDE$ nội tiếp nên $\widehat{BAC} = \widehat{EDC}$. Lại có $KN \parallel AB$ nên $\widehat{BAC} = \widehat{KNC}$. Do đó $\widehat{EDC} = \widehat{KNC}$, suy ra tứ giác $DKNE$ nội tiếp. Vì $\widehat{DKE} = 90^\circ$ ($EK \perp BC$) nên $\widehat{DNE} = 90^\circ$, tức là $DN \perp AC$.
- Chứng minh tương tự, tứ giác $DHMF$ nội tiếp và $\widehat{DHF} = 90^\circ$ nên $\widehat{DMF} = 90^\circ$, tức là $DM \perp AB$.
- Từ $\widehat{AMD} = \widehat{AND} = 90^\circ$ suy ra tứ giác $AMDN$ nội tiếp đường tròn đường kính $AD$, nên $\widehat{AMN} = \widehat{ADN} = 90^\circ - \widehat{DAC} = \widehat{ACB}$.
- Mặt khác tứ giác $BCEF$ nội tiếp nên $\widehat{AFE} = \widehat{ACB}$.

Suy ra $\widehat{AMN} = \widehat{AFE}$, do đó $EF \parallel MN$.

### Bài T5/506

**Đề bài.** Giải phương trình:
$$\sqrt{\frac{x - 1}{x + 1}} + \frac{2x + 6}{\left(\sqrt{x - 1} + \sqrt{x + 3}\right)^2} = 2.$$

**Lời giải.** (*Nguyễn Anh Dũng* phụ trách)

Điều kiện xác định: $x \ge 1$. Đặt $a = \sqrt{x - 1} \ge 0$ và $b = \sqrt{x + 3} > 0$, ta có $b^2 = x + 3$ và $a^2 + b^2 = 2(x + 1)$, nên phương trình viết lại thành:
$$\sqrt{\frac{2a^2}{a^2 + b^2}} + \frac{2b^2}{(a + b)^2} = 2.$$
Đặt $t = \frac{a}{b} \ge 0$, phương trình trở thành:
$$\sqrt{\frac{2t^2}{t^2 + 1}} + \frac{2}{(t + 1)^2} = 2 \iff \sqrt{\frac{2t^2}{t^2 + 1}} = \frac{2t(t + 2)}{(t + 1)^2}.$$
- Với $t = 0$ (tức $a = 0 \Leftrightarrow x = 1$): phương trình thỏa mãn.
- Với $t > 0$: chia hai vế cho $t > 0$ và bình phương, ta được:
  $$\frac{2}{t^2 + 1} = \frac{4(t + 2)^2}{(t + 1)^4} \iff 2(t + 2)^2(t^2 + 1) - (t + 1)^4 = 0.$$
  Khai triển vế trái:
  $$2(t^2 + 4t + 4)(t^2 + 1) - (t^4 + 4t^3 + 6t^2 + 4t + 1) = t^4 + 4t^3 + 4t^2 + 4t + 7 > 0 \quad (\forall t > 0),$$
  nên phương trình vô nghiệm với $t > 0$.

Vậy phương trình có nghiệm duy nhất $x = 1$.

### Bài T6/506

**Đề bài.** Cho $0 < a < b$ thỏa mãn $a^b = b^a$. Chứng minh rằng tồn tại số thực dương $c$ sao cho $a = \left(1 + \frac{1}{c}\right)^c$ và $b = \left(1 + \frac{1}{c}\right)^{c+1}$.

**Lời giải.** (*Vũ Đình Hòa* phụ trách — theo lời giải của bạn Đinh Đoàn Xuân Phương, THPT chuyên Võ Nguyên Giáp, Quảng Bình)

Chọn $c = \frac{a}{b - a} > 0$. Từ $a^b = b^a \Rightarrow a^{b-a} = \left(\frac{b}{a}\right)^a$, ta có:
$$a = \left(\frac{b}{a}\right)^{\frac{a}{b-a}} = \left(1 + \frac{b - a}{a}\right)^{\frac{a}{b-a}} = \left(1 + \frac{1}{c}\right)^c,$$
và do đó:
$$b = a \cdot \frac{b}{a} = \left(1 + \frac{1}{c}\right)^c \left(1 + \frac{1}{c}\right) = \left(1 + \frac{1}{c}\right)^{c+1}.$$

### Bài T7/506

**Đề bài.** Giải hệ phương trình:
$$\begin{cases} \tan x - \tan y = (1 + \sqrt{x + y})^y - (1 + \sqrt{x + y})^x, \\ 3^{\sqrt{1 - x}} + 5^{\sqrt{1 - y}} = 2\left(1 + \sqrt{9 - 10x + y}\right). \end{cases}$$

**Lời giải.** (*Nguyễn Minh Đức* phụ trách)

Điều kiện xác định: $x + y \ge 0,\; x \le 1,\; y \le 1,\; 10x - y \le 9$ (từ đó suy ra $-\frac{\pi}{2} < -1 \le x, y \le 1 < \frac{\pi}{2}$).

Trên $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ hàm $\tan t$ đồng biến:
- Nếu $x > y$ thì $\tan x > \tan y$, trong khi $1 + \sqrt{x+y} > 1$ nên $(1+\sqrt{x+y})^y < (1+\sqrt{x+y})^x$, vế trái dương còn vế phải âm (vô lí).
- Tương tự loại trường hợp $x < y$.

Do đó phương trình thứ nhất tương đương với $x = y$ và $0 \le x \le 1$. Thay vào phương trình thứ hai và đặt $a = \sqrt{1 - x} \in [0, 1]$, ta được:
$$f(a) = 3^a + 5^a - 6a - 2 = 0.$$
Ta có $f(0) = f(1) = 0$ và $f'(a) = 3^a \ln 3 + 5^a \ln 5 - 6$ đồng biến thực sự trên $[0, 1]$, nên $f'(a) = 0$ có không quá một nghiệm. Theo định lí Rolle, $f(a) = 0$ có không quá hai nghiệm trên $[0, 1]$, suy ra $a \in \{0, 1\}$.

Vậy hệ có hai nghiệm là $(x, y) = (1, 1)$ và $(x, y) = (0, 0)$.

### Bài T8/506

**Đề bài.** Chứng minh rằng với mọi tam giác $ABC$ có độ dài ba cạnh $a, b, c$ và ba trung tuyến $m_a, m_b, m_c$, ta luôn có:
$$\frac{(b + c)a}{m_a^2} + \frac{(c + a)b}{m_b^2} + \frac{(a + b)c}{m_c^2} \ge 8.$$

**Lời giải.** (*Hồ Quang Vinh* phụ trách)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-06-t8-506.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/506">
  <figcaption>Hình vẽ Bài T8/506.</figcaption>
</figure>

Gọi $D, E, F$ lần lượt là trung điểm của $BC, CA, AB$ và $G$ là trọng tâm $\triangle ABC$.
- Áp dụng bất đẳng thức Ptolemy cho tứ giác $BDGF$:
  $$FD \cdot BG \le FG \cdot BD + BF \cdot GD \implies 2bm_b \le am_c + cm_a \implies 2b^2 m_b \le abm_c + bcm_a. \tag{1}$$
- Áp dụng bất đẳng thức Ptolemy cho tứ giác $AFDC$:
  $$AD \cdot CF \le FD \cdot AC + AF \cdot CD \implies 4m_a m_c \le 2b^2 + ac \implies 4m_a m_b m_c \le 2b^2 m_b + acm_b. \tag{2}$$

Cộng $(1)$ và $(2)$ suy ra $4m_a m_b m_c \le bcm_a + acm_b + abm_c$, tức là:
$$\frac{ab}{m_a m_b} + \frac{bc}{m_b m_c} + \frac{ca}{m_c m_a} \ge 4. \tag{3}$$
Mặt khác, theo bất đẳng thức AM–GM:
$$\frac{(b+c)a}{m_a^2} + \frac{(c+a)b}{m_b^2} + \frac{(a+b)c}{m_c^2} = \left(\frac{ab}{m_a^2} + \frac{ab}{m_b^2}\right) + \left(\frac{bc}{m_b^2} + \frac{bc}{m_c^2}\right) + \left(\frac{ca}{m_c^2} + \frac{ca}{m_a^2}\right) \ge 2\left(\frac{ab}{m_a m_b} + \frac{bc}{m_b m_c} + \frac{ca}{m_c m_a}\right) \ge 8.$$
Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

### Bài T9/506

**Đề bài.** Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Tìm giá trị nhỏ nhất của:
$$M = \sqrt[3]{\frac{a^5}{b^4}} + \sqrt[3]{\frac{b^5}{c^4}} + \sqrt[3]{\frac{c^5}{a^4}}.$$

**Lời giải.** (*Trần Hữu Nam* phụ trách)

**Cách 1.** Áp dụng bất đẳng thức AM–GM cho $9$ số dương:
$$3\sqrt[3]{\frac{a^5}{b^4}} + 4ab + 2 = \sqrt[3]{\frac{a^5}{b^4}} + \sqrt[3]{\frac{a^5}{b^4}} + \sqrt[3]{\frac{a^5}{b^4}} + ab + ab + ab + ab + 1 + 1 \ge 9\sqrt[9]{\frac{a^5}{b^4} \cdot a^4 b^4} = 9a.$$
Suy ra $3\sqrt[3]{\frac{a^5}{b^4}} \ge 9a - 4ab - 2$. Cộng vòng quanh ba bất đẳng thức tương tự:
$$3M \ge 9(a + b + c) - 4(ab + bc + ca) - 6 = 21 - 4(ab + bc + ca) \ge 21 - 4 \cdot \frac{(a + b + c)^2}{3} = 9,$$
nên $M \ge 3$. Đẳng thức xảy ra khi $a = b = c = 1$.

**Cách 2.** Đặt $a = x^3, b = y^3, c = z^3 \Rightarrow x^3 + y^3 + z^3 = 3$ và $M = \frac{x^5}{y^4} + \frac{y^5}{z^4} + \frac{z^5}{x^4}$. Theo AM–GM:
$$\frac{x^5}{y^4} + 2x^2y^2 \ge 3x^3 \implies M \ge 3(x^3 + y^3 + z^3) - 2(x^2y^2 + y^2z^2 + z^2x^2) = 9 - 2(x^2y^2 + y^2z^2 + z^2x^2).$$
Theo bất đẳng thức Hölder: $(x^2 + y^2 + z^2)^3 \le (x^3 + y^3 + z^3)^2 (1 + 1 + 1) = 27 \Rightarrow x^2 + y^2 + z^2 \le 3$, suy ra $x^2y^2 + y^2z^2 + z^2x^2 \le \frac{(x^2 + y^2 + z^2)^2}{3} \le 3$, do đó $M \ge 9 - 6 = 3$. Vậy $\min M = 3$.

### Bài T10/506

**Đề bài.** Tìm tất cả các số tự nhiên $n$ sao cho $2^n + n^2 + 1$ là số chính phương.

**Lời giải.** (*Đặng Hùng Thắng* phụ trách — theo lời giải của bạn Lê Tuấn Nghĩa, THCS Đoàn Thị Điểm, Hưng Yên)

- $n = 0$: $2^0 + 0 + 1 = 2$ (không là số chính phương).
- $n = 1$: $2^1 + 1 + 1 = 4 = 2^2$ (thỏa mãn).
- $n > 1$:
  - Nếu $n$ lẻ thì $2^n + n^2 + 1 \equiv 0 + 1 + 1 = 2 \pmod 4$, không thể là số chính phương.
  - Nếu $n = 2k$ ($k \in \mathbb{N}^*$): xét $2^{2k} + 4k^2 + 1 = a^2$. Thử trực tiếp $k \in \{1, 2, 3, 4, 5, 6\}$ thấy duy nhất $k = 1$ ($n = 2 \Rightarrow 9 = 3^2$) thỏa mãn. Với $k \ge 7$, quy nạp chứng minh $2^{k-1} > k^2 \Rightarrow 2 \cdot 2^k > 4k^2$, do đó:
    $$(2^k)^2 < 2^{2k} + 4k^2 + 1 < 2^{2k} + 2 \cdot 2^k + 1 = (2^k + 1)^2,$$
    nên không có thêm nghiệm.

Vậy $n \in \{1, 2\}$.

### Bài T11/506

**Đề bài.** Cho dãy số nguyên dương $(a_n)$ tăng nghiêm ngặt. Đặt
$$S_n = \frac{\sqrt{a_1}}{[a_1, a_2]} + \frac{\sqrt{a_2}}{[a_2, a_3]} + \dots + \frac{\sqrt{a_n}}{[a_n, a_{n+1}]},$$
trong đó $[x, y]$ là bội số chung nhỏ nhất của $x$ và $y$. Chứng minh rằng dãy $(S_n)$ có giới hạn hữu hạn khi $n \to +\infty$.

**Lời giải.** (*Nguyễn Văn Mậu* phụ trách)

Dễ thấy $(S_n)$ tăng nghiêm ngặt. Ta chứng minh bổ đề: với mọi số nguyên dương $m > n \ge 1$,
$$\frac{\sqrt{n}}{[m, n]} < \frac{2}{\sqrt{n}} - \frac{2}{\sqrt{m}}. \tag{1}$$
Đặt $d = \gcd(m, n)$, $m = dm_1, n = dn_1$ ($m_1 > n_1 \ge 1$). Khi đó $[m, n] = dm_1n_1$, và $(1)$ tương đương:
$$\frac{\sqrt{dn_1}}{dm_1n_1} < \frac{2}{\sqrt{d}}\left(\frac{1}{\sqrt{n_1}} - \frac{1}{\sqrt{m_1}}\right) \iff \frac{1}{\sqrt{m_1}} < 2\frac{m_1 - n_1}{\sqrt{m_1} + \sqrt{n_1}}.$$
Bất đẳng thức này hiển nhiên đúng vì $m_1 - n_1 \ge 1$ và $\frac{1}{\sqrt{m_1}} < \frac{2}{\sqrt{m_1} + \sqrt{n_1}} \le 2\frac{m_1 - n_1}{\sqrt{m_1} + \sqrt{n_1}}$.

Áp dụng $(1)$ cho từng số hạng của $S_n$:
$$S_n < 2\left(\frac{1}{\sqrt{a_1}} - \frac{1}{\sqrt{a_2}} + \frac{1}{\sqrt{a_2}} - \dots - \frac{1}{\sqrt{a_{n+1}}}\right) = 2\left(\frac{1}{\sqrt{a_1}} - \frac{1}{\sqrt{a_{n+1}}}\right) < \frac{2}{\sqrt{a_1}}.$$
Dãy $(S_n)$ tăng và bị chặn trên nên có giới hạn hữu hạn khi $n \to +\infty$.

### Bài T12/506

**Đề bài.** Cho tam giác nhọn $ABC$ ($AB < AC$) có hai đường cao $BE, CF$ cắt nhau tại $H$. Gọi $I$ là tâm đường tròn đi qua $A, B$ và tiếp xúc với $BC$; $J$ là tâm đường tròn đi qua $B, H$ và tiếp xúc với $BC$. Gọi $M$ là trung điểm $AH$ và $S = EF \cap BC$. Chứng minh rằng $SM$ chia đôi $IJ$.

**Lời giải.** (*Nguyễn Minh Hà* phụ trách — theo lời giải của bạn Nguyễn Trúc Như Bình, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-07-t12-506.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/506">
  <figcaption>Hình vẽ Bài T12/506.</figcaption>
</figure>

Gọi $D = AH \cap BC$, $N = AI \cap HJ$; $X, Y$ lần lượt là giao điểm của $NA, NH$ với $EF$; $Z$ là hình chiếu của $N$ trên $BC$.
- Tứ giác $AEHF$ nội tiếp. Vì $IA = IB$ và $IB \parallel AH$ nên $\widehat{NAB} = \widehat{IAB} = \widehat{IBA} = \widehat{HAB}$ và $\widehat{XAB} = \widehat{FAH} = \widehat{FEH} = \widehat{XEB}$, suy ra $AB$ là phân giác trong $\triangle AHN$ và tứ giác $AEBX$ nội tiếp $(1)$.
- Tương tự, vì $JH = JB$ và $JB \parallel AH$ nên $\widehat{NHB} = \widehat{JHB} = \widehat{JBH} = \widehat{DHB}$ và $\widehat{YHB} = \widehat{BHD} = \widehat{EHA} = \widehat{EFA} = \widehat{YFB}$, suy ra $HB$ là phân giác ngoài $\triangle AHN$ và tứ giác $HFYB$ nội tiếp $(2)$.
- Từ $(1)$ và $(2)$ suy ra $NB$ là phân giác ngoài của $\triangle AHN$ $(3)$, đồng thời $\widehat{NXB} = \widehat{NYB} = \widehat{NZB} = 90^\circ$. Vậy $X, Y, Z, N, B$ cùng thuộc đường tròn đường kính $NB$. Kết hợp với $(3)$ suy ra $ZN$ là phân giác góc $\widehat{XZY}$ $(4)$.
- Do $NZ \parallel AH$, $MA = MH$, $ZN \perp ZS$ và $X, Y, S$ thẳng hàng, phép chiếu hàng điểm điều hòa cho:
  $$N(XYMZ) = N(AHMZ) = -1 = Z(XYSN) = N(XYSZ).$$
Suy ra $S, M, N$ thẳng hàng. Cuối cùng, vì $IJ \parallel AH$ và $MA = MH$, theo định lí Thales trong $\triangle NAH$ thì đường thẳng $SMN$ đi qua trung điểm của $IJ$.

### Bài L1/506

**Đề bài.** Một chất điểm $M$ chuyển động tròn đều ngược chiều kim đồng hồ trên đường tròn tâm $O$. Hình chiếu $P$ của $M$ trên trục $Ox$ dao động điều hòa với phương trình $x = 8\cos\left(10t - \frac{\pi}{6}\right)\text{ (cm)}$. Tìm phương trình chuyển động $y(t)$ của hình chiếu $Q$ của $M$ trên trục $O'y$ lập với $Ox$ góc $45^\circ$ (như hình vẽ).

**Lời giải.** (*Nguyễn Xuân Quang* phụ trách)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-08-l1-506.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/506">
  <figcaption>Hình vẽ Bài L1/506.</figcaption>
</figure>

Kẻ trục $Oy'$ song song và cùng chiều với $O'y$. Hình chiếu của $M$ trên $Oy'$ dao động điều hòa với phương trình:
$$y' = 8\cos\left(10t - \frac{\pi}{6} - \frac{\pi}{4}\right) = 8\cos\left(10t - \frac{5\pi}{12}\right)\text{ (cm)}.$$
Trên trục $O'y$, vị trí cân bằng của $Q$ (hình chiếu của $O$ lên $O'y$) có tọa độ $y_0 = \frac{O'O}{\cos 45^\circ} = 4\sqrt{2}\text{ cm}$. Vậy:
$$y_Q(t) = 4\sqrt{2} + 8\cos\left(10t - \frac{5\pi}{12}\right)\text{ (cm)}.$$

### Bài L2/506

**Đề bài.** Có ba dụng cụ gồm điện trở thuần $R = 30\,\Omega$, cuộn cảm thuần $L$ và tụ điện $C$. Đặt điện áp xoay chiều $u = U_0\cos(\omega t + \varphi)\text{ (V)}$ lần lượt vào đoạn mạch nối tiếp $R, L$ và đoạn mạch nối tiếp $R, C$ thì cường độ dòng điện là $i_1 = 6\cos\left(\omega t + \frac{\pi}{7}\right)\text{ (A)}$ và $i_2 = 6\cos\left(\omega t + \frac{10\pi}{21}\right)\text{ (A)}$. Khi đặt điện áp trên vào đoạn mạch $R, L, C$ mắc nối tiếp thì công suất tiêu thụ bằng bao nhiêu?

**Lời giải.** (*Đinh Thị Thái Quỳnh* phụ trách)

Hai dòng điện có cùng biên độ $I_0 = 6\text{ A}$ nên $Z_{RL} = Z_{RC} \Rightarrow Z_L = Z_C$. Độ lệch pha giữa hai dòng điện là $\Delta\varphi = \frac{10\pi}{21} - \frac{\pi}{7} = \frac{\pi}{3}$, suy ra mỗi mạch lệch pha $\frac{\pi}{6}$ so với điện áp. Do đó tổng trở mỗi mạch là $Z = \frac{R}{\cos(\pi/6)} = 20\sqrt{3}\,\Omega$, và điện áp hiệu dụng là:
$$U = I \cdot Z = \frac{6}{\sqrt{2}} \cdot 20\sqrt{3} = 60\sqrt{6}\text{ (V)}.$$
Vì $Z_L = Z_C$ nên khi mắc nối tiếp $R, L, C$ xảy ra cộng hưởng điện, công suất tiêu thụ là:
$$\mathcal{P} = \frac{U^2}{R} = \frac{(60\sqrt{6})^2}{30} = 720\text{ (W)}.$$
