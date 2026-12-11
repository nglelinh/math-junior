---
layout: thtt_article
title: "Xung quanh một công thức tính thể tích của tứ diện"
slug: "06-xung-quanh-cong-thuc-tinh-the-tich-tu-dien"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trịnh Vinh Ngọc (Hà Tĩnh)"
issue: 229
month: "07"
year: 1996
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/229/06-xung-quanh-cong-thuc-tinh-the-tich-tu-dien/
---

Trong hình học không gian, các công thức quen thuộc để tính thể tích tứ diện gồm:
1. $V = \dfrac{1}{3}Bh$ ($B$ là diện tích đáy, $h$ là chiều cao);
2. $V = \dfrac{1}{6}AB\cdot CD\cdot MN\sin\alpha$ ($AB, CD$ là cặp cạnh đối, $MN$ là đoạn vuông góc chung, $\alpha$ là góc giữa $AB$ và $CD$);
3. $V = \dfrac{1}{3}S_{\text{tp}}\cdot r$ ($S_{\text{tp}}$ là diện tích toàn phần, $r$ là bán kính mặt cầu nội tiếp).

Bên cạnh đó, còn một công thức rất hiệu quả liên hệ thể tích tứ diện với diện tích hai mặt kề và góc nhị diện giữa chúng.

### Mệnh đề
Cho tứ diện $ABCD$. Đặt $AB = a$, gọi $S_1 = S_{ABC}$, $S_2 = S_{ABD}$ là diện tích hai mặt chung cạnh $AB$ và $\alpha$ là góc nhị diện giữa hai mặt phẳng $(ABC)$ và $(ABD)$. Khi đó:
$$V_{ABCD} = \frac{2S_1 S_2 \sin\alpha}{3a}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-06-menh-de.svg' | relative_url }}" alt="Hình vẽ chứng minh công thức thể tích tứ diện theo diện tích hai mặt kề">
  <figcaption>Minh họa chứng minh Mệnh đề $(1)$</figcaption>
</figure>

**Chứng minh.** Kẻ đường cao $CH \perp (ABD)$, kẻ $CI \perp AB$ và $DJ \perp AB$. Ta có $CH = CI\sin\alpha$, do đó:
$$\begin{aligned}
V_{ABCD} &= \frac{1}{3}S_{ABD}\cdot CH = \frac{1}{3}\left(\frac{1}{2}AB\cdot DJ\right)(CI\sin\alpha) \\
&= \frac{1}{6}AB \cdot \frac{2S_{ABD}}{AB}\cdot \frac{2S_{ABC}}{AB}\sin\alpha = \frac{2S_1 S_2 \sin\alpha}{3a}. \quad \text{(đpcm)}
\end{aligned}$$

### Một số bài toán áp dụng

#### Bài toán 1
Cho tứ diện $ABCD$ có hai mặt $(ABC)$ và $(ABD)$ có diện tích lần lượt là $p$ và $q$, góc nhị diện cạnh $AB$ bằng $\alpha$. Tính diện tích $S$ của thiết diện qua cạnh $AB$ và tâm $O$ của mặt cầu nội tiếp tứ diện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-06-bai-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Thiết diện qua cạnh AB và tâm mặt cầu nội tiếp O">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

**Lời giải.** Đặt $AB = a$. Theo $(1)$ ta có:
$$V_{ABCD} = \frac{2S_{ABC}\cdot S_{ABD}\sin\alpha}{3a} = \frac{2pq\sin\alpha}{3a}. \tag{*}$$

Vì mặt phẳng thiết diện đi qua tâm mặt cầu nội tiếp nên nó là mặt phẳng phân giác của góc nhị diện cạnh $AB$, chia tứ diện thành hai tứ diện nhỏ có góc nhị diện cạnh $AB$ đều bằng $\dfrac{\alpha}{2}$. Áp dụng $(1)$ cho từng phần rồi cộng lại:
$$V_{ABCD} = \frac{2pS\sin\frac{\alpha}{2}}{3a} + \frac{2qS\sin\frac{\alpha}{2}}{3a}. \tag{**}$$

So sánh $(*)$ và $(**)$, rút gọn $\dfrac{2}{3a}\sin\dfrac{\alpha}{2}$ (với $\sin\alpha = 2\sin\dfrac{\alpha}{2}\cos\dfrac{\alpha}{2}$):
$$2pq\cos\frac{\alpha}{2} = (p + q)S \implies S = \frac{2pq\cos\frac{\alpha}{2}}{p + q}.$$

#### Bài toán 2
Cho hình chóp tam giác đều $SABC$. Gọi $\alpha$ là góc giữa mặt bên và mặt đáy, $\beta$ là góc giữa hai mặt bên kề nhau. Xác định hệ thức liên hệ giữa $\alpha$ và $\beta$.
*(Câu 2 – Đề 104 – Bộ đề thi tuyển sinh đại học)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-06-bai-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 — Hình chóp tam giác đều SABC với các góc nhị diện alpha và beta">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

**Lời giải.** Áp dụng công thức $(1)$ cho hai cặp mặt chung cạnh $SA$ và chung cạnh $BC$:
$$\frac{2S_{SAB}\cdot S_{SAC}\sin\beta}{3SA} = \frac{2S_{SBC}\cdot S_{ABC}\sin\alpha}{3BC} \quad (= V_{SABC}).$$
Vì các mặt bên bằng nhau ($S_{SAB} = S_{SAC} = S_{SBC}$), rút gọn ta được:
$$\frac{S_{SAB}\sin\beta}{SA} = \frac{S_{ABC}\sin\alpha}{BC}.$$

Kẻ đường cao $BJ \perp SA$ trong $\triangle SAB$ và đường cao $AI \perp BC$ trong $\triangle ABC$, suy ra:
$$BJ\sin\beta = AI\sin\alpha. \tag{i}$$

Đặt $BC = x$. Trong $\triangle BJC$ cân tại $J$ với $\widehat{BJC} = \beta$, ta có $BJ = \dfrac{x}{2\sin\frac{\beta}{2}}$; còn trong tam giác đều đáy $AI = \dfrac{x\sqrt{3}}{2}$. Thay vào $(i)$:
$$\frac{x\sin\beta}{2\sin\frac{\beta}{2}} = \frac{x\sqrt{3}}{2}\sin\alpha \iff 2\cos\frac{\beta}{2} = \sqrt{3}\sin\alpha. \tag{ii}$$

Hệ thức $(ii)$ chính là mối liên hệ gọn nhất giữa $\alpha$ và $\beta$.

#### Bài toán 3
Cho tứ diện $SABC$ có $SA \perp (ABC)$, nhị diện cạnh $SB$ là nhị diện vuông, $SB = a\sqrt{2}$, $\widehat{BSC} = 45^\circ$, $\widehat{ASB} = \alpha$ $\left(0 < \alpha < \dfrac{\pi}{2}\right)$. Xác định $\alpha$ để nhị diện cạnh $SC$ bằng $60^\circ$.
*(Câu 3 – Đề 55 – Bộ đề thi tuyển sinh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-06-bai-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 — Tứ diện SABC với SA vuông góc (ABC)">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

**Lời giải.** Từ các giả thiết (với $BC \perp (SAB)$ nên $BC = a\sqrt{2}$, $SC = 2a$) ta tính được:
$$SA = a\sqrt{2}\cos\alpha, \qquad AB = a\sqrt{2}\sin\alpha, \qquad AC = a\sqrt{2(1 + \sin^2\alpha)},$$
$$V = \frac{1}{3}\cdot\frac{1}{2}SA\cdot AB\cdot BC = \frac{\sqrt{2}\,a^3\sin 2\alpha}{6},$$
$$S_{SBC} = a^2, \qquad S_{SAC} = a^2\cos\alpha\sqrt{1 + \sin^2\alpha}.$$

Áp dụng công thức $(1)$ theo cạnh $SC = 2a$ với góc nhị diện $60^\circ$:
$$\frac{\sqrt{2}\,a^3\sin 2\alpha}{6} = \frac{2a^2\left(a^2\cos\alpha\sqrt{1 + \sin^2\alpha}\right)\sin 60^\circ}{6a}.$$

Rút gọn hai vế (vì $\cos\alpha > 0$):
$$2\sqrt{2}\sin\alpha = \sqrt{3(1 + \sin^2\alpha)} \iff 8\sin^2\alpha = 3 + 3\sin^2\alpha \iff \sin^2\alpha = \frac{3}{5}.$$

Do $0 < \alpha < \dfrac{\pi}{2}$, suy ra $\sin\alpha = \sqrt{\dfrac{3}{5}} = \dfrac{\sqrt{15}}{5}$, hay $\alpha = \arcsin\dfrac{\sqrt{15}}{5}$.

#### Bài toán 4 (Định lí hàm số sin cho tứ diện)
Chứng minh rằng trong một tứ diện, tỉ số giữa tích hai cạnh đối và tích các sin của hai góc nhị diện tương ứng với cặp cạnh đối đó là không phụ thuộc vào việc chọn cặp cạnh đối.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-06-bai-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 — Định lí hàm số sin cho tứ diện ABCD">
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

**Lời giải.** Xét tứ diện $ABCD$ có $AB = a$, $CD = b$; góc nhị diện cạnh $AB, CD$ lần lượt là $\alpha, \beta$. Đặt $S_1 = S_{ABC}$, $S_2 = S_{ABD}$, $S_3 = S_{DAC}$, $S_4 = S_{DBC}$ và $V = V_{ABCD}$.

Theo công thức $(1)$:
$$V = \frac{2S_1 S_2 \sin\alpha}{3a} = \frac{2S_3 S_4 \sin\beta}{3b}.$$

Nhân vế theo vế hai đẳng thức này:
$$V^2 = \frac{4S_1 S_2 S_3 S_4 \sin\alpha\sin\beta}{9ab} \implies \frac{ab}{\sin\alpha\sin\beta} = \frac{4S_1 S_2 S_3 S_4}{9V^2}.$$

Vế phải đối xứng theo cả bốn mặt của tứ diện, nên hoàn toàn tương tự cho hai cặp cạnh đối còn lại, ta có điều phải chứng minh.

#### Bài toán 5
Giả sử $a, b$ là độ dài một cặp cạnh đối của tứ diện; $\alpha, \beta$ lần lượt là các góc nhị diện cạnh $a, b$. Chứng minh rằng đại lượng:
$$M = a^2 + b^2 + 2ab\cot\alpha\cot\beta$$
không phụ thuộc vào cách chọn cặp cạnh đối của tứ diện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/229/figures/fig-06-bai-5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5 — Tứ diện với đường cao SH và các góc nhị diện alpha, gamma, theta">
  <figcaption>Hình vẽ Bài toán 5</figcaption>
</figure>

**Lời giải.** Xét tứ diện $ABCD$ với $AB = a$, $CD = b$. Gọi $S_1, S_2$ là diện tích hai mặt chung cạnh $a$; $S_3, S_4$ là diện tích hai mặt chung cạnh $b$. Trên mặt đáy có diện tích $S_1$ (với ba cạnh $a, m, n$), gọi $\alpha, \gamma, \theta$ là các góc nhị diện tương ứng với ba cạnh $a, m, n$; gọi $H$ là chân đường cao độ dài $h_1$ hạ xuống mặt $S_1$.

Dùng diện tích đại số (vẫn đúng cả khi $H$ nằm ngoài tam giác đáy vì $\alpha, \gamma, \theta \in (0^\circ, 180^\circ)$):
$$S_1 = S_{AHB} + S_{BHC} + S_{CHA} = \frac{1}{2}(a h_1\cot\alpha + m h_1\cot\gamma + n h_1\cot\theta),$$
suy ra:
$$a h_1\cot\alpha + m h_1\cot\gamma + n h_1\cot\theta = 2S_1. \tag{*}$$

Thay $h_1 = \dfrac{3V}{S_1}$ vào $(*)$:
$$a\cot\alpha + m\cot\gamma + n\cot\theta = \frac{2S_1^2}{3V}. \tag{**}$$

Viết các đẳng thức tương tự $(**)$ cho $S_2, S_3, S_4$, rồi cộng hai đẳng thức ứng với $S_1, S_2$ và trừ đi hai đẳng thức ứng với $S_3, S_4$ (các cạnh còn lại $m, n, \dots$ triệt tiêu):
$$a\cot\alpha - b\cot\beta = \frac{S_1^2 + S_2^2 - S_3^2 - S_4^2}{3V}.$$

Bình phương hai vế:
$$a^2\cot^2\alpha + b^2\cot^2\beta - 2ab\cot\alpha\cot\beta = \frac{(S_1^2 + S_2^2 - S_3^2 - S_4^2)^2}{9V^2}.$$

Thay $\cot^2\alpha = \dfrac{1}{\sin^2\alpha} - 1$ và $\cot^2\beta = \dfrac{1}{\sin^2\beta} - 1$:
$$\frac{a^2}{\sin^2\alpha} + \frac{b^2}{\sin^2\beta} - (a^2 + b^2 + 2ab\cot\alpha\cot\beta) = \frac{(S_1^2 + S_2^2 - S_3^2 - S_4^2)^2}{9V^2}.$$

Mặt khác, từ công thức $(1)$ ta có $\dfrac{a^2}{\sin^2\alpha} = \dfrac{4S_1^2 S_2^2}{9V^2}$ và $\dfrac{b^2}{\sin^2\beta} = \dfrac{4S_3^2 S_4^2}{9V^2}$. Do đó:
$$M = a^2 + b^2 + 2ab\cot\alpha\cot\beta = \frac{4S_1^2 S_2^2 + 4S_3^2 S_4^2 - (S_1^2 + S_2^2 - S_3^2 - S_4^2)^2}{9V^2}.$$

Khai triển tử số, ta thấy:
$$4S_1^2 S_2^2 + 4S_3^2 S_4^2 - (S_1^2 + S_2^2 - S_3^2 - S_4^2)^2 = 2\sum_{1 \le i < j \le 4} S_i^2 S_j^2 - \sum_{i=1}^{4} S_i^4,$$
là biểu thức hoàn toàn đối xứng theo $S_1, S_2, S_3, S_4$. Vậy $M$ không phụ thuộc vào cách chọn cặp cạnh đối của tứ diện (đpcm).
