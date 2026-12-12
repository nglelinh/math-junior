---
layout: thtt_article
title: "Áp dụng bất đẳng thức Ptôlêmê để thiết lập bất đẳng thức mới"
slug: "02-ap-dung-bat-dang-thuc-ptoleme-de-thiet-lap-bat-dang-thuc-moi"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Tuấn Anh (SV lớp Toán – Tin 2000 – ĐHKHTN – ĐHQG TP. Hồ Chí Minh)"
issue: 289
month: "07"
year: 2001
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/289/02-ap-dung-bat-dang-thuc-ptoleme-de-thiet-lap-bat-dang-thuc-moi/
---

Bất đẳng thức Ptôlêmê là bất đẳng thức rất hay trong hình học. Việc chứng minh bất đẳng thức này đã được đề cập trong nhiều sách, trên *Toán học và Tuổi trẻ* (THTT số 263/ 5-1999). Ở đây tôi xin trình bày một số áp dụng của nó để thiết lập các bất đẳng thức khác.

### A.

Trước hết ta xét $\triangle ABC$ có các trung tuyến $AM, BN, CP$ và trọng tâm $G$. Đặt $BC = a$, $CA = b$, $AB = c$, $AM = m_a$, $BN = m_b$, $CP = m_c$ (hình vẽ). Gọi $Q$ là điểm đối xứng của $N$ qua $M$. Dễ thấy $\triangle PQC$ có các cạnh chính là các trung tuyến của $\triangle ABC$ với độ dài các trung tuyến lần lượt là $\frac{3}{4}a, \frac{3}{4}b, \frac{3}{4}c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/ptoleme-hinh1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với các trung tuyến AM, BN, CP và điểm Q">
  <figcaption>Hình 1</figcaption>
</figure>

Áp dụng BĐT Ptôlêmê vào tứ giác $BPNC$ ta có: $PC \cdot NB \le BC \cdot PN + BP \cdot NC$ hay

$$m_b m_c \le \frac{a^2}{2} + \frac{bc}{4} \Rightarrow 4m_b m_c \le 2a^2 + bc.$$

Tương tự ta có:

$$4m_a m_b \le 2c^2 + ab$$

$$4m_a m_c \le 2b^2 + ac \qquad (1)$$

Từ $(1)$ suy ra

$$(4m_a^2)(4m_b^2)(4m_c^2) \le (2a^2 + bc)(2b^2 + ac)(2c^2 + ab).$$

Áp dụng công thức tính độ dài đường trung tuyến ta được

$$(2b^2 + 2c^2 - a^2)(2a^2 + 2c^2 - b^2)(2a^2 + 2b^2 - c^2) \le (2a^2 + bc)(2b^2 + ac)(2c^2 + ab) \qquad \text{(A1)}$$

Dựa vào cách thiết lập bằng hình học, ta có thể chứng minh BĐT (A1) bằng đại số như sau:

$$\begin{aligned}
(2a^2 + 2c^2 - b^2)(2a^2 + 2b^2 - c^2) - (2a^2 + bc)^2 &= (2a^2)^2 + 2a^2(b^2 + c^2) + (2c^2 - b^2)(2b^2 - c^2) - 4a^2 bc - (bc)^2 - (2a^2)^2 \\
&= 2a^2(b^2 + c^2 - 2bc) - 2(b^2 - c^2)^2 \\
&= 2(b - c)^2\left[a^2 - (b + c)^2\right] \le 0 \quad (\text{vì } b + c > a).
\end{aligned}$$

Do đó:

$$(2a^2 + 2c^2 - b^2)(2a^2 + 2b^2 - c^2) \le (2a^2 + bc)^2.$$

Tương tự:

$$(2a^2 + 2c^2 - b^2)(2b^2 + 2c^2 - a^2) \le (2c^2 + ab)^2$$

$$(2a^2 + 2b^2 - c^2)(2b^2 + 2c^2 - a^2) \le (2b^2 + ac)^2.$$

Nhân theo từng vế các BĐT trên với chú ý $2a^2 + 2b^2 - c^2 \ge (a+b)^2 - c^2 > 0$, $2a^2 + 2c^2 - b^2 > 0$, $2b^2 + 2c^2 - a^2 > 0$ ta được BĐT cần chứng minh.

- Từ $(1)$ suy ra

$$4(m_a m_b + m_b m_c + m_c m_a) \le 2(a^2 + b^2 + c^2) + (ab + bc + ca).$$

Chú ý $4(m_a^2 + m_b^2 + m_c^2) = 3(a^2 + b^2 + c^2)$ ta thu được

$$4(m_a + m_b + m_c)^2 \le 7(a^2 + b^2 + c^2) + 2(ab + bc + ca)$$

$$\Rightarrow 2(m_a + m_b + m_c) \le \sqrt{7(a^2 + b^2 + c^2) + 2(ab + bc + ca)} \qquad \text{(A2)}$$

- Áp dụng $(1)$ cho $\triangle PQC$ ta được:

$$4\left(\frac{3}{4}b\right)\left(\frac{3}{4}c\right) \le 2m_a^2 + m_b m_c \Rightarrow 9bc \le 8m_a^2 + 4m_b m_c.$$

Tương tự:

$$9ac \le 8m_b^2 + 4m_a m_c, \qquad 9ab \le 8m_c^2 + 4m_a m_b \qquad (2)$$

Từ $(2)$ có

$$9(ab + bc + ca) \le 8(m_a^2 + m_b^2 + m_c^2) + 4(m_a m_b + m_b m_c + m_c m_a)$$

$$\Rightarrow 4(m_a m_b + m_b m_c + m_c m_a) \ge 9(ab + bc + ca) - 8(m_a^2 + m_b^2 + m_c^2) = 9(ab + bc + ca) - 6(a^2 + b^2 + c^2)$$

$$\begin{aligned}
\Rightarrow (m_a + m_b + m_c)^2 &= m_a^2 + m_b^2 + m_c^2 + 2(m_a m_b + m_b m_c + m_c m_a) \\
&\ge \frac{3}{4}(a^2 + b^2 + c^2) + \frac{9}{2}(ab + bc + ca) - 3(a^2 + b^2 + c^2) \\
&= \frac{9}{4}\left[2(ab + bc + ca) - (a^2 + b^2 + c^2)\right]
\end{aligned}$$

$$\Rightarrow 2(m_a + m_b + m_c) \ge 3\sqrt{2(ab + bc + ca) - (a^2 + b^2 + c^2)} \qquad \text{(A2)}$$

**Vậy:** *Trong tam giác có 3 cạnh là $a, b, c$ và 3 trung tuyến tương ứng là $m_a, m_b, m_c$ ta có các bất đẳng thức sau:*

$$\text{(A1)} \quad (2a^2 + 2b^2 - c^2)(2a^2 + 2c^2 - b^2)(2b^2 + 2c^2 - a^2) \le (2a^2 + bc)(2b^2 + ac)(2c^2 + ab)$$

$$\text{(A2)} \quad 3\sqrt{2(ab + bc + ca) - (a^2 + b^2 + c^2)} \le 2(m_a + m_b + m_c) \le \sqrt{7(a^2 + b^2 + c^2) + 2(ab + bc + ca)}$$

$$\text{(A3)} \quad \frac{1}{4}\left[(a-b)^2 + (b-c)^2 + (c-a)^2\right] \le (m_a - m_b)^2 + (m_b - m_c)^2 + (m_c - m_a)^2 \le \frac{9}{4}\left[(a-b)^2 + (b-c)^2 + (c-a)^2\right]$$

Việc chứng minh (A3) dành cho bạn đọc.

### B.

Áp dụng BĐT Ptôlêmê cho tứ giác $APGN$ (h.1) ta có: $AG \cdot PN \le AP \cdot GN + AN \cdot GP$

$$\Rightarrow 2a m_a \le b m_c + c m_b.$$

Tương tự:

$$2b m_b \le a m_c + c m_a, \qquad 2c m_c \le a m_b + b m_a \qquad (3)$$

Suy ra:

$$\begin{aligned}
2a m_a^2 &\le b m_c m_a + c m_b m_a, \\
2b m_b^2 &\le a m_c m_b + c m_a m_b, \\
2c m_c^2 &\le a m_b m_c + b m_a m_c.
\end{aligned}$$

Cộng theo từng vế các BĐT trên ta được:

$$a m_b m_c + b m_a m_c + c m_a m_b \ge a m_a^2 + b m_b^2 + c m_c^2.$$

Từ $(3)$ có:

$$\begin{aligned}
2a^2 m_a &\le ab m_c + ac m_b, \\
2b^2 m_b &\le ab m_c + bc m_a, \\
2c^2 m_c &\le ac m_b + bc m_a.
\end{aligned}$$

Cộng theo từng vế các BĐT trên ta được:

$$ab m_c + bc m_a + ca m_b \ge a^2 m_a + b^2 m_b + c^2 m_c.$$

Từ đó và do $(3)$: $ab m_c + ac m_b \ge 2a^2 m_a$ có

$$ab m_c + ac m_b + bc m_a \ge (2a^2 + bc)m_a \ge 4m_b m_c m_a \quad (\text{vì } 4m_b m_c \le 2a^2 + bc)$$

$$\Rightarrow \frac{ab}{m_a m_b} + \frac{bc}{m_b m_c} + \frac{ca}{m_c m_a} \ge 4.$$

Áp dụng BĐT này cho tam giác $\triangle PQC$ ta thu được BĐT:

$$\frac{m_a m_b}{ab} + \frac{m_b m_c}{bc} + \frac{m_c m_a}{ca} \ge \frac{9}{4}.$$

**Tóm lại:** *Trong tam giác có 3 cạnh là $a, b, c$ và 3 trung tuyến tương ứng là $m_a, m_b, m_c$ ta có các bất đẳng thức sau:*

$$\text{(B1)} \quad \frac{ab}{m_a m_b} + \frac{bc}{m_b m_c} + \frac{ca}{m_c m_a} \ge 4$$

$$\text{(B2)} \quad \frac{m_a m_b}{ab} + \frac{m_b m_c}{bc} + \frac{m_c m_a}{ca} \ge \frac{9}{4}$$

$$\text{(B3)} \quad a m_b m_c + b m_a m_c + c m_a m_b \ge a m_a^2 + b m_b^2 + c m_c^2$$

$$\text{(B4)} \quad ab m_c + bc m_a + ca m_b \ge a^2 m_a + b^2 m_b + c^2 m_c$$

Mời các bạn vận dụng bất đẳng thức Ptôlêmê để giải một số bài tập sau:

**Bài tập:** Chứng minh rằng trong $\triangle ABC$ với 3 cạnh là $a, b, c$ và 3 trung tuyến tương ứng là $m_a, m_b, m_c$ ta có các bất đẳng thức:

1) $\left(a^2 + b^2 + (n-1)c^2\right)\left(a^2 + c^2 + (n-1)b^2\right)\left(b^2 + c^2 + (n-1)a^2\right) \le (a^2 + nbc)(b^2 + nac)(c^2 + nab)$ với $0 \le n \le \frac{1}{2}$ *(xem bài T8/285)*.
2) $\frac{3}{4}\left[6abc - (a^3 + b^3 + c^3)\right] \le a m_b m_c + b m_a m_c + c m_a m_b \le \frac{3}{4}abc + \frac{1}{2}(a^3 + b^3 + c^3)$.
3) $\frac{a}{m_a} + \frac{b}{m_b} + \frac{c}{m_c} \ge 2\sqrt{3}$.
4) $\frac{m_a}{a} + \frac{m_b}{b} + \frac{m_c}{c} \ge \frac{3\sqrt{3}}{2}$.
