---
layout: thtt_article
title: "Tiếp tục khai thác những tính chất đẹp của đa giác đều"
slug: "08-tiep-tuc-khai-thac-nhung-tinh-chat-dep-cua-da-giac-deu"
section: "Học sinh tìm tòi"
author: "Nguyễn Tiến Thắng (Lớp 11A1, trường PTTH Chu Văn An, Hà Nội)"
issue: 224
month: "02"
year: 1996
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/224/08-tiep-tuc-khai-thac-nhung-tinh-chat-dep-cua-da-giac-deu/
---

Trong bài báo "Một tính chất đẹp của đa giác đều" trên tạp chí *Toán học và Tuổi trẻ* số 214, thầy Vũ Quốc Lương đã đưa ra một tính chất rất hay của đa giác đều. Tuy nhiên, cách chứng minh để dẫn đến kết quả còn hơi dài. Sau đây, tôi xin đưa ra một cách giải ngắn gọn và đơn giản hơn.

Xét đa giác đều $A_1 A_2 \dots A_n$ nội tiếp $(O; R)$. $M$ là điểm di động trên $(O; R')$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-10-da-giac-deu-1.svg' | relative_url }}" alt="Đa giác đều A1A2...An nội tiếp (O; R) với điểm M trên (O; R')">
  <figcaption>Hình 1 — Đa giác đều $A_1 A_2 \dots A_n$ nội tiếp $(O; R)$ và điểm $M$ trên $(O; R')$</figcaption>
</figure>

Ta có:
$$\sum_{i=1}^{n} MA_i^2 = \sum_{i=1}^{n} (\overrightarrow{MO} + \overrightarrow{OA_i})^2 = \sum_{i=1}^{n} (MO^2 + OA_i^2 + 2\overrightarrow{MO}\cdot\overrightarrow{OA_i}) = n(R^2 + R'^2) + 2\overrightarrow{MO}\cdot\sum_{i=1}^{n}\overrightarrow{OA_i}.$$

Vì $A_1 A_2 \dots A_n$ là đa giác đều nên $\displaystyle\sum_{i=1}^{n} \overrightarrow{OA_i} = \vec{0}$. Do đó:
$$\sum_{i=1}^{n} MA_i^2 = n(R^2 + R'^2). \tag{*}$$

Tính chất trên chỉ có ở đa giác đều hay còn những đa giác không đều mà vẫn có tính chất này?

Xét đa giác $B_1 B_2 \dots B_n$ nội tiếp $(O; R)$, $M$ là $1$ điểm di động trên $(O; R')$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-11-da-giac-deu-2.svg' | relative_url }}" alt="Đa giác không đều B1B2...Bn nội tiếp (O; R) với điểm M trên (O; R')">
  <figcaption>Hình 2 — Đa giác $B_1 B_2 \dots B_n$ nội tiếp $(O; R)$ và điểm $M$ trên $(O; R')$</figcaption>
</figure>

Ta có:
$$\sum_{i=1}^{n} MB_i^2 = \sum_{i=1}^{n} (\overrightarrow{MO} + \overrightarrow{OB_i})^2 = n(R^2 + R'^2) + 2\overrightarrow{MO}\cdot\sum_{i=1}^{n}\overrightarrow{OB_i}.$$

Tổng $\displaystyle\sum_{i=1}^{n} MB_i^2$ không đổi khi và chỉ khi $\overrightarrow{MO}\cdot\displaystyle\sum_{i=1}^{n}\overrightarrow{OB_i}$ không đổi (với mọi $M$ trên $(O; R')$), tương đương $\displaystyle\sum_{i=1}^{n}\overrightarrow{OB_i} = \vec{0}$. Khi đó $\displaystyle\sum_{i=1}^{n} MB_i^2 = n(R^2 + R'^2)$. Rõ ràng đa giác $B_1 B_2 \dots B_n$ chỉ cần thỏa mãn điều kiện nội tiếp $(O; R)$ và $\displaystyle\sum_{i=1}^{n}\overrightarrow{OB_i} = \vec{0}$ thì cũng có tính chất $(*)$ ở trên.

Chắc các bạn cũng đã từng gặp bài toán sau: *Cho tam giác đều $ABC$ nội tiếp $(O; R)$. $M$ là $1$ điểm tùy ý thuộc $(O; r)$. Chứng minh rằng $MA^4 + MB^4 + MC^4 = 3(r^2 + R^2)^2 + 6R^2 r^2$.* Kết quả bài toán trên làm tôi tin rằng đa giác đều $A_1 A_2 \dots A_n$ còn có $1$ tính chất nữa tương tự tính chất $(*)$.

Xét đa giác đều $A_1 A_2 \dots A_n$ nội tiếp $(O; R)$, $M$ là $1$ điểm di động trên $(O; R')$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/224/figures/fig-12-da-giac-deu-3.svg' | relative_url }}" alt="Đa giác đều A1A2...An với các bán kính OAi và góc MOAi">
  <figcaption>Hình 3 — Các góc $\widehat{MOA_i}$ trong đa giác đều $A_1 A_2 \dots A_n$</figcaption>
</figure>

Ta có:
$$\begin{aligned}
\sum_{i=1}^{n} MA_i^4
&= \sum_{i=1}^{n} \bigl[(\overrightarrow{MO} + \overrightarrow{OA_i})^2\bigr]^2
 = \sum_{i=1}^{n} (R^2 + R'^2 + 2\overrightarrow{MO}\cdot\overrightarrow{OA_i})^2 \\
&= n(R^2 + R'^2)^2 + 4(R^2 + R'^2)\overrightarrow{MO}\cdot\sum_{i=1}^{n}\overrightarrow{OA_i} + 4\sum_{i=1}^{n}(\overrightarrow{MO}\cdot\overrightarrow{OA_i})^2 \\
&= n(R^2 + R'^2)^2 + 0 + 4\sum_{i=1}^{n}(\overrightarrow{MO}\cdot\overrightarrow{OA_i})^2 \\
&= n(R^2 + R'^2)^2 + 4R^2 R'^2 \sum_{i=1}^{n} (-\cos\widehat{MOA_i})^2 \\
&= n(R^2 + R'^2)^2 + 4R^2 R'^2 \sum_{i=1}^{n} \cos^2\widehat{MOA_i}.
\end{aligned}$$

Đặt $A = \displaystyle\sum_{i=1}^{n} \cos^2\widehat{MOA_i}$ và $\alpha = \widehat{MOA_1}$. Ta có:
$$\widehat{MOA_2} = \alpha + \frac{2\pi}{n}, \quad \widehat{MOA_3} = \alpha + \frac{4\pi}{n}, \quad \dots, \quad \widehat{MOA_n} = \alpha + (n - 1)\frac{2\pi}{n}.$$

Suy ra:
$$A = \sum_{i=0}^{n-1} \cos^2\left(\alpha + i\cdot\frac{2\pi}{n}\right) = \frac{n}{2} + \frac{1}{2}\sum_{i=0}^{n-1} \cos 2\left(\alpha + i\cdot\frac{2\pi}{n}\right).$$

Đặt $B = \displaystyle\sum_{i=0}^{n-1} \cos 2\left(\alpha + i\cdot\frac{2\pi}{n}\right)$. Nhân hai vế với $2\sin\dfrac{2\pi}{n}$ (với $n \ge 3$):
$$\begin{aligned}
2\sin\frac{2\pi}{n}\cdot B
&= \sum_{i=0}^{n-1} 2\sin\frac{2\pi}{n}\cos\left(2\alpha + i\cdot\frac{4\pi}{n}\right) \\
&= \sum_{i=0}^{n-1} \left(\sin\left[2\alpha + \frac{2\pi}{n}(2i + 1)\right] - \sin\left[2\alpha + \frac{2\pi}{n}(2i - 1)\right]\right) \\
&= \sin\left[2\alpha + \frac{2\pi}{n}(2(n - 1) + 1)\right] - \sin\left(2\alpha - \frac{2\pi}{n}\right) \\
&= \sin\left(2\alpha + 4\pi - \frac{2\pi}{n}\right) - \sin\left(2\alpha - \frac{2\pi}{n}\right) = 0.
\end{aligned}$$

Suy ra $B = 0$, do đó $A = \dfrac{n}{2}$. Vậy:
$$\sum_{i=1}^{n} MA_i^4 = n(R^2 + R'^2)^2 + 2n R^2 R'^2.$$

Ta có định lí sau đây:

> **Định lí.** Cho đa giác đều $A_1 A_2 \dots A_n$ nội tiếp $(O; R)$, $M$ là $1$ điểm tùy ý thuộc $(O; R')$. Ta có $\displaystyle\sum_{i=1}^{n} MA_i^4$ là hằng số $k$ không đổi, không phụ thuộc vị trí của $M$:
> $$k = n(R^2 + R'^2)^2 + 2n R^2 R'^2.$$

Tính chất trên có phải chỉ đúng cho đa giác đều hay không, hay còn những đa giác không đều mà vẫn có tính chất đó? Rất mong các bạn cùng tôi xem tiếp bài toán này.

*Nguyễn Tiến Thắng, lớp 11A1, trường PTTH Chu Văn An, Hà Nội*
