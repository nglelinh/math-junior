---
layout: thtt_article
title: "Hướng dẫn giải Đề thi tuyển sinh vào lớp 10 chuyên THPT TP. Hồ Chí Minh năm học 2017 – 2018"
slug: 05-huong-dan-giai-de-thi-lop-10-chuyen-thpt-tphcm-2017-2018
section: "Hướng dẫn giải đề thi"
author: "Nguyễn Đức Tấn – Nguyễn Anh Hoàng (TP. Hồ Chí Minh) giới thiệu"
issue: 484
month: "10"
year: 2017
magazine_pages: "8–10"
pages: [10, 11, 12]
lang: vi
permalink: /thtt/484/05-huong-dan-giai-de-thi-lop-10-chuyen-thpt-tphcm-2017-2018/
---

### Câu 1
a) Ta tính lần lượt các tổng đối xứng:
$$ab + bc + ca = \frac{1}{2}\left[(a + b + c)^2 - (a^2 + b^2 + c^2)\right] = \frac{1}{2}(9 - 29) = -10,$$
$$a^2b^2 + b^2c^2 + c^2a^2 = (ab + bc + ca)^2 - 2abc(a + b + c) = (-10)^2 - 2 \cdot 11 \cdot 3 = 34,$$
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) = 3(29 + 10) = 117 \Rightarrow a^3 + b^3 + c^3 = 150.$$
Từ đó suy ra:
$$\begin{aligned}
a^5 + b^5 + c^5 &= (a^3 + b^3 + c^3)(a^2 + b^2 + c^2) - (a^3b^2 + a^3c^2 + b^3a^2 + b^3c^2 + c^3a^2 + c^3b^2) \\
&= (a^3 + b^3 + c^3)(a^2 + b^2 + c^2) - \left[(a^2b^2 + b^2c^2 + c^2a^2)(a + b + c) - abc(ab + bc + ca)\right] \\
&= 150 \cdot 29 - \left[34 \cdot 3 - 11 \cdot (-10)\right] = 4350 - (102 + 110) = 4138.
\end{aligned}$$

b) Với $m, n \in \mathbb{N}^*$, ta có $(m + n)^2 < (m + n)^2 + 3m + n < (m + n + 2)^2$, tức là $(m + n)^2 < A < (m + n + 2)^2$.
Vì $A$ là số chính phương nên $A = (m + n + 1)^2$, suy ra:
$$(m + n)^2 + 3m + n = (m + n + 1)^2 \Rightarrow 3m + n = 2(m + n) + 1 \Rightarrow m = n + 1.$$
Khi đó $n^3 + 1 = (n + 1)(n^2 - n + 1) = m(n^2 - n + 1) \;\vdots\; m$.

### Câu 2
a) Điều kiện: $x \ge \dfrac{1}{3}$. Biến đổi phương trình:
$$\begin{aligned}
2(x + 2)\sqrt{3x - 1} = 3x^2 - 7x - 3 &\Leftrightarrow (x + 2)^2 + 2(x + 2)\sqrt{3x - 1} + (3x - 1) = 4x^2 \\
&\Leftrightarrow \left(x + 2 + \sqrt{3x - 1}\right)^2 = 4x^2 \\
&\Leftrightarrow \left[\begin{aligned} &x + 2 + \sqrt{3x - 1} = 2x \\ &x + 2 + \sqrt{3x - 1} = -2x \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &\sqrt{3x - 1} = x - 2 \\ &\sqrt{3x - 1} = -3x - 2. \end{aligned}\right.
\end{aligned}$$
Phương trình $\sqrt{3x - 1} = -3x - 2$ vô nghiệm (vì $x \ge \frac{1}{3}$ nên vế phải âm). Còn lại:
$$\begin{cases} x \ge 2 \\ 3x - 1 = (x - 2)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ x^2 - 7x + 5 = 0 \end{cases} \Leftrightarrow x = \frac{7 + \sqrt{29}}{2}.$$

b) Điều kiện: $xy \neq 0$. Biến đổi hệ:
$$\begin{cases} x + \dfrac{1}{y} - \dfrac{10}{x} = -1 \\ 20y^2 - xy - y = 1 \end{cases} \Leftrightarrow \begin{cases} x + 1 + \dfrac{1}{y} = \dfrac{10}{x} \\ xy + y + 1 = 20y^2 \end{cases} \Leftrightarrow \begin{cases} x^2 + x + \dfrac{x}{y} = 10 \\ \dfrac{x}{y} + \dfrac{1}{y} + \dfrac{1}{y^2} = 20. \end{cases}$$
Đặt $v = \dfrac{1}{y}$, hệ trở thành:
$$\begin{cases} x^2 + x + xv = 10 \\ xv + v + v^2 = 20. \end{cases}$$
Cộng hai phương trình theo vế: $(x + v)^2 + (x + v) = 30 \Leftrightarrow (x + v + 6)(x + v - 5) = 0 \Leftrightarrow v = -6 - x$ hoặc $v = 5 - x$.
- Nếu $v = -6 - x$: $x^2 + x + x(-6 - x) = 10 \Leftrightarrow -5x = 10 \Leftrightarrow x = -2$, $v = -4 \Rightarrow y = -\dfrac{1}{4}$.
- Nếu $v = 5 - x$: $x^2 + x + x(5 - x) = 10 \Leftrightarrow 6x = 10 \Leftrightarrow x = \dfrac{5}{3}$, $v = \dfrac{10}{3} \Rightarrow y = \dfrac{3}{10}$.

Vậy hệ có hai nghiệm $(x; y) \in \left\{\left(-2; -\dfrac{1}{4}\right), \left(\dfrac{5}{3}; \dfrac{3}{10}\right)\right\}$.

### Câu 3
**Bài toán phụ:** Đường tròn $(I)$ nội tiếp $\triangle ABC$ tiếp xúc với $AB, AC, BC$ tại $D, E, F$. Khi đó $AD = \dfrac{AB + AC - BC}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-14-tphcm-cau3-phu.svg' | relative_url }}" alt="Bài toán phụ Câu 3: Đường tròn (I) nội tiếp tam giác ABC">
  <figcaption>Hình minh họa bài toán phụ Câu 3</figcaption>
</figure>

*Chứng minh.* Theo tính chất hai tiếp tuyến cắt nhau, $AD = AE$, $BD = BF$, $CE = CF$. Do đó:
$$AB + AC - BC = (AD + DB) + (AE + EC) - (BF + FC) = 2AD \Rightarrow AD = \frac{AB + AC - BC}{2}.$$

**Trở lại Câu 3:**
a) Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Do $AB = AN$ nên $\triangle ABN$ cân tại $A$; tia phân giác $AI$ đồng thời là đường cao $\Rightarrow AI \perp BK$. Tương tự $\triangle ABM$ cân tại $B \Rightarrow BI \perp AK$. Suy ra $I$ là trực tâm $\triangle ABK \Rightarrow KI \perp AB$. Mà $KH \perp AB$ nên $I$ nằm trên $KH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-15-tphcm-cau3a.svg' | relative_url }}" alt="Hình minh họa Câu 3a: Tâm I nằm trên đường cao KH">
  <figcaption>Hình minh họa Câu 3a</figcaption>
</figure>

b) Gọi $L, T$ lần lượt là tiếp điểm của các đường tròn nội tiếp $\triangle ACH$ và $\triangle BCH$ với cạnh $CH$. Áp dụng bài toán phụ:
$$HL = \frac{AH + CH - AC}{2}, \quad HT = \frac{BH + CH - BC}{2}, \quad AH = \frac{AB + AC - BC}{2}, \quad BH = \frac{AB + BC - AC}{2}.$$
Do đó:
$$HL - HT = \frac{AH - BH + BC - AC}{2} = \frac{\dfrac{AB + AC - BC}{2} - \dfrac{AB + BC - AC}{2} + BC - AC}{2} = 0 \Rightarrow HL = HT \Rightarrow L \equiv T.$$
Vậy hai đường tròn nội tiếp $\triangle ACH$ và $\triangle BCH$ tiếp xúc nhau.

### Câu 4
Biến đổi biểu thức $P$:
$$\begin{aligned}
P &= \frac{16\sqrt{xy}}{x + y} + \frac{x^2 + y^2}{xy} = \left(\frac{16\sqrt{xy}}{x + y} - 8\right) + \left(\frac{x^2 + y^2}{xy} - 2\right) + 10 \\
&= \frac{-8(\sqrt{x} - \sqrt{y})^2}{x + y} + \frac{(x - y)^2}{xy} + 10 = (\sqrt{x} - \sqrt{y})^2 \left[\frac{(\sqrt{x} + \sqrt{y})^2}{xy} - \frac{8}{x + y}\right] + 10 \\
&= (\sqrt{x} - \sqrt{y})^2 \left[\frac{(x + y)(\sqrt{x} + \sqrt{y})^2 - 8xy}{xy(x + y)}\right] + 10.
\end{aligned}$$
Vì $(x + y)(\sqrt{x} + \sqrt{y})^2 \ge 2\sqrt{xy} \cdot 4\sqrt{xy} = 8xy$ nên phần trong ngoặc vuông không âm, suy ra $P \ge 10$. Đẳng thức xảy ra khi và chỉ khi $x = y$. Vậy $\min P = 10$.

### Câu 5
a) Ta có $\widehat{MOC} = \widehat{OBC} + \widehat{OCB} = \dfrac{\widehat{ABC} + \widehat{ACB}}{2} = 90^\circ - \dfrac{\widehat{BAC}}{2} = \widehat{AHL} = \widehat{MHC}$.
Suy ra tứ giác $OHMC$ nội tiếp $\Rightarrow \widehat{OMC} = \widehat{OHC} = 90^\circ$.
Tương tự $\widehat{NOB} = 90^\circ - \dfrac{\widehat{BAC}}{2} = \widehat{ALN} \Rightarrow$ tứ giác $BLNO$ nội tiếp $\Rightarrow \widehat{ONB} = \widehat{OLB} = 90^\circ$.
Từ $\widehat{OMC} = \widehat{ONB} = 90^\circ$ suy ra tứ giác $BCMN$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-16-tphcm-cau5.svg' | relative_url }}" alt="Hình minh họa Câu 5: Đường tròn nội tiếp tâm O và tứ giác nội tiếp BCFD">
  <figcaption>Hình minh họa Câu 5</figcaption>
</figure>

b) Gọi $P = OD \cap LH$, $I = OA \cap LH$, và $K$ là trung điểm $BC$.
Từ $\triangle ODA \backsim \triangle OIP$ (g.g) $\Rightarrow \dfrac{OD}{OI} = \dfrac{OA}{OP} \Rightarrow OI \cdot OA = OD \cdot OP$.
Trong $\triangle HOA$ vuông tại $H$ có đường cao $HI$ nên $OI \cdot OA = OH^2$.
Suy ra $OD \cdot OP = OH^2 = OJ^2 \Rightarrow \triangle OJP \backsim \triangle ODJ$ (c.g.c) $\Rightarrow \widehat{OJP} = \widehat{ODJ} = 90^\circ$, nên $P \in BC$.
Lại có:
$$\widehat{BJN} = \widehat{JNO} + \widehat{JCO} = \widehat{JBO} + \widehat{JCO} = \frac{\widehat{ABC} + \widehat{ACB}}{2} = \widehat{KBM} + \widehat{OCH} = \widehat{KMB} + \widehat{OMH} = \widehat{KMH}.$$
Suy ra tứ giác $MNJK$ nội tiếp $\Rightarrow \triangle PNJ \backsim \triangle PKM$ (g.g) $\Rightarrow PK \cdot PJ = PN \cdot PM$.
Kết hợp với tứ giác $KJDF$ nội tiếp ($PK \cdot PJ = PD \cdot PF$) và tứ giác $BCMN$ nội tiếp ($PM \cdot PN = PB \cdot PC$), ta được $PD \cdot PF = PB \cdot PC$.
Xét $\triangle PBD$ và $\triangle PFC$ có $\widehat{BPD}$ chung và $\dfrac{PD}{PC} = \dfrac{PB}{PF}$, suy ra $\triangle PBD \backsim \triangle PFC$ (c.g.c) $\Rightarrow \widehat{PBD} = \widehat{PFC}$. Vậy tứ giác $BCFD$ nội tiếp, tức bốn điểm $B, D, F, C$ cùng thuộc một đường tròn.

### Câu 6
Xét hai trường hợp:

**Trường hợp 1:** Tồn tại một điểm là đầu mút của ít nhất 4 đoạn màu xanh. Vì không có tam giác nào có 3 cạnh xanh, 4 đầu mút kia đôi một nối với nhau bằng đoạn màu đỏ, tạo thành 4 điểm mà tất cả 6 đoạn nối đều màu đỏ.

**Trường hợp 2:** Cả 9 điểm đều là đầu mút của tối đa 3 đoạn xanh, tức mỗi điểm là đầu mút của ít nhất 5 đoạn đỏ.
Giả sử mọi điểm đều là đầu mút của đúng 5 đoạn đỏ. Gọi $A$ là tập các đầu mút màu đỏ; mỗi đoạn đỏ góp 2 đầu mút nên $|A|$ phải là số chẵn, mâu thuẫn với $|A| = 5 \cdot 9 = 45$. Do đó tồn tại điểm $M$ là đầu mút của ít nhất 6 đoạn đỏ.
Gọi $B$ là tập 6 đầu mút còn lại của các đoạn đỏ xuất phát từ $M$. Ta chứng minh trong $B$ luôn có một tam giác 3 cạnh đỏ: chọn $N \in B$ bất kỳ, có 5 đoạn nối $N$ với 5 điểm còn lại của $B$, nên theo nguyên lý Dirichlet có ít nhất 3 đoạn cùng màu:
- Nếu có 3 đoạn đỏ nối với $N$: 3 đầu mút kia không thể tạo thành tam giác xanh nên có ít nhất 1 cạnh đỏ; cạnh đó cùng 2 đoạn đỏ nối tới $N$ lập thành một tam giác đỏ.
- Nếu có 3 đoạn xanh nối với $N$: 3 đầu mút kia không thể có cạnh xanh nào nối nhau, nên chính 3 điểm đó tạo thành tam giác đỏ.

Tam giác đỏ này cùng điểm $M$ tạo thành 4 điểm có đủ 6 đoạn nối màu đỏ.
