---
layout: thtt_article
title: "Các dạng mở rộng định lý lớn Fermat cho n = 4"
slug: "11-cac-dang-mo-rong-dinh-ly-lon-fermat-cho-n-4"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Trần Đức Sơn (Đồng Nai)"
issue: 517
month: 7
year: 2020
magazine_pages: "41–42"
pages: "41–42"
lang: vi
permalink: /thtt/517/11-cac-dang-mo-rong-dinh-ly-lon-fermat-cho-n-4/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Như ta biết định lý lớn Fermat cho $n = 4$ là $a^4 = b^4 + c^4$ (*) không có nghiệm nguyên khác $0$. Trong bài này ta xét $2$ dạng mở rộng của (*), mở rộng ở đây là từ các dạng này thì ta suy ra được (*).

*Chú ý:* Trong bài viết này nếu các biến mà không nói thêm gì thì ta ngầm hiểu đó là các biến $\in \mathbb{N}^*$.

Trước tiên ta có mấy bổ đề sau:

**Bổ đề 1.** *Với $a, b, c, d \in \mathbb{N}^*$ mà $(a, c) = (b, d) = 1$ và $ab = cd$ thì $a = d,\; b = c$.*

**Chứng minh.** Ta có $ab \;\vdots\; c$ mà $(a, c) = 1 \Rightarrow b \;\vdots\; c$. Ta lại có $cd \;\vdots\; b$ mà $(b, d) = 1 \Rightarrow c \;\vdots\; b$. Vậy $b = c$ nên $a = d$.

**Bổ đề 2.** *Với $a, b, c \in \mathbb{N}^*$ mà $(a, b) = 1$ và $ab = c^n$ ($n \in \mathbb{N}^*,\; n \ge 2$) thì $a = p^n,\; b = q^n$ với $p, q \in \mathbb{N}^*,\; (p, q) = 1$.*

**Chứng minh.** Đặt $c = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k} \Rightarrow c^n = p_1^{n\alpha_1} p_2^{n\alpha_2} \dots p_k^{n\alpha_k}$. Xét thấy $p_i^{n\alpha_i}\; (i = \overline{1, k})$ chỉ có thể là ước của $a$ hoặc $b$ (vì $(a, b) = 1$) nên có điều phải chứng minh.

## Dạng 1. Phương trình $a^2 = b^4 + c^4$ không có nghiệm nguyên khác $0$

**Chứng minh.** Ta thấy các số mũ ở đây đều chẵn nên ta quy về chứng minh phương trình không có nghiệm nguyên dương là đủ.

Giả sử phương trình có nghiệm. Nếu $(b, c) = d > 1 \Rightarrow a \;\vdots\; d^2$, chia $2$ vế cho $d^4$ thì $(b/d,\; c/d) = 1$. Vì vậy ta có thể giả sử $(b, c) = 1$, và trong số các bộ nghiệm $(a, b, c)$ ta chọn bộ nghiệm mà $a$ nhỏ nhất. Trong hai số $b$ và $c$ có đúng một số chẵn vì: $(b, c) = 1$, mặt khác $b, c$ không thể cùng lẻ vì lúc đó $(a^2 - 2) \;\vdots\; 4$ là vô lý.

Giả sử $b$ chẵn, $c$ lẻ. Đây là phương trình dạng Pythagore nên ta có:
$$\begin{cases} b^2 = 2pqk \\ c^2 = (p^2 - q^2)k \\ a = (p^2 + q^2)k \end{cases},\quad p, q, k \in \mathbb{N}^*.$$

Vì $(b, c) = 1 \Rightarrow k = 1 = (p, q)$, mà $pq \;\vdots\; 2$ (do $b^2 \;\vdots\; 4$) nên ta có $q$ chẵn, $p$ lẻ (vì $p$ chẵn, $q$ lẻ mà $c$ lẻ thì $(p^2 - 2) = (c^2 + q^2 - 2) \;\vdots\; 4$ là vô lý). Vậy $p = m^2,\; q = 2n^2$ (Bổ đề 2). Mặt khác từ $p^2 = c^2 + q^2$ ta lại có:
$$\begin{cases} q = 2uv = 2n^2 \\ c = u^2 - v^2 \\ p = u^2 + v^2 = m^2 \end{cases},\quad u, v \in \mathbb{N}^*.$$

Vậy $u = r^2,\; v = s^2$, $((u, v) = (r, s) = 1)$ (Bổ đề 2) $\Rightarrow m^2 = p = u^2 + v^2 = r^4 + s^4$ mà $m < a$ (vô lý với cách chọn $a$ nhỏ nhất) nên điều giả sử là sai dẫn đến vô nghiệm.

## Dạng 2. Phương trình $a^4 = b^4 + c^2$ không có nghiệm nguyên khác $0$

**Chứng minh.** Ta thấy các số mũ ở đây đều chẵn nên ta quy về chứng minh phương trình không có nghiệm nguyên dương là đủ.

Giả sử phương trình có nghiệm. Nếu $(a, b) = d > 1 \Rightarrow c \;\vdots\; d^2$, chia $2$ vế cho $d^4$ thì $(a/d,\; b/d) = 1$. Vì vậy ta có thể giả sử $(a, b) = 1$, và trong số các bộ nghiệm $(a, b, c)$ ta chọn bộ nghiệm mà $a$ nhỏ nhất. Xét các trường hợp:

**i)** $a \;\vdots\; 2,\; b \not\vdots\; 2 \Rightarrow c \not\vdots\; 2$. Khi đó $a^4 = b^4 + c^2 \equiv 2 \pmod 4$: vô lý.

**ii)** $a \not\vdots\; 2,\; b \;\vdots\; 2$. Đây là phương trình dạng Pythagore nên ta có:
$$\begin{cases} b^2 = 2pq & (1) \\ c = p^2 - q^2 & \\ a^2 = p^2 + q^2 & (2) \end{cases},\quad p, q \in \mathbb{N}^*.$$

Vì $(a, b) = 1 \Rightarrow (p, q) = 1$. Từ (1) ta có $p = x^2,\; q = 2y^2$ hoặc $p = 2x^2,\; q = y^2$ với $(x, y) = 1$ (Bổ đề 2). Vì $p, q$ bình đẳng nên ta có thể coi $p = x^2,\; q = 2y^2$. Từ (2) ta có:
$$\begin{cases} p = m^2 - n^2 = x^2 \\ q = 2mn = 2y^2 \\ a = m^2 + n^2 \end{cases} \quad (3).$$

Vì $(m, n) = 1$, từ (3) ta có $m = u^2,\; n = v^2,\; (u, v) = 1$ (Bổ đề 2). Vậy $u^4 = m^2 = n^2 + x^2 = v^4 + x^2$, mà $u < a$ (vô lý với cách chọn $a$ nhỏ nhất) nên điều giả sử là sai dẫn đến vô nghiệm.

**iii)** $a \not\vdots\; 2,\; b \not\vdots\; 2$. Ta có:
$$\begin{cases} b^2 = p^2 - q^2 & (4) \\ c = 2pq & \\ a^2 = p^2 + q^2 & (5) \end{cases}.$$

Từ (4) suy ra $\begin{cases} b = m^2 - n^2 \\ q = 2mn \\ p = m^2 + n^2 \end{cases},\; m, n \in \mathbb{N}^*$; từ (5) suy ra $\begin{cases} p = x^2 - y^2 \\ q = 2xy \\ a = x^2 + y^2 \end{cases},\; x, y \in \mathbb{N}^*$.

Ở đây $(m, n) = (x, y) = 1$, $(m - n) \equiv (x - y) \equiv 1 \pmod 2$, dẫn đến:
$$\begin{cases} p = m^2 + n^2 = x^2 - y^2 \\ q = 2mn = 2xy \end{cases} \quad (6).$$

Đặt $(m, x) = u \Rightarrow m = u m_1,\; x = u x_1$; $(n, y) = v \Rightarrow n = v n_1,\; y = v y_1$ với $u, v \in \mathbb{N}^*$, và $(m, n) = (x, y) = (u, v) = (m_1, n_1) = (x_1, y_1) = (m_1, x_1) = (n_1, y_1) = 1$.

Thay vào (6) ta có:
$$\begin{cases} u^2 m_1^2 + v^2 n_1^2 = u^2 x_1^2 - v^2 y_1^2 \\ m_1 n_1 = x_1 y_1 \end{cases}.$$

Theo Bổ đề 1 ta có $m_1 = y_1,\; n_1 = x_1$, suy ra $v^2(x_1^2 + y_1^2) = u^2(x_1^2 - y_1^2)$.

- Nếu $(x_1 - y_1) \equiv 1 \pmod 2$ thì $(x_1^2 + y_1^2,\; x_1^2 - y_1^2) = 1 = (u^2, v^2)$. Theo Bổ đề 1:
  $$\begin{cases} u^2 = x_1^2 + y_1^2 \\ v^2 = x_1^2 - y_1^2 \end{cases} \Rightarrow u^4 = v^4 + (2x_1 y_1)^2.$$
  Mà $u < a$ (vô lý với cách chọn $a$ nhỏ nhất) nên vô nghiệm.
- Nếu $(x_1 - y_1) \equiv 0 \pmod 2 \Rightarrow x_1, y_1$ cùng lẻ vì $(x_1, y_1) = 1$. Khi đó $\left(\frac{x_1^2 + y_1^2}{2},\; \frac{x_1^2 - y_1^2}{2}\right) = 1$. Theo Bổ đề 1:
  $$\begin{cases} u^2 = (x_1^2 + y_1^2)/2 \\ v^2 = (x_1^2 - y_1^2)/2 \end{cases} \Rightarrow u^4 = v^4 + (x_1 y_1)^2.$$
  Mà $u < a$ (vô lý với cách chọn $a$ nhỏ nhất) nên vô nghiệm.

Tóm lại ta có được hai dạng suy rộng của định lý lớn Fermat ứng với số mũ là $4$. Từ hai dạng này ta suy ra ngay với $n = 4$ chỉ là hệ quả của chúng. Các trường hợp số mũ khác xin nhường lại cho bạn đọc.
