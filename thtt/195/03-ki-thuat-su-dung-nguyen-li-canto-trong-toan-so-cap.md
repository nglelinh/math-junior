---
layout: thtt_article
title: "Kĩ thuật sử dụng nguyên lí Canto trong toán sơ cấp"
slug: "03-ki-thuat-su-dung-nguyen-li-canto-trong-toan-so-cap"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Phương"
issue: 195
month: "9"
year: 1993
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/195/03-ki-thuat-su-dung-nguyen-li-canto-trong-toan-so-cap/
---

Thế kỉ XIX, nhà toán học Đức Canto (Cantor) — cha đẻ của «Lí thuyết Tập hợp» — đã phát biểu nguyên lí nổi tiếng về tính giao khác rỗng của các tập hợp compắc (hoặc lồi) lồng nhau mà một trường hợp đặc biệt của nó là: *«Mọi dãy các đoạn thẳng lồng nhau trong $\mathbb{R}$ có giao khác rỗng, tức là: Nếu có $\mathbb{R} \supset \Delta_1 \supset \Delta_2 \supset \dots \supset \Delta_n \supset \Delta_{n+1} \supset \dots$ thì $\bigcap\limits_{n=1}^{\infty} \Delta_n \ne \varnothing$»*.

Nếu có thêm điều kiện thắt nhau tức là $\lim\limits_{n \to \infty} |\Delta_n| = 0$ thì $\bigcap\limits_{n=1}^{\infty} \Delta_n$ là $1$ điểm duy nhất.

*Ví dụ:* Nếu $\Delta_n = \left[0,\, 1 + \dfrac{1}{n}\right]$ thì $\bigcap\limits_{n=1}^{\infty} \Delta_n = [0,\, 1]$; nếu $\Delta_n = \left[1 - \dfrac{1}{n},\, 1 + \dfrac{1}{n}\right]$ thì $\bigcap\limits_{n=1}^{\infty} \Delta_n = \{1\}$.

Nguyên lí Canto tuy đơn giản song được sử dụng rất hiệu quả trong các bài toán chứng minh sự tồn tại. Bài viết này giới thiệu kĩ thuật sử dụng Nguyên lí Canto với hi vọng nó sẽ là một công cụ tốt giúp các bạn học sinh trong các kì thi học sinh giỏi. Để cho tiện, ở toàn bộ bài ta quy ước: «đoạn» tức là «đoạn thẳng trong $\mathbb{R}$».

---

**Ví dụ 1:** Chứng minh rằng $\exists \alpha \in \mathbb{R}$ sao cho $\dfrac{1}{3} \le \{\alpha^n\} \le \dfrac{2}{3}\; \forall n \in \mathbb{N}^*$ ($\{a\}$ là phần lẻ của số $a$: $0 \le \{a\} = a - [a] < 1$).

*Giải:* **Nhận xét:** «Một đoạn $\Delta$ có độ dài $\ge 1$ luôn chứa một đoạn con $\Delta'$ nào đó sao cho $\dfrac{1}{3} \le \{\alpha\} \le \dfrac{2}{3}\; \forall \alpha \in \Delta'$».

Với $n = 1$, lấy $\Delta_1 = \left[\dfrac{10}{3},\, \dfrac{13}{3}\right]$ thì $\dfrac{1}{3} \le \{\alpha\} \le \dfrac{2}{3}\; \forall \alpha \in \Delta_1$. Ta sẽ xây dựng $\Delta_2 \subset \Delta_1$ sao cho $\dfrac{1}{3} \le \{\alpha^2\} \le \dfrac{2}{3}\; \forall \alpha \in \Delta_2$: vì $\alpha \in \Delta_1 = \left[\dfrac{10}{3},\, \dfrac{13}{3}\right]$ nên $\dfrac{100}{9} \le \alpha^2 \le \dfrac{169}{9}$. Độ dài đoạn $\left[\dfrac{100}{9},\, \dfrac{169}{9}\right]$ là $\dfrac{69}{9} > 1$ nên $\exists \Delta_2 \subset \Delta_1$: $\dfrac{1}{3} \le \{\alpha^2\} \le \dfrac{2}{3}\; \forall \alpha \in \Delta_2$...

Giả sử ta đã xây dựng được $\Delta_1 \supset \Delta_2 \supset \dots \supset \Delta_n$ sao cho $\dfrac{1}{3} \le \{\alpha^k\} \le \dfrac{2}{3}\; \forall k = \overline{1, n}$.

Ta sẽ xây dựng đoạn $\Delta_{n+1}$ sao cho $\Delta_{n+1} \subset \Delta_n$ và $\dfrac{1}{3} \le \{\alpha^{n+1}\} \le \dfrac{2}{3}\; \forall \alpha \in \Delta_{n+1}$.

Thật vậy: Vì $\alpha \in \Delta_n$ nên $\exists m_n \in \mathbb{N}$: $m_n + \dfrac{1}{3} \le \alpha^n \le m_n + \dfrac{2}{3}$

$$\iff \left(m_n + \frac{1}{3}\right)\alpha \le \alpha^{n+1} \le \left(m_n + \frac{2}{3}\right)\alpha.$$

Độ dài đoạn $\left[\left(m_n + \dfrac{1}{3}\right)\alpha,\, \left(m_n + \dfrac{2}{3}\right)\alpha\right]$ là $\dfrac{\alpha}{3} \ge \dfrac{10}{9} > 1$ nên tồn tại $\Delta_{n+1} \subset \Delta_n$ (ứng với tập giá trị $\alpha^{n+1}$ nằm trong một đoạn con phù hợp của $\left[\left(m_n + \dfrac{1}{3}\right)\alpha,\, \left(m_n + \dfrac{2}{3}\right)\alpha\right]$) sao cho

$$\frac{1}{3} \le \{\alpha^{n+1}\} \le \frac{2}{3}\quad \forall \alpha \in \Delta_{n+1}.$$

Như vậy theo nguyên lí quy nạp ta đã xây dựng được dãy vô hạn các đoạn lồng nhau:

$$\Delta_1 \supset \Delta_2 \supset \dots \supset \Delta_n \supset \Delta_{n+1} \supset \dots$$

và trên mỗi $\Delta_n$ ta có $\dfrac{1}{3} \le \{\alpha^n\} \le \dfrac{2}{3}\; \forall \alpha \in \Delta_n$. Do đó theo nguyên lí Canto thì $\exists \alpha_0 \in \bigcap\limits_{n=1}^{\infty} \Delta_n$. Khi đó $\dfrac{1}{3} \le \{\alpha_0^n\} \le \dfrac{2}{3}\; \forall n \in \mathbb{N}^*$.

---

**Ví dụ 2:** Cho dãy $\{a_n\}$: $a_1 = 2$, $a_{n+1} = \left[\dfrac{3a_n}{2}\right]\; \forall n \ge 1$. Chứng minh rằng $\exists \alpha \in \mathbb{R}$ sao cho $a_n = \left[\alpha \cdot \left(\dfrac{3}{2}\right)^n\right] + 1\; \forall n \ge 1$.

*Giải:* Điều kiện $a_n = \left[\alpha \cdot \left(\dfrac{3}{2}\right)^n\right] + 1 \iff a_n - 1 \le \left(\dfrac{3}{2}\right)^n \cdot \alpha < a_n \iff \dfrac{a_n - 1}{\left(\frac{3}{2}\right)^n} \le \alpha < \dfrac{a_n}{\left(\frac{3}{2}\right)^n}$.

Đặt $\Delta_n = \left[\dfrac{a_n - 1}{\left(\frac{3}{2}\right)^n};\, \dfrac{a_n}{\left(\frac{3}{2}\right)^n}\right]$. Ta sẽ chứng minh $\Delta_{n+1} \subset \Delta_n$.

Theo giả thiết $a_{n+1} = \left[\dfrac{3a_n}{2}\right]$ nên $a_{n+1} - 1 \ge \dfrac{3}{2}(a_n - 1)$ và $a_{n+1} \le \dfrac{3}{2} a_n$. Do đó:

$$\Delta_{n+1} = \left[\frac{a_{n+1} - 1}{\left(\frac{3}{2}\right)^{n+1}},\, \frac{a_{n+1}}{\left(\frac{3}{2}\right)^{n+1}}\right] \subset \Delta_n = \left[\frac{a_n - 1}{\left(\frac{3}{2}\right)^n},\, \frac{a_n}{\left(\frac{3}{2}\right)^n}\right].$$

Vậy ta có $\Delta_1 \supset \Delta_2 \supset \dots \supset \Delta_n \supset \Delta_{n+1} \supset \dots$ và trên mỗi $\Delta_n$ ta có

$$\frac{a_n - 1}{\left(\frac{3}{2}\right)^n} \le \alpha < \frac{a_n}{\left(\frac{3}{2}\right)^n}.$$

Theo nguyên lí Canto thì $\exists \alpha_0 \in \bigcap\limits_{n=1}^{\infty} \Delta_n$, tức là $\dfrac{a_n - 1}{\left(\frac{3}{2}\right)^n} \le \alpha_0 < \dfrac{a_n}{\left(\frac{3}{2}\right)^n}\; \forall n \in \mathbb{N}^*$, hay $a_n = \left[\alpha_0 \left(\dfrac{3}{2}\right)^n\right] + 1\; \forall n$.

---

Qua hai ví dụ trên ta có nhận xét sau:

Để chứng minh dạng bài toán: *«$\exists x \in \mathbb{R}$ sao cho mệnh đề $A_n(x)$ đúng $\forall n \in \mathbb{N}$»*, ta đi xây dựng một dãy vô hạn các đoạn lồng nhau

$$\Delta_1 \supset \Delta_2 \supset \dots \supset \Delta_n \supset \Delta_{n+1} \supset \dots$$

sao cho $\forall x \in \Delta_n$ thì $A_n(x)$ đúng $\forall n \in \mathbb{N}$. Khi đó $x_0 \in \bigcap\limits_{n=1}^{\infty} \Delta_n$ là giá trị để $A_n(x)$ đúng $\forall n \in \mathbb{N}$. Ta cần chú ý mệnh đề $A_n(x)$ hoặc chính là kết luận hoặc được suy ra từ kết luận của bài toán. Có hai cách xây dựng dãy các đoạn lồng nhau: hoặc xây dựng theo quy nạp, hoặc xây dựng đoạn tổng quát $\Delta_n$ và chứng minh $\Delta_{n+1} \subset \Delta_n\; \forall n \in \mathbb{N}$.

- Ở ví dụ 1: Mệnh đề $A_n(\alpha)$ là: «$\alpha \in \mathbb{R}: \dfrac{1}{3} \le \{\alpha^n\} \le \dfrac{2}{3}$»: xây dựng $\Delta_n$ theo quy nạp.
- Ở ví dụ 2: Mệnh đề $A_n(\alpha)$ là: «$\alpha \in \mathbb{R}: \dfrac{a_n - 1}{(3/2)^n} \le \alpha < \dfrac{a_n}{(3/2)^n}$»: xây dựng ngay $\Delta_n$.

Dựa vào nhận xét này ta có thể sử dụng Nguyên lí Canto trong các ví dụ phong phú hơn:

---

**Ví dụ 3:** Tồn tại hay không hàm $f: \mathbb{R} \to \mathbb{N}^+$ sao cho $\forall x \in \mathbb{Q}$, $\forall y \notin \mathbb{Q}$ và $|x - y| < 2^{-n}$ thì $f(x) \cdot f(y) \mathrel{\vdots} 2^n$?

*Giải:* Giả sử $\exists f$, ta sẽ chứng minh $\exists x_0$ để $f(x_0) \mathrel{\vdots} 2^n\; \forall n$ và do đó $f(x_0) = 0 \notin \mathbb{N}^+$: vô lí. Từ đó suy ra không tồn tại hàm $f$ thỏa mãn đề bài.

Trước hết ta xác định mệnh đề $A_n(x)$ là: «$x \in \mathbb{R}: f(x) \mathrel{\vdots} 2^n$».

Ta sẽ xây dựng bằng quy nạp dãy các đoạn lồng nhau

$$\Delta_0 \supset \Delta_1 \supset \dots \supset \Delta_n \supset \dots$$

sao cho $\forall x \in \Delta_n$ ta có $f(x) \mathrel{\vdots} 2^n$, ở đây $n = 0, 1, 2, \dots$

Với $n = 0$, lấy bất kì đoạn $\Delta_0 \subset \mathbb{R}$. Khi đó $f(x) \mathrel{\vdots} 2^0 = 1\; \forall x \in \Delta_0$.

Giả sử ta đã xây dựng được dãy các đoạn $\Delta_0 \supset \Delta_1 \supset \dots \supset \Delta_n$. Ta đi xây dựng $\Delta_{n+1}$.

Lấy $x_0$ vô tỉ tùy ý trong $\Delta_n$ và gọi $m$ là số mũ của $2$ trong khai triển $f(x_0)$ ra thừa số nguyên tố. Khi đó $\forall y$ hữu tỉ $\in \Delta_n$ sao cho $|x_0 - y| < 2^{-(m+n+1)}$ ta có $f(x_0) \cdot f(y) \mathrel{\vdots} 2^{m+n+1}$. Suy ra

$$f(y) \mathrel{\vdots} 2^{n+1}\quad \forall y \in Q_n = (\mathbb{Q} \cap \Delta_n) \cap \bigl(x_0 - 2^{-(m+n+1)},\, x_0 + 2^{-(m+n+1)}\bigr) \qquad (1).$$

Bây giờ lấy $y_0 \in Q_n$ và gọi $l$ là số mũ của $2$ trong khai triển $f(y_0)$ ra thừa số nguyên tố. Khi đó $\forall x$ vô tỉ $\in I_n = \Delta_n \setminus \mathbb{Q}_n$ sao cho $|x - y_0| < 2^{-(l+n+1)}$ thì $f(x) \cdot f(y_0) \mathrel{\vdots} 2^{l+n+1}$. Suy ra

$$f(x) \mathrel{\vdots} 2^{n+1}\quad \forall x \in (\Delta_n \setminus \mathbb{Q}_n) \cap \bigl(y_0 - 2^{-(l+n+1)},\, y_0 + 2^{-(l+n+1)}\bigr) \qquad (2).$$

Từ $(1)$ và $(2)$ suy ra $\forall x$ vô tỉ hay hữu tỉ mà $x$ thuộc một đoạn kín $\Delta_{n+1}$ nằm trong giao

$$\Delta_n \cap \bigl(x_0 - 2^{-(m+n+1)},\, x_0 + 2^{-(m+n+1)}\bigr) \cap \bigl(y_0 - 2^{-(l+n+1)},\, y_0 + 2^{-(l+n+1)}\bigr)$$

ta đều có $f(x) \mathrel{\vdots} 2^{n+1}$. Rõ ràng $\Delta_{n+1} \subset \Delta_n$ nên theo nguyên lí quy nạp ta có $\Delta_0 \supset \Delta_1 \supset \dots \supset \Delta_n \supset \Delta_{n+1} \supset \dots$ và $\forall x \in \Delta_n$ ta có $f(x) \mathrel{\vdots} 2^n$, ở đây $n = 0, 1, 2, \dots$

Theo nguyên lí Canto ta lấy $x_0 \in \bigcap\limits_{n=1}^{\infty} \Delta_n$ thì $f(x_0) \mathrel{\vdots} 2^n\; \forall n \Rightarrow f(x_0) = 0 \notin \mathbb{N}^+$. Vô lí. Vậy không tồn tại hàm $f$.

Bạn đọc có thể vận dụng để làm các bài tập tương tự như sau:

- **Bài tập 1:** Chứng minh rằng không tồn tại hàm $f: \mathbb{R} \to \mathbb{R}^+$ sao cho $f(x) \cdot f(y) \le |x - y|\; \forall x \in \mathbb{Q},\, \forall y \notin \mathbb{Q}$. *(Gợi ý: $A_n(x)$ là mệnh đề «$f(x) \le \dfrac{1}{n}$»)*
- **Bài tập 2:** Chứng minh rằng không tồn tại hàm $f: \mathbb{R}^+ \to \mathbb{R}^+$ sao cho $\forall x \in \mathbb{Q},\, \forall y \notin \mathbb{Q}$ thì $(f(x))^{f(y)} \le |x - y|$.

---

**Ví dụ 4:** Chứng minh rằng nếu mệnh đề: *«Giữa $2$ số chính phương tồn tại một số nguyên tố»* là đúng thì mệnh đề: *«Tồn tại một số $\alpha \in \mathbb{R}$ để $[\alpha^{2^n}]$ nguyên tố $\forall n$»* cũng đúng.

*Giải:* Mệnh đề $A_n(\alpha)$ là «$\alpha \in \mathbb{R}: [\alpha^{2^n}]$ nguyên tố». Ta sẽ xây dựng đoạn $\Delta_n$ để trên $\Delta_n$ mệnh đề $A_n(\alpha)$ là đúng. Vì đoạn trên $\mathbb{R}$ có tính liên tục nên ta phải xây dựng $\Delta_n$ sao cho $[\alpha^{2^n}]$ bằng $1$ số nguyên tố cố định $P_n\; \forall \alpha \in \Delta_n$.

Với $n = 0$, ta lấy $\Delta_0 = \left[2,\, \dfrac{5}{2}\right]$, suy ra $[\alpha^{2^0}] = [\alpha] = 2\; \forall \alpha \in \Delta_0 = \left[2,\, \dfrac{5}{2}\right]$.

Giả sử ta xây dựng được dãy các đoạn $\Delta_0 \supset \Delta_1 \supset \dots \supset \Delta_n$. Ta sẽ xây dựng $\Delta_{n+1}$.

Theo giả thiết quy nạp thì $\forall \alpha \in \Delta_n$ luôn tồn tại số nguyên tố $P_n$ để $P_n = [\alpha^{2^n}]\; \forall \alpha \in \Delta_n \iff P_n^2 \le \alpha^{2^{n+1}} < (P_n + 1)^2$.

Theo giả thiết mệnh đề thì luôn $\exists P_{n+1}$ nguyên tố mà $P_n^2 < P_{n+1} < (P_n + 1)^2$. Do đó ta lấy

$$\Delta_{n+1} = \left[\sqrt[2^{n+1}]{P_{n+1}},\, \sqrt[2^{n+1}]{P_{n+1} + \frac{1}{2}}\right] \subset \Delta_n.$$

Khi đó $\forall \alpha \in \Delta_{n+1}$ ta có $[\alpha^{2^{n+1}}] = P_{n+1}$. Theo nguyên lí quy nạp ta có $\Delta_0 \supset \Delta_1 \supset \dots \supset \Delta_n \supset \Delta_{n+1} \supset \dots$ Lấy $\alpha_0 \in \bigcap\limits_{n=0}^{\infty} \Delta_n$ thì $[\alpha_0^{2^n}]$ nguyên tố $\forall n$.

---

**Ví dụ 5:** Chứng minh rằng $\forall k$ nguyên dương luôn $\exists r > 1$ và $r \notin \mathbb{Z}$ sao cho $[r^n] \mathrel{\vdots} k\; \forall n \in \mathbb{N}^*$.

*Giải:* **Nhận xét:** Một đoạn có độ dài $> k$ luôn chứa đoạn con $\Delta'$ không có số nguyên và $[r] = k\; \forall r \in \Delta'$ (tổng quát hơn: luôn chứa đoạn con không chứa số nguyên mà phần nguyên của mọi phần tử là bội của $k$).

Mệnh đề $A_n(r)$ là: «$r \notin \mathbb{Z}: [r^n] \mathrel{\vdots} k$».

Xây dựng $\Delta_1 = \left[k + \dfrac{1}{3},\, k + \dfrac{1}{2}\right] \Rightarrow [r] = k\; \forall r \in \Delta_1$ ($r \notin \mathbb{Z}$).

Giả sử đã xây dựng $\Delta_1 \supset \Delta_2 \supset \dots \supset \Delta_n$. Ta sẽ xây dựng $\Delta_{n+1}$.

Theo cách xây dựng $\Delta_n$ thì luôn $\exists m_n \in \mathbb{N}$: $[r^n] = k \cdot m_n\; \forall r \in \Delta_n$. Suy ra $k \cdot m_n \cdot r \le r^{n+1} < (k \cdot m_n + 1) r$.

Độ dài đoạn $\bigl[k \cdot m_n \cdot r,\, (k m_n + 1) r\bigr]$ là $r > k$ (vì $r \in \Delta_1 = \left[k + \dfrac{1}{3},\, k + \dfrac{1}{2}\right]$) nên tồn tại đoạn con $\Delta_{n+1} \subset \Delta_n$ sao cho $\Delta_{n+1} \cap \mathbb{Z} = \varnothing$ và $[r^{n+1}] = k \cdot m_{n+1} \mathrel{\vdots} k\; \forall r \in \Delta_{n+1}$.

Vậy ta có dãy các đoạn $\Delta_1 \supset \Delta_2 \supset \dots \supset \Delta_n \supset \Delta_{n+1} \supset \dots$

Lấy $r_0 \in \bigcap\limits_{n=1}^{\infty} \Delta_n$ thì $1 < r_0 \notin \mathbb{Z}$ và $[r_0^n] \mathrel{\vdots} k\; \forall n \in \mathbb{N}^*$ (đpcm).

---

Bạn đọc có thể làm mấy bài tập sau bằng cách sử dụng kĩ thuật mới này:

- **Bài tập 3:** Chứng minh rằng $\forall k, h \in \mathbb{N}^+$ luôn $\exists r > 1$ và $r \notin \mathbb{Z}$ sao cho $[r^n] \equiv k \pmod{h}\; \forall n \in \mathbb{N}^*$.
- **Bài tập 4:** Chứng minh rằng $\forall a < b$ luôn $\exists x \in [a, b]$ và một dãy nguyên dương $\{n_k\} \to +\infty$ sao cho $|\sin(n_k!\,\pi x)| \ge \dfrac{1}{2}\; \forall n_k$.
- **Bài tập 5:** Cho dãy số $\{x_n\}_{n=1}^{\infty}$. Chứng minh rằng: Nếu $\exists c \in \mathbb{R}$ sao cho $\forall \alpha > 1$ ta luôn có $\lim\limits_{n \to \infty} x_{[\alpha^n]} = c$ thì $\lim\limits_{n \to \infty} x_n = c$.
