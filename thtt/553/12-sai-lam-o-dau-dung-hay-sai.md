---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 549 & Đúng hay sai?"
slug: "12-sai-lam-o-dau-dung-hay-sai"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 553
month: 7
year: 2023
magazine_pages: "47"
lang: vi
permalink: /thtt/553/12-sai-lam-o-dau-dung-hay-sai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp đề đăng trên TH&TT số 549 (tháng 3 năm 2023)

**Phân tích sai lầm.** Bạn Mai sai ở bước 2. Cách lập của bạn Mai không đảm bảo số lập được chứa 2 chữ số lẻ đứng cạnh nhau (chẳng hạn, theo cách lập của bạn Mai có thể lập được số $2460$ nhưng số này không thỏa mãn yêu cầu của bài toán).

**Lời giải đúng.** Ta xét một dãy gồm 4 ô như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-12-4cells.svg' | relative_url }}" alt="Dãy gồm 4 ô để xếp chữ số">
  <figcaption>Dãy 4 ô</figcaption>
</figure>

Mỗi số cần lập ứng với một cách chọn ra 4 phần tử từ tập $\{0; 2; 4; 6; a\}$ và hoán vị 4 phần tử vừa chọn vào 4 ô trên sao cho ô đầu tiên không phải chữ số $0$, ô cuối cùng phải là chữ số chẵn, với $a \in \{13; 31; 15; 51; 35; 53\}$.

- **Bước 1:** Chọn $a \in \{13; 31; 15; 51; 35; 53\}$, có $6$ cách chọn.
- **Bước 2:**
  - *Trường hợp 1:* Chọn ô đầu tiên để điền $a$. Sau đó, chọn 3 trong số các chữ số $0; 2; 4; 6$ và xếp vào 3 ô còn lại, có $A_4^3$ cách.
  - *Trường hợp 2:* Chọn ô thứ 2 hoặc ô thứ 3 để điền $a$, có $2$ cách. Chọn 1 trong số các chữ số $2; 4; 6$ để điền vào ô đầu tiên, có $3$ cách chọn. Sau đó, chọn 2 trong số các chữ số $0; 2; 4; 6$ (trừ chữ số đã xếp vào ô đầu tiên) và xếp vào 2 ô còn lại, có $A_3^2$ cách.

  Số cách hoàn thành bước 2 là:
  $$1\cdot A_4^3 + 2\cdot 3\cdot A_3^2 = 24 + 36 = 60 \text{ cách.}$$

Vậy lập được tất cả $6\cdot 60 = 360$ số theo yêu cầu của bài toán. Chọn **C**.

*Nhận xét.* Hoan nghênh các bạn đến từ Hà Tĩnh, Bà Rịa–Vũng Tàu, Đồng Nai và Bình Định đã phát hiện đúng sai lầm và đưa ra lời giải đúng. — **KIHIVI**

---

## Đúng hay sai?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-sai-lam-boy.webp' | relative_url }}" alt="Minh họa mục Đúng hay sai?">
</figure>

**Đề bài.** *Trong các cặp số thực $(a, b)$ để bất phương trình*
$$(x - 1)(x - a)(x^2 + x + b) \ge 0$$
*nghiệm đúng với mọi $x \in \mathbb{R}$, tích $a\cdot b$ có giá trị nhỏ nhất bằng*

**A.** $-\dfrac{1}{4}$ &emsp; **B.** $-2$ &emsp; **C.** $\dfrac{1}{4}$ &emsp; **D.** $0$.

**Lời giải của bạn Tùng.** Để $(x - 1)(x - a)(x^2 + x + b) \ge 0, \; \forall x \in \mathbb{R}$ ta xét hai trường hợp sau đây:

- *Trường hợp 1:*
$$\begin{cases} (x - 1)(x - a) \ge 0, \; \forall x \in \mathbb{R} \\ x^2 + x + b \ge 0, \; \forall x \in \mathbb{R} \end{cases} \iff \begin{cases} a = 1 \\ 1 - 4b \le 0 \end{cases} \iff \begin{cases} a = 1 \\ b \ge \dfrac{1}{4}. \end{cases}$$
Do đó $a\cdot b \ge \frac{1}{4}$.

- *Trường hợp 2:* $x = 1, x = a$ đều là nghiệm của tam thức bậc hai $x^2 + x + b$, tức là
$$\begin{cases} 2 + b = 0 \\ a^2 + a + b = 0 \end{cases} \iff \begin{cases} b = -2 \\ a^2 + a - 2 = 0 \end{cases} \iff \begin{cases} a = 1 \\ b = -2 \end{cases} \text{ hoặc } \begin{cases} a = -2 \\ b = -2. \end{cases}$$
Dẫn tới $a\cdot b = -2$ hoặc $a\cdot b = 4$.

Vậy giá trị nhỏ nhất của $a\cdot b$ bằng $-2$. Chọn đáp án **B**.

*Các bạn có nhận xét gì về lời giải của bạn Tùng không?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Yên Phong, Bắc Ninh)*
