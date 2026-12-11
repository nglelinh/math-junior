---
layout: thtt_article
title: "Vận dụng điều kiện đồng phẳng của bốn điểm để giải bài toán hình không gian"
slug: "04-van-dung-dieu-kien-dong-phang-bon-diem-hinh-khong-gian"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Chử Xuân Dũng (Hà Nội)"
issue: 242
month: "08"
year: 1997
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/242/04-van-dung-dieu-kien-dong-phang-bon-diem-hinh-khong-gian/
---

Vận dụng vectơ để giải quyết một bài toán hình học không gian là một vấn đề không đơn giản với học sinh lớp 12 PTTH. Để làm tốt các bài tập loại này thì học sinh phải biết chuyển những yếu tố hình học sang một dạng ngôn ngữ của vectơ. Trong bài viết nhỏ này tôi chỉ xin đưa ra một vấn đề: *"Vận dụng điều kiện đồng phẳng của bốn điểm để giải một bài toán hình không gian."*

Để chuẩn bị, chúng ta cùng nhau nhắc lại các vấn đề lý thuyết sau:

- **a)** Một bộ gồm $3$ vectơ khác vectơ không, không đồng phẳng gọi là một cơ sở của không gian.
- **b)** Một vectơ $\vec{x}$ bất kì của không gian luôn biểu diễn được một cách duy nhất qua $1$ cơ sở là $\{\vec{a}, \vec{b}, \vec{c}\}$:
  $$\vec{x} = m\vec{a} + n\vec{b} + p\vec{c}, \quad \text{bộ } (m; n; p) \text{ là duy nhất.}$$
- **c)** Với $\{\vec{a}, \vec{b}, \vec{c}\}$ là một cơ sở của không gian, ta có:
  $$m\vec{a} + n\vec{b} + p\vec{c} = \vec{0} \Leftrightarrow m = n = p = 0.$$
- **d)** Cho $4$ điểm $A, B, C, D$ trong không gian. Bốn điểm này là đồng phẳng $\Leftrightarrow$
  $$\overrightarrow{DA} = \alpha\overrightarrow{DB} + \beta\overrightarrow{DC} \Leftrightarrow \overrightarrow{OA} - \overrightarrow{OD} = \alpha(\overrightarrow{OB} - \overrightarrow{OD}) + \beta(\overrightarrow{OC} - \overrightarrow{OD})$$
  $$\Leftrightarrow \overrightarrow{OA} = \alpha\overrightarrow{OB} + \beta\overrightarrow{OC} + (1 - \alpha - \beta)\overrightarrow{OD}$$
  $$\Leftrightarrow \overrightarrow{OA} = \alpha\overrightarrow{OB} + \beta\overrightarrow{OC} + \gamma\overrightarrow{OD} \quad (\text{với } O \text{ bất kì và } \alpha + \beta + \gamma = 1).$$
- **e)** Tùy thuộc yêu cầu của bài toán chúng ta phải biết chuyển những yêu cầu đó sang ngôn ngữ vectơ; biết cách chọn $1$ cơ sở hợp lí, biết cách biểu diễn một vectơ qua $1$ cơ sở.

Sau đây là một số ví dụ minh họa (lấy trong Bộ đề thi trước đây):

### Ví dụ 1

Cho chóp tứ giác $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $B', D'$ là điểm chính giữa các cạnh $SB, SD$. Mặt phẳng $(AB'D')$ cắt $SC$ tại $C'$. Chứng minh rằng:
$$SC = 3SC'.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-04-dong-phang-1.svg' | relative_url }}" alt="Hình 1 — Hình chóp S.ABCD và mặt phẳng (AB'D') cắt SC tại C'">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Chọn cơ sở $\{\vec{a}, \vec{b}, \vec{c}\}$ với $\vec{a} = \overrightarrow{SA}$, $\vec{b} = \overrightarrow{SB}$, $\vec{c} = \overrightarrow{SD}$ (H.1).

Đặt $\dfrac{SC'}{SC} = m$. Ta cần chứng minh $m = \dfrac{1}{3}$.

Ta có: $\overrightarrow{SB'} = \dfrac{1}{2}\vec{b}$; $\overrightarrow{SD'} = \dfrac{1}{2}\vec{c}$;
$$\overrightarrow{SC'} = m\overrightarrow{SC} = m(\overrightarrow{SB} + \overrightarrow{BC}) = m(\vec{b} - \vec{a} + \vec{c}).$$
Theo giả thiết $A, B', C', D'$ đồng phẳng $\Leftrightarrow \exists (\alpha, \beta, \gamma)$ với $\alpha + \beta + \gamma = 1$ thỏa mãn:
$$\overrightarrow{SC'} = \alpha\overrightarrow{SA} + \beta\overrightarrow{SB'} + \gamma\overrightarrow{SD'}$$
$$\Leftrightarrow -m\vec{a} + m\vec{b} + m\vec{c} = \alpha\vec{a} + \frac{\beta}{2}\vec{b} + \frac{\gamma}{2}\vec{c}$$
$$\Leftrightarrow \begin{cases} \alpha = -m \\ \dfrac{\beta}{2} = m \\ \dfrac{\gamma}{2} = m \end{cases} \Leftrightarrow \begin{cases} \alpha = -m \\ \beta = 2m \\ \gamma = 2m. \end{cases}$$
Suy ra $-m + 2m + 2m = 1$ (vì $\alpha + \beta + \gamma = 1$) $\Rightarrow m = \dfrac{1}{3}$ (đpcm).

### Ví dụ 2

Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $K$ là điểm chính giữa của cạnh $SC$. Mặt phẳng qua $AK$ cắt các cạnh $SB, SD$ lần lượt tại $M$ và $N$. Chứng minh rằng:
$$\frac{SB}{SM} + \frac{SD}{SN} = 3.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-04-dong-phang-2.svg' | relative_url }}" alt="Hình 2 — Hình chóp S.ABCD, trung điểm K của SC và mặt phẳng (AKMN)">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** (H.2) Chọn cơ sở $\{\vec{a}, \vec{b}, \vec{c}\}$ với $\overrightarrow{SA} = \vec{a}$, $\overrightarrow{SB} = \vec{b}$ và $\overrightarrow{SD} = \vec{c}$.

Đặt $\dfrac{SB}{SM} = m$; $\dfrac{SD}{SN} = n$. Ta cần chứng minh $m + n = 3$.

Ta có: $\overrightarrow{SM} = \dfrac{1}{m}\overrightarrow{SB} = \dfrac{1}{m}\vec{b}$; $\overrightarrow{SN} = \dfrac{1}{n}\overrightarrow{SD} = \dfrac{1}{n}\vec{c}$;
$$\overrightarrow{SK} = \frac{1}{2}\overrightarrow{SC} = \frac{1}{2}(\overrightarrow{SD} + \overrightarrow{DC}) = \frac{1}{2}(\vec{c} + \vec{b} - \vec{a}).$$
Theo giả thiết có $A, M, K, N$ đồng phẳng $\Leftrightarrow \exists (\alpha, \beta, \gamma)$ với $\alpha + \beta + \gamma = 1$ thỏa mãn:
$$\overrightarrow{SK} = \alpha\overrightarrow{SA} + \beta\overrightarrow{SM} + \gamma\overrightarrow{SN} \Leftrightarrow -\frac{1}{2}\vec{a} + \frac{1}{2}\vec{b} + \frac{1}{2}\vec{c} = \alpha\vec{a} + \frac{\beta}{m}\vec{b} + \frac{\gamma}{n}\vec{c}$$
$$\Leftrightarrow \begin{cases} \alpha = -\dfrac{1}{2} \\ \dfrac{\beta}{m} = \dfrac{1}{2} \\ \dfrac{\gamma}{n} = \dfrac{1}{2} \end{cases} \Leftrightarrow \begin{cases} \alpha = -\dfrac{1}{2} \\ \beta = \dfrac{m}{2} \\ \gamma = \dfrac{n}{2}. \end{cases}$$
Vì $\alpha + \beta + \gamma = 1 \Rightarrow \dfrac{m}{2} + \dfrac{n}{2} = \dfrac{3}{2} \Leftrightarrow m + n = 3$ (đpcm).

### Ví dụ 3

Hình chóp $S.ABCD$ có đáy $ABCD$ là một hình bình hành. Một mặt phẳng $(P)$ cắt $SA, SB, SC, SD$ theo thứ tự tại $K, L, M, N$. Chứng minh rằng:
$$\frac{SA}{SK} + \frac{SC}{SM} = \frac{SB}{SL} + \frac{SD}{SN}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-04-dong-phang-3.svg' | relative_url }}" alt="Hình 3 — Hình chóp S.ABCD và thiết diện KLMN">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (H.3) Chọn cơ sở $\{\vec{a}, \vec{b}, \vec{c}\}$ với $\vec{a} = \overrightarrow{SA}$, $\vec{b} = \overrightarrow{SB}$, $\vec{c} = \overrightarrow{SD}$.

Đặt $\dfrac{SA}{SK} = x$; $\dfrac{SC}{SM} = y$; $\dfrac{SB}{SL} = m$; $\dfrac{SD}{SN} = n$. Ta cần chứng minh $x + y = m + n$.

Thật vậy, ta có: $\overrightarrow{SK} = \dfrac{1}{x}\vec{a}$; $\overrightarrow{SL} = \dfrac{1}{m}\vec{b}$; $\overrightarrow{SN} = \dfrac{1}{n}\vec{c}$;
$$\overrightarrow{SM} = \frac{1}{y}\overrightarrow{SC} = \frac{1}{y}(-\vec{a} + \vec{b} + \vec{c}).$$
Theo giả thiết thì $K, L, M, N$ đồng phẳng $\Leftrightarrow \exists (\alpha, \beta, \gamma)$ với $\alpha + \beta + \gamma = 1$ và thỏa mãn:
$$\overrightarrow{SM} = \alpha\overrightarrow{SK} + \beta\overrightarrow{SL} + \gamma\overrightarrow{SN} \Leftrightarrow -\frac{1}{y}\vec{a} + \frac{1}{y}\vec{b} + \frac{1}{y}\vec{c} = \frac{\alpha}{x}\vec{a} + \frac{\beta}{m}\vec{b} + \frac{\gamma}{n}\vec{c}$$
$$\Leftrightarrow \begin{cases} \dfrac{\alpha}{x} = -\dfrac{1}{y} \\ \dfrac{\beta}{m} = \dfrac{1}{y} \\ \dfrac{\gamma}{n} = \dfrac{1}{y} \end{cases} \Leftrightarrow \begin{cases} \alpha = -\dfrac{x}{y} \\ \beta = \dfrac{m}{y} \\ \gamma = \dfrac{n}{y}. \end{cases}$$
Vì $\alpha + \beta + \gamma = 1 \Rightarrow -\dfrac{x}{y} + \dfrac{m}{y} + \dfrac{n}{y} = 1 \Leftrightarrow -x + m + n = y \Leftrightarrow x + y = m + n$ (đpcm).

### Ví dụ 4

Cho hình chóp $S.ABC$; $G$ là trọng tâm tam giác $ABC$. Một mặt phẳng $(P)$ cắt $SA, SB, SC, SG$ theo thứ tự tại $A', B', C', G'$. Chứng minh rằng:
$$\frac{SA}{SA'} + \frac{SB}{SB'} + \frac{SC}{SC'} = 3\frac{SG}{SG'}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-04-dong-phang-4.svg' | relative_url }}" alt="Hình 4 — Hình chóp S.ABC, trọng tâm G và mặt phẳng (P) cắt SA, SB, SC, SG tại A', B', C', G'">
  <figcaption>Hình 4</figcaption>
</figure>

**Giải.** (H.4) Chọn một cơ sở $\{\vec{a}, \vec{b}, \vec{c}\}$ với $\vec{a} = \overrightarrow{SA}$, $\vec{b} = \overrightarrow{SB}$, $\vec{c} = \overrightarrow{SC}$.

Đặt $\dfrac{SA}{SA'} = x$; $\dfrac{SB}{SB'} = y$; $\dfrac{SC}{SC'} = z$; $\dfrac{SG}{SG'} = m$. Ta cần phải chứng minh $x + y + z = 3m$.

Ta có: $\overrightarrow{SA'} = \dfrac{1}{x}\vec{a}$; $\overrightarrow{SB'} = \dfrac{1}{y}\vec{b}$; $\overrightarrow{SC'} = \dfrac{1}{z}\vec{c}$;
$$\overrightarrow{SG'} = \frac{1}{m}\overrightarrow{SG} = \frac{1}{m}\left[\frac{1}{3}(\overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC})\right] = \frac{1}{3m}(\vec{a} + \vec{b} + \vec{c})$$
(vì $G$ là trọng tâm $\triangle ABC$ nên ta có $3\overrightarrow{SG} = \overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC}$).

Theo giả thiết thì ta có $A', B', C', G'$ đồng phẳng $\Leftrightarrow \exists (\alpha, \beta, \gamma)$ với $\alpha + \beta + \gamma = 1$ và $\overrightarrow{SG'} = \alpha\overrightarrow{SA'} + \beta\overrightarrow{SB'} + \gamma\overrightarrow{SC'}$:
$$\Leftrightarrow \frac{1}{3m}(\vec{a} + \vec{b} + \vec{c}) = \frac{\alpha}{x}\vec{a} + \frac{\beta}{y}\vec{b} + \frac{\gamma}{z}\vec{c} \Leftrightarrow \begin{cases} \dfrac{\alpha}{x} = \dfrac{1}{3m} \\ \dfrac{\beta}{y} = \dfrac{1}{3m} \\ \dfrac{\gamma}{z} = \dfrac{1}{3m} \end{cases} \Leftrightarrow \begin{cases} \alpha = \dfrac{x}{3m} \\ \beta = \dfrac{y}{3m} \\ \gamma = \dfrac{z}{3m}. \end{cases}$$
Vì $\alpha + \beta + \gamma = 1 \Rightarrow \dfrac{x}{3m} + \dfrac{y}{3m} + \dfrac{z}{3m} = 1 \Leftrightarrow x + y + z = 3m$ (đpcm).

### Nhận xét

- Trong $4$ ví dụ này chúng ta đã sử dụng một điều kiện đồng phẳng của $4$ điểm $A, B, C, D$ là:
  $A, B, C, D$ đồng phẳng $\Leftrightarrow \exists (\alpha, \beta, \gamma)$ với $\alpha + \beta + \gamma = 1$ và $\overrightarrow{OA} = \alpha\overrightarrow{OB} + \beta\overrightarrow{OC} + \gamma\overrightarrow{OD}$ ($O$ bất kì). Ở đây ta sử dụng điều kiện $\alpha + \beta + \gamma = 1$ rồi từ đó suy ra một điều cần chứng minh mà không cần chỉ rõ $\alpha, \beta, \gamma$ bằng bao nhiêu, các bạn hãy tự giải thích điều này!
- Phải chăng những bài toán này có cùng phương pháp giải chung. Xin đề nghị các bạn hãy tự rút ra phương pháp giải cho bài toán nhỏ này. Sau đây là một số bài tập đề nghị để các bạn áp dụng:

### Bài tập đề nghị

**Bài 1.** Cho hình tứ diện $ABCD$. Gọi $A', B', C', D'$ là các điểm lần lượt chia các đoạn thẳng $AB, BC, CD, DA$ theo tỉ số $k$, tức là:
$$\frac{\overrightarrow{A'A}}{\overrightarrow{A'B}} = \frac{\overrightarrow{B'B}}{\overrightarrow{B'C}} = \frac{\overrightarrow{C'C}}{\overrightarrow{C'D}} = \frac{\overrightarrow{D'D}}{\overrightarrow{D'A}} = k.$$
Với giá trị nào của $k$ thì $4$ điểm $A', B', C', D'$ là đồng phẳng?

**Bài 2.** Cho hình chóp tam giác $D.ABC$, $M$ là một điểm nằm trong tam giác $ABC$. Các đường thẳng qua $M$, song song với $AD, BD, CD$, theo thứ tự cắt các mặt $(BCD), (ACD), (ABD)$ tại $A', B', C'$. Chứng minh rằng tổng:
$$\frac{MA'}{AD} + \frac{MB'}{BD} + \frac{MC'}{CD}$$
không phụ thuộc vào vị trí của $M$ trong tam giác $ABC$. *(Gợi ý: Hãy chứng minh $\dfrac{MA'}{AD} + \dfrac{MB'}{BD} + \dfrac{MC'}{CD} = 1$.)*
