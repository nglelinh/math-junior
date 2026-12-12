---
layout: thtt_article
title: "Mở rộng một bất đẳng thức trong tam giác"
slug: "mo-rong-mot-bat-dang-thuc-trong-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Xuân Lộc (Cựu HS THPT chuyên ĐHSP Hà Nội) — Nguyễn Thị Minh Anh (HS 12T1, THPT chuyên ĐHSP Hà Nội)"
issue: 579
month: 9
year: 2025
magazine_pages: "14–17"
pages: "14–17"
lang: vi
permalink: /thtt/579/mo-rong-mot-bat-dang-thuc-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Bài báo này xin giới thiệu với bạn đọc Toán học và Tuổi trẻ một bất đẳng thức thú vị trong tam giác cùng với các mở rộng của nó trong mặt phẳng và trong không gian.

**Bài toán 1.** *Cho điểm $$M$$ nằm trong tam giác $$ABC$$. $$A_1, B_1, C_1$$ theo thứ tự là giao điểm của $$AM, BM, CM$$ và $$BC, CA, AB$$. Chứng minh rằng*

$$S_{A_1 B_1 C_1} \le \frac{1}{4} S_{ABC}.$$

**Lời giải.** Ta cần có hai bổ đề.

**Bổ đề 1.** *Cho điểm $$M$$ nằm trong tam giác $$ABC$$ và $$\alpha, \beta, \gamma$$ là các số thực dương sao cho $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0}$$. Nếu $$A_1$$ là giao điểm của $$AM$$ và $$BC$$ thì $$\frac{MA_1}{AA_1} = \frac{\alpha}{\alpha + \beta + \gamma}$$.*

*Chứng minh* (h.1). Vì $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0}$$ nên qua phép chiếu vectơ phương $$(BC)$$ lên đường thẳng $$AA_1$$, ta có:

$$\vec{0} = \alpha\overrightarrow{MA} + \beta\overrightarrow{MA_1} + \gamma\overrightarrow{MA_1} = \alpha\overrightarrow{MA} + (\beta + \gamma)\overrightarrow{MA_1}.$$

Từ đó, chú ý rằng các vectơ $$\overrightarrow{MA}, \overrightarrow{MA_1}$$ ngược hướng, suy ra: $$\frac{MA_1}{MA} = -\frac{\overline{MA_1}}{\overline{MA}} = \frac{\alpha}{\beta + \gamma}$$.

Vậy $$\frac{MA_1}{AA_1} = \frac{MA_1}{MA + MA_1} = \frac{\alpha}{\alpha + \beta + \gamma}$$.

**Bổ đề 2.** *Cho điểm $$M$$ nằm trong tam giác $$ABC$$. $$A_1, B_1, C_1$$ theo thứ tự là giao điểm của $$AM, BM, CM$$ và $$BC, CA, AB$$. Giả sử $$\alpha, \beta, \gamma$$ là các số thực dương sao cho $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0}$$. Khi đó:*

$$\frac{S_{A_1 B_1 C_1}}{S_{ABC}} = \frac{2\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma)}.$$

*Chứng minh* (h.1). Theo bổ đề 1, ta có:

$$\begin{aligned}
\frac{S_{A_1 B_1 C_1}}{S_{ABC}} &= \sum_{\text{cyc}} \frac{S_{MB_1 C_1}}{S_{ABC}} = \sum_{\text{cyc}} \frac{MA_1}{AA_1} \cdot \frac{S_{MB_1 C_1}}{S_{MBC}} \\
&= \sum_{\text{cyc}} \frac{MA_1}{AA_1} \cdot \frac{MB_1 \cdot MC_1}{MB \cdot MC} = \sum_{\text{cyc}} \frac{MA_1}{AA_1} \cdot \frac{MB_1}{MB} \cdot \frac{MC_1}{MC} \\
&= \sum_{\text{cyc}} \frac{\alpha}{\alpha + \beta + \gamma} \cdot \frac{\beta}{\gamma + \alpha} \cdot \frac{\gamma}{\alpha + \beta} = \frac{\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\sum_{\text{cyc}} \alpha} \sum_{\text{cyc}} \frac{1}{(\gamma + \alpha)(\alpha + \beta)} \\
&= \frac{\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\sum_{\text{cyc}} \alpha} \cdot \frac{2\displaystyle\sum_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma)} = \frac{2\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma)}.
\end{aligned}$$

*Trở lại giải bài toán 1* (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art05-fig01.svg' | relative_url }}" alt="Hình 1 — Bài toán 1: Điểm M trong tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Vì $$M$$ nằm trong tam giác $$ABC$$ nên tồn tại các số $$\alpha, \beta, \gamma > 0$$ sao cho $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0}$$.

Từ đó, theo bổ đề 2 và áp dụng bất đẳng thức Cauchy cho hai số ta có:

$$\frac{S_{A_1 B_1 C_1}}{S_{ABC}} = \frac{2\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma)} \le \frac{2\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} 2\sqrt{\beta\gamma}} = \frac{1}{4}.$$

Vậy $$S_{A_1 B_1 C_1} \le \frac{1}{4} S_{ABC}$$. Đẳng thức xảy ra khi $$\alpha = \beta = \gamma \Leftrightarrow M$$ là trọng tâm tam giác $$ABC$$.

Bài toán 1 được mở rộng như sau.

**Bài toán 2.** *Điểm $$M$$ nằm trong tam giác $$ABC$$. $$A_1, B_1, C_1$$ theo thứ tự là giao điểm của $$AM, BM, CM$$ và $$BC, CA, AB$$. $$A_2, B_2, C_2$$ theo thứ tự là giao điểm của $$AM, BM, CM$$ và $$B_1 C_1, C_1 A_1, A_1 B_1$$. Chứng minh rằng $$S_{A_1 B_1 C_1}^2 \le S_{ABC} \cdot S_{A_2 B_2 C_2}$$.*

**Lời giải.** Ta cần có một bổ đề.

**Bổ đề 3.** *Với $$\forall x, y, z > 0$$, ta có:*

$$\prod_{\text{cyc}} x \left(\sum_{\text{cyc}} x\right)^3 \le \frac{27}{64} \prod_{\text{cyc}} (y + z)^2.$$

*Chứng minh.* Đặt $$a = \frac{y + z}{2}; \; b = \frac{z + x}{2}; \; c = \frac{x + y}{2}$$. Dễ thấy $$a, b, c$$ là độ dài ba cạnh của một tam giác. Kí hiệu tam giác đó là $$ABC$$ ($$BC = a, CA = b, AB = c$$). Gọi $$S, R$$ theo thứ tự là diện tích, bán kính đường tròn ngoại tiếp tam giác $$ABC$$. Theo công thức Heron, chú ý rằng $$\sum_{\text{cyc}} \sin A \le \frac{3\sqrt{3}}{2}$$, ta có:

$$\begin{aligned}
\prod_{\text{cyc}} x \left(\sum_{\text{cyc}} x\right)^3 &= \prod_{\text{cyc}} (b + c - a) \left(\sum_{\text{cyc}} a\right)^3 = \left[\sum_{\text{cyc}} a \prod_{\text{cyc}} (b + c - a)\right] \left(\sum_{\text{cyc}} a\right)^2 \\
&= 16S^2 \left(\sum_{\text{cyc}} a\right)^2 = 16\left(\frac{\displaystyle\prod_{\text{cyc}} a}{4R}\right)^2 \left(\sum_{\text{cyc}} a\right)^2 \\
&= 4\left(\prod_{\text{cyc}} a\right)^2 \left(\sum_{\text{cyc}} \frac{a}{2R}\right)^2 = \frac{1}{16}\prod_{\text{cyc}} (y + z)^2 \left(\sum_{\text{cyc}} \sin A\right)^2 \\
&\le \frac{1}{16}\prod_{\text{cyc}} (y + z)^2 \left(\frac{3\sqrt{3}}{2}\right)^2 = \frac{27}{64}\prod_{\text{cyc}} (y + z)^2.
\end{aligned}$$

Vậy $$\prod_{\text{cyc}} x \left(\sum_{\text{cyc}} x\right)^3 \le \frac{27}{64}\prod_{\text{cyc}} (y + z)^2$$. Đẳng thức xảy ra khi $$x = y = z$$.

*Trở lại giải bài toán 2* (h.2). Vì $$M$$ nằm trong tam giác $$ABC$$ nên tồn tại các số $$\alpha, \beta, \gamma > 0$$ sao cho $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0}$$.

Qua các phép chiếu vectơ phương $$(BC), (CA), (AB)$$ theo thứ tự xuống các đường thẳng $$MA, MB, MC$$, ta có:

$$\begin{cases}
\alpha\overrightarrow{MA} + (\beta + \gamma)\overrightarrow{MA_1} = \vec{0} \\
\beta\overrightarrow{MB} + (\gamma + \alpha)\overrightarrow{MB_1} = \vec{0} \\
\gamma\overrightarrow{MC} + (\alpha + \beta)\overrightarrow{MC_1} = \vec{0}.
\end{cases}$$

Cộng theo vế ba đẳng thức trên, chú ý rằng $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0}$$, ta có:

$$(\beta + \gamma)\overrightarrow{MA_1} + (\gamma + \alpha)\overrightarrow{MB_1} + (\alpha + \beta)\overrightarrow{MC_1} = \vec{0}.$$

Từ đó, chú ý rằng $$\beta + \gamma, \gamma + \alpha, \alpha + \beta > 0$$, suy ra $$M$$ nằm trong tam giác $$A_1 B_1 C_1$$.

Lần lượt áp dụng bổ đề 2 cho các tam giác $$ABC, A_1 B_1 C_1$$ và điểm $$M$$, áp dụng bất đẳng thức Cauchy cho ba số $$2\alpha + \beta + \gamma, 2\beta + \gamma + \alpha, 2\gamma + \alpha + \beta$$ và theo bổ đề 3, ta có:

$$\begin{aligned}
\frac{S_{A_1 B_1 C_1}^2}{S_{ABC} \cdot S_{A_2 B_2 C_2}} &= \frac{S_{A_1 B_1 C_1}}{S_{ABC}} \cdot \frac{S_{A_1 B_1 C_1}}{S_{A_2 B_2 C_2}} = \frac{2\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma)} \cdot \frac{\displaystyle\prod_{\text{cyc}} (2\alpha + \beta + \gamma)}{2\displaystyle\prod_{\text{cyc}} (\beta + \gamma)} \\
&= \frac{\displaystyle\prod_{\text{cyc}} \alpha \cdot \prod_{\text{cyc}} (2\alpha + \beta + \gamma)}{\left[\displaystyle\prod_{\text{cyc}} (\beta + \gamma)\right]^2} \le \left(\frac{4}{3}\right)^3 \cdot \frac{\displaystyle\prod_{\text{cyc}} \alpha \cdot \left(\sum_{\text{cyc}} \alpha\right)^3}{\left[\displaystyle\prod_{\text{cyc}} (\beta + \gamma)\right]^2} \\
&= \frac{64}{27} \cdot \frac{\displaystyle\prod_{\text{cyc}} \alpha \cdot \left(\sum_{\text{cyc}} \alpha\right)^3}{\left[\displaystyle\prod_{\text{cyc}} (\beta + \gamma)\right]^2} \le 1.
\end{aligned}$$

Do đó $$S_{A_1 B_1 C_1}^2 \le S_{ABC} \cdot S_{A_2 B_2 C_2}$$.

Đẳng thức xảy ra khi $$\begin{cases} \alpha = \beta = \gamma \\ \beta + \gamma = \gamma + \alpha = \alpha + \beta \end{cases} \Leftrightarrow \alpha = \beta = \gamma \Leftrightarrow M$$ là trọng tâm tam giác $$ABC$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art05-fig02.svg' | relative_url }}" alt="Hình 2 — Bài toán 2: Tam giác A1B1C1 và A2B2C2">
  <figcaption>Hình 2</figcaption>
</figure>

Một cách tự nhiên, bài toán 1 được mở rộng thành bài toán cho tứ diện.

**Bài toán 3.** *Điểm $$M$$ nằm trong tứ diện $$ABCD$$. $$A_1, B_1, C_1, D_1$$ theo thứ tự là giao điểm của $$AM, BM, CM, DM$$ và các mặt phẳng $$(BCD), (CAD), (DAB), (ABC)$$. Chứng minh rằng*

$$V_{A_1 B_1 C_1 D_1} \le \frac{1}{27} V_{ABCD}.$$

**Lời giải.** Ta cần có hai bổ đề.

**Bổ đề 4.** *Cho điểm $$M$$ nằm trong tứ diện $$ABCD$$ và $$\alpha, \beta, \gamma, \delta$$ là các số thực dương sao cho $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}$$. Nếu $$A_1$$ là giao điểm của $$AM$$ và mặt phẳng $$(BCD)$$ thì*

$$\frac{MA_1}{AA_1} = \frac{\alpha}{\alpha + \beta + \gamma + \delta}.$$

*Chứng minh* (h.3). Vì $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}$$ nên qua phép chiếu vectơ phương $$(BCD)$$ xuống đường thẳng $$AA_1$$, ta có:

$$\vec{0} = \alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \alpha\overrightarrow{MA} + (\beta + \gamma + \delta)\overrightarrow{MA_1}.$$

Từ đó, chú ý rằng các vectơ $$\overrightarrow{MA}, \overrightarrow{MA_1}$$ ngược hướng, suy ra: $$\frac{MA_1}{MA} = -\frac{\overline{MA_1}}{\overline{MA}} = \frac{\alpha}{\beta + \gamma + \delta}$$.

Vậy $$\frac{MA_1}{AA_1} = \frac{MA_1}{MA + MA_1} = \frac{\alpha}{\alpha + \beta + \gamma + \delta}$$.

**Bổ đề 5.** *Điểm $$M$$ nằm trong tứ diện $$ABCD$$. $$A_1, B_1, C_1, D_1$$ theo thứ tự là giao điểm của $$AM, BM, CM, DM$$ và các mặt phẳng $$(BCD), (CAD), (DAB), (ABC)$$. Giả sử $$\alpha, \beta, \gamma, \delta$$ là các số thực dương sao cho $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}$$. Khi đó:*

$$\frac{V_{A_1 B_1 C_1 D_1}}{V_{ABCD}} = \frac{3\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)}.$$

*Chứng minh* (h.3). Theo bổ đề 4, ta có:

$$\begin{aligned}
\frac{V_{A_1 B_1 C_1 D_1}}{V_{ABCD}} &= \sum_{\text{cyc}} \frac{V_{MB_1 C_1 D_1}}{V_{ABCD}} = \sum_{\text{cyc}} \frac{MA_1}{AA_1} \cdot \frac{V_{MB_1 C_1 D_1}}{V_{MBCD}} \\
&= \sum_{\text{cyc}} \frac{MA_1}{AA_1} \cdot \frac{MB_1}{MB} \cdot \frac{MC_1}{MC} \cdot \frac{MD_1}{MD} \\
&= \sum_{\text{cyc}} \frac{\alpha}{\alpha + \beta + \gamma + \delta} \cdot \frac{\beta}{\gamma + \delta + \alpha} \cdot \frac{\gamma}{\delta + \alpha + \beta} \cdot \frac{\delta}{\alpha + \beta + \gamma} \\
&= \frac{\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\sum_{\text{cyc}} \alpha} \sum_{\text{cyc}} \frac{1}{(\gamma + \delta + \alpha)(\delta + \alpha + \beta)(\alpha + \beta + \gamma)} \\
&= \frac{\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\sum_{\text{cyc}} \alpha} \cdot \frac{3\displaystyle\sum_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)} = \frac{3\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)}.
\end{aligned}$$

*Trở lại giải bài toán 3.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art05-fig03.svg' | relative_url }}" alt="Hình 3 — Bài toán 3: Tứ diện ABCD và điểm M bên trong">
  <figcaption>Hình 3</figcaption>
</figure>

Vì $$M$$ nằm trong tứ diện $$ABCD$$ nên tồn tại các số $$\alpha, \beta, \gamma, \delta > 0$$ sao cho $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}$$.

Từ đó, theo bổ đề 5 và áp dụng bất đẳng thức Cauchy cho ba số suy ra:

$$\frac{V_{A_1 B_1 C_1 D_1}}{V_{ABCD}} = \frac{3\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)} \le \frac{3\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} 3\sqrt[3]{\beta\gamma\delta}} = \frac{1}{27}.$$

Do đó $$V_{A_1 B_1 C_1 D_1} \le \frac{1}{27} V_{ABCD}$$. Đẳng thức xảy ra $$\Leftrightarrow \alpha = \beta = \gamma = \delta \Leftrightarrow M$$ là trọng tâm của tứ diện $$ABCD$$.

Một cách tự nhiên, bài toán 2 được mở rộng thành bài toán cho tứ diện.

**Bài toán 4.** *Điểm $$M$$ nằm trong tứ diện $$ABCD$$. $$A_1, B_1, C_1, D_1$$ theo thứ tự là giao điểm của $$AM, BM, CM, DM$$ và các mặt phẳng $$(BCD), (CAD), (DAB), (ABC)$$. $$A_2, B_2, C_2, D_2$$ theo thứ tự là giao điểm của $$AM, BM, CM, DM$$ và các mặt phẳng $$(B_1 C_1 D_1), (C_1 A_1 D_1), (D_1 A_1 B_1), (A_1 B_1 C_1)$$. Chứng minh rằng:*

$$V_{A_1 B_1 C_1 D_1}^2 \le V_{ABCD} \cdot V_{A_2 B_2 C_2 D_2}.$$

**Lời giải** (h.4). Vì $$M$$ nằm trong tứ diện $$ABCD$$ nên tồn tại các số $$\alpha, \beta, \gamma, \delta > 0$$ sao cho:

$$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}.$$

Qua các phép chiếu vectơ phương $$(BCD), (CDA), (DAB), (ABC)$$ theo thứ tự xuống các đường thẳng $$MA, MB, MC, MD$$, ta có:

$$\begin{cases}
\alpha\overrightarrow{MA} + (\beta + \gamma + \delta)\overrightarrow{MA_1} = \vec{0} \\
\beta\overrightarrow{MB} + (\gamma + \delta + \alpha)\overrightarrow{MB_1} = \vec{0} \\
\gamma\overrightarrow{MC} + (\delta + \alpha + \beta)\overrightarrow{MC_1} = \vec{0} \\
\delta\overrightarrow{MD} + (\alpha + \beta + \gamma)\overrightarrow{MD_1} = \vec{0}.
\end{cases}$$

Cộng theo vế bốn đẳng thức trên và chú ý rằng $$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}$$, ta có:

$$(\beta + \gamma + \delta)\overrightarrow{MA_1} + (\gamma + \delta + \alpha)\overrightarrow{MB_1} + (\delta + \alpha + \beta)\overrightarrow{MC_1} + (\alpha + \beta + \gamma)\overrightarrow{MD_1} = \vec{0}.$$

Từ đó, chú ý rằng $$\beta + \gamma + \delta, \gamma + \delta + \alpha, \delta + \alpha + \beta, \alpha + \beta + \gamma$$ dương, suy ra $$M$$ nằm trong tứ diện $$A_1 B_1 C_1 D_1$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art05-fig04.svg' | relative_url }}" alt="Hình 4 — Bài toán 4: Tứ diện ABCD, A1B1C1D1 và A2B2C2D2">
  <figcaption>Hình 4</figcaption>
</figure>

Vậy, áp dụng bổ đề 5 cho các tứ diện $$ABCD, A_1 B_1 C_1 D_1$$ và điểm $$M$$, ta có:

$$\begin{aligned}
\frac{V_{A_1 B_1 C_1 D_1}^2}{V_{ABCD} \cdot V_{A_2 B_2 C_2 D_2}} &= \frac{V_{A_1 B_1 C_1 D_1}}{V_{ABCD}} \cdot \frac{V_{A_1 B_1 C_1 D_1}}{V_{A_2 B_2 C_2 D_2}} \\
&= \frac{3\displaystyle\prod_{\text{cyc}} \alpha}{\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)} \cdot \frac{\displaystyle\prod_{\text{cyc}} (3\alpha + 2\beta + 2\gamma + 2\delta)}{3\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)} \\
&= \frac{\displaystyle\prod_{\text{cyc}} \alpha \cdot \prod_{\text{cyc}} (3\alpha + 2\beta + 2\gamma + 2\delta)}{\left[\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)\right]^2}. \quad (1)
\end{aligned}$$

Áp dụng bổ đề 3 cho ba số $$x = \frac{\alpha}{2} + \beta; \; y = \frac{\alpha}{2} + \gamma; \; z = \frac{\alpha}{2} + \delta$$ và theo bất đẳng thức Cauchy cho ba số ta có:

$$\begin{aligned}
\frac{27}{64}[(\alpha + \gamma + \delta)(\alpha + \delta + \beta)(\alpha + \beta + \gamma)]^2 &\ge \left(\frac{\alpha}{2} + \beta\right)\left(\frac{\alpha}{2} + \gamma\right)\left(\frac{\alpha}{2} + \delta\right)\left(\frac{3\alpha + 2\beta + 2\gamma + 2\delta}{2}\right)^3 \\
&= \left(\frac{\alpha}{2} + \frac{\beta}{2} + \frac{\beta}{2}\right)\left(\frac{\alpha}{2} + \frac{\gamma}{2} + \frac{\gamma}{2}\right)\left(\frac{\alpha}{2} + \frac{\delta}{2} + \frac{\delta}{2}\right)\left(\frac{3\alpha + 2\beta + 2\gamma + 2\delta}{2}\right)^3 \\
&\ge \frac{3}{2}\sqrt[3]{\alpha\beta^2} \cdot \frac{3}{2}\sqrt[3]{\alpha\gamma^2} \cdot \frac{3}{2}\sqrt[3]{\alpha\delta^2}\left(\frac{3\alpha + 2\beta + 2\gamma + 2\delta}{2}\right)^3 \\
&= \frac{27}{8}\sqrt[3]{\alpha^3 \beta^2 \gamma^2 \delta^2}\left(\frac{3\alpha + 2\beta + 2\gamma + 2\delta}{2}\right)^3
\end{aligned}$$

$$\Rightarrow [(\alpha + \gamma + \delta)(\alpha + \delta + \beta)(\alpha + \beta + \gamma)]^2 \ge \sqrt[3]{\alpha^3 \beta^2 \gamma^2 \delta^2}(3\alpha + 2\beta + 2\gamma + 2\delta)^3.$$

Tương tự, ta có:

$$[(\beta + \delta + \alpha)(\beta + \alpha + \gamma)(\beta + \gamma + \delta)]^2 \ge \sqrt[3]{\beta^3 \gamma^2 \delta^2 \alpha^2}(3\beta + 2\gamma + 2\delta + 2\alpha)^3;$$

$$[(\gamma + \alpha + \beta)(\gamma + \beta + \delta)(\gamma + \delta + \alpha)]^2 \ge \sqrt[3]{\gamma^3 \alpha^2 \beta^2 \delta^2}(3\gamma + 2\alpha + 2\beta + 2\delta)^3;$$

$$[(\delta + \beta + \gamma)(\delta + \gamma + \alpha)(\delta + \alpha + \beta)]^2 \ge \sqrt[3]{\delta^3 \alpha^2 \gamma^2 \beta^2}(3\delta + 2\alpha + 2\beta + 2\gamma)^3.$$

Nhân theo vế của bốn bất đẳng thức trên, ta được:

$$\left[\prod_{\text{cyc}} \alpha \prod_{\text{cyc}} (3\alpha + 2\beta + 2\gamma + 2\delta)\right]^3 \le \left[\prod_{\text{cyc}} (\beta + \gamma + \delta)\right]^6.$$

Do đó

$$\frac{\displaystyle\prod_{\text{cyc}} \alpha \prod_{\text{cyc}} (3\alpha + 2\beta + 2\gamma + 2\delta)}{\left[\displaystyle\prod_{\text{cyc}} (\beta + \gamma + \delta)\right]^2} \le 1. \quad (2)$$

Từ (1) và (2) suy ra: $$V_{A_1 B_1 C_1 D_1}^2 \le V_{ABCD} \cdot V_{A_2 B_2 C_2 D_2}$$.

Đẳng thức xảy ra khi

$$\begin{cases} \alpha = \beta = \gamma = \delta \\ \beta + \gamma + \delta = \gamma + \delta + \alpha = \delta + \alpha + \beta = \alpha + \beta + \gamma \end{cases} \Leftrightarrow \alpha = \beta = \gamma = \delta \Leftrightarrow M \text{ là trọng tâm của tứ diện } ABCD.$$

**Lời cảm ơn.** Các tác giả chân thành cảm ơn TS. *Nguyễn Minh Hà* đã tận tình giúp đỡ để các tác giả hoàn thành bài báo này.
