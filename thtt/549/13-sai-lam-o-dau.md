---
layout: thtt_article
title: "Sai lầm ở đâu? – Đáp án nào?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Nguyễn Văn Xá"
issue: 549
month: 3
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/549/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Lời giải có đúng không?

*(Đề đăng trên TH&TT số 543, tháng 9 năm 2022)*

**Phân tích sai lầm.** Lời giải là không đúng ở bước: "Và theo cách đặt thì $a = \sqrt{(x - 1)^2 + 1} \Leftrightarrow a^2 - 1 = (x - 1)^2$, cho nên ta được $x - 1 = \sqrt{a^2 - 1}$."

Lẽ ra từ $a^2 - 1 = (x - 1)^2 \Leftrightarrow \left[\begin{aligned} &x - 1 = \sqrt{a^2 - 1} \\ &x - 1 = -\sqrt{a^2 - 1}. \end{aligned}\right.$

**Lời giải đúng.** Ta biến đổi PT đã cho như sau:
$$5x^2 - 10x = 4(x - 1)\sqrt{x^2 - 2x + 2} \Leftrightarrow 4(x^2 - 2x + 2) - 4(x - 1)\sqrt{x^2 - 2x + 2} + (x - 1)^2 = 9.$$
Do đó ta được $\left(2\sqrt{x^2 - 2x + 2} - (x - 1)\right)^2 = 9$. Suy ra:
$$\left[\begin{aligned} &2\sqrt{x^2 - 2x + 2} - (x - 1) = 3 \\ &2\sqrt{x^2 - 2x + 2} - (x - 1) = -3. \end{aligned}\right.$$
- **TH1:** $2\sqrt{x^2 - 2x + 2} - (x - 1) = 3 \Leftrightarrow 2\sqrt{x^2 - 2x + 2} = x + 2 \Leftrightarrow \begin{cases} x \ge -2 \\ 4(x^2 - 2x + 2) = (x + 2)^2. \end{cases}$  
  Khi đó $4(x^2 - 2x + 2) = (x + 2)^2 \Leftrightarrow 3x^2 - 12x + 4 = 0 \Leftrightarrow x = \dfrac{6 \pm 2\sqrt{6} }{3}$. So với điều kiện ta nhận cả hai nghiệm trên.
- **TH2:** $2\sqrt{x^2 - 2x + 2} - (x - 1) = -3 \Leftrightarrow 2\sqrt{x^2 - 2x + 2} = x - 4 \Leftrightarrow \begin{cases} x \ge 4 \\ 4(x^2 - 2x + 2) = (x - 4)^2. \end{cases}$  
  Ta có $4(x^2 - 2x + 2) = (x - 4)^2 \Leftrightarrow 3x^2 - 8 = 0$. PT trên có nghiệm đều nhỏ hơn 4 nên bị loại.

**Kết luận:** PT có nghiệm $x = \dfrac{6 \pm 2\sqrt{6} }{3}$. *(Rất tiếc là không có bạn nào phát hiện được sai lầm.)* — **KIHIVI**

---

### Đáp án nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-dap-an-nao.webp' | relative_url }}" alt="Chuyên mục Đáp án nào?">
</figure>

**Trong một đề thi có câu hỏi sau đây:** *Từ các chữ số $0, 1, 2, 3, 4, 5, 6$ lập được bao nhiêu số tự nhiên chẵn có 5 chữ số đôi một khác nhau sao cho có đúng 2 chữ số lẻ và 2 chữ số lẻ đó luôn đứng cạnh nhau?*

- **A.** $860$
- **B.** $408$
- **C.** $360$
- **D.** $240$.

**Bạn Mai đưa ra lập luận như sau:** Ta xét một dãy gồm 4 ô như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-13-1.svg' | relative_url }}" alt="Sơ đồ dãy 4 ô trong lập luận của bạn Mai">
</figure>

Mỗi số cần lập ứng với một cách chọn ra 4 phần tử từ tập $\{0; 2; 4; 6; a\}$ và hoán vị 4 phần tử vừa chọn vào 4 ô trên sao cho ô đầu tiên không phải chữ số $0$, ô cuối cùng phải là chữ số chẵn, với $a \in \{13; 31; 15; 51; 35; 53\}$.

- *Bước 1:* Chọn $a \in \{13; 31; 15; 51; 35; 53\}$, có $6$ cách chọn.
- *Bước 2:*
  - Trường hợp 1: chọn chữ số $0$ để điền vào ô cuối cùng, có $1$ cách. Số cách điền vào 3 ô đầu tiên bằng với số chỉnh hợp chập 3 của $\{2; 4; 6; a\}$ nên có $A_4^3$ cách.
  - Trường hợp 2: chọn chữ số $2$ hoặc $4$ hoặc $6$ để điền vào ô cuối cùng, có $3$ cách. Có $3$ cách điền số vào ô đầu tiên, có $A_3^2$ cách điền số vào 2 ô ở giữa.
  - Số cách hoàn thành bước 2 là $1 \cdot A_4^3 + 3 \cdot 3 \cdot A_3^2 = 24 + 54 = 68$ cách.

Vậy lập được tất cả $6 \cdot 68 = 408$ số theo yêu cầu của bài toán. Chọn **B**.

**Các bạn có đồng ý với lập luận của bạn Mai không?**

— **Nguyễn Văn Xá** *(GV THPT Yên Phong số 2, Bắc Ninh)*
