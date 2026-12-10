---
layout: thtt_article
title: "Các dạng mở rộng định lý lớn Fermat cho n = 4"
slug: "11-cac-dang-mo-rong-dinh-ly-lon-fermat-cho-n-bang-4"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Đức Sơn (Đồng Nai)"
issue: 517
month: 7
year: 2020
magazine_pages: "41–42"
lang: vi
permalink: /thtt/517/11-cac-dang-mo-rong-dinh-ly-lon-fermat-cho-n-bang-4/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Định lý lớn Fermat cho $n = 4$ khẳng định phương trình $a^4 = b^4 + c^4 \quad (*)$ không có nghiệm nguyên khác $0$. Bài viết xét hai dạng mở rộng của $(*)$ trên $\mathbb{N}^*$:

**Bổ đề 1.** *Với $a, b, c, d \in \mathbb{N}^*$ mà $(a, c) = (b, d) = 1$ và $ab = cd$ thì $a = d,\; b = c$.*

**Bổ đề 2.** *Với $a, b, c \in \mathbb{N}^*$ mà $(a, b) = 1$ và $ab = c^n$ ($n \in \mathbb{N}^*, n \ge 2$) thì $a = p^n,\; b = q^n$ với $p, q \in \mathbb{N}^*,\; (p, q) = 1$.*

---

### Dạng 1: Phương trình $a^2 = b^4 + c^4$ không có nghiệm nguyên khác $0$

**Chứng minh.** Quy về chứng minh phương trình không có nghiệm nguyên dương. Giả sử có nghiệm, chọn bộ nghiệm $(a, b, c)$ có $a$ nhỏ nhất (khi đó $(b, c) = 1$). Trong $b, c$ có đúng một số chẵn (nếu cùng lẻ thì $a^2 \equiv 2 \pmod 4$, vô lý). Giả sử $b$ chẵn, $c$ lẻ. Theo bộ ba Pythagore:
$$\begin{cases} b^2 = 2pqk \\ c^2 = (p^2 - q^2)k \\ a = (p^2 + q^2)k, \end{cases} \quad p, q, k \in \mathbb{N}^*.$$
Vì $(b, c) = 1 \Rightarrow k = 1 = (p, q)$. Từ $pq \;\vdots\; 2$ và $c$ lẻ suy ra $q$ chẵn, $p$ lẻ. Theo Bổ đề 2, $p = m^2,\; q = 2n^2$. Từ $p^2 = c^2 + q^2$ ta lại có $q = 2uv = 2n^2$, $c = u^2 - v^2$, $p = u^2 + v^2 = m^2$. Suy ra $u = r^2,\; v = s^2$, dẫn tới $m^2 = r^4 + s^4$ với $m < a$, mâu thuẫn với tính nhỏ nhất của $a$.

---

### Dạng 2: Phương trình $a^4 = b^4 + c^2$ không có nghiệm nguyên khác $0$

**Chứng minh.** Giả sử có nghiệm nguyên dương, chọn $(a, b, c)$ với $a$ nhỏ nhất và $(a, b) = 1$.
- **i) $a \;\vdots\; 2,\; b \;\vdots\; 2 \Rightarrow c \;\vdots\; 2$** (loại do $(a, b) = 1$); nếu $a, b$ cùng lẻ thì $a^4 - b^4 \equiv 0 \pmod 4$ nhưng xét kỹ hơn $a^4 = b^4 + c^2$: nếu $a$ lẻ, $b$ lẻ thì $c$ chẵn; trường hợp đề bài xét là $a, b$ lẻ $\Rightarrow c^2 \equiv 0 \pmod 8$, ở đây bài viết xét các trường hợp chia hết cho $2$:
  - Nếu $a \not\vdots 2,\; b \not\vdots 2 \Rightarrow c \;\vdots\; 2$: thực chất trường hợp này $a^4 = b^4 + c^2 \equiv 2 \pmod 4$ nếu $c$ lẻ (vô lý), còn nếu $a \not\vdots 2,\; b \;\vdots\; 2$:
- **ii) $a \not\vdots 2,\; b \;\vdots\; 2$:** Theo bộ ba Pythagore, $b^2 = 2pq,\; c = p^2 - q^2,\; a^2 = p^2 + q^2$ với $(p, q) = 1$. Coi $p = x^2,\; q = 2y^2$. Từ $a^2 = p^2 + q^2$ suy ra $p = m^2 - n^2 = x^2,\; q = 2mn = 2y^2,\; a = m^2 + n^2$. Theo Bổ đề 2, $m = u^2,\; n = v^2$, suy ra $u^4 = v^4 + x^2$ với $u < a$, mâu thuẫn.
- **iii) $a \not\vdots 2,\; b \not\vdots 2$:** Khi đó $b^2 = p^2 - q^2,\; c = 2pq,\; a^2 = p^2 + q^2$. Biểu diễn tiếp $b = m^2 - n^2,\; q = 2mn,\; p = m^2 + n^2$ và $p = x^2 - y^2,\; q = 2xy,\; a = x^2 + y^2$. Đặt $(m, x) = u,\; (n, y) = v$, từ $u^2 m_1^2 + v^2 n_1^2 = u^2 x_1^2 - v^2 y_1^2$ và $m_1 n_1 = x_1 y_1$, áp dụng Bổ đề 1 suy ra $v^2(x_1^2 + y_1^2) = u^2(x_1^2 - y_1^2)$.
  - Nếu $x_1 - y_1 \equiv 1 \pmod 2$: $u^2 = x_1^2 + y_1^2,\; v^2 = x_1^2 - y_1^2 \Rightarrow u^4 = v^4 + (2x_1 y_1)^2$ với $u < a$ (vô lý).
  - Nếu $x_1 - y_1 \equiv 0 \pmod 2$: $u^2 = \frac{x_1^2 + y_1^2}{2},\; v^2 = \frac{x_1^2 - y_1^2}{2} \Rightarrow u^4 = v^4 + (x_1 y_1)^2$ với $u < a$ (vô lý).

Vậy cả hai phương trình đều vô nghiệm nguyên khác $0$, và định lý lớn Fermat cho $n = 4$ là hệ quả trực tiếp của chúng.
