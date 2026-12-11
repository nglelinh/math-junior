---
layout: thtt_article
title: "Câu lạc bộ: Kết quả Cuộc chơi đầu thiên niên kỷ — Hai cách đúng cả hay sao? — Về một bài toán thi học sinh giỏi"
slug: "13-cau-lac-bo"
section: "Câu lạc bộ"
author: "CLB, Kihivi, Hoàng Hùng"
issue: 290
month: "08"
year: 2001
magazine_pages: "24 & Bìa 3"
pages: "24 & Bìa 3"
lang: vi
permalink: /thtt/290/13-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/photos/header-clb.webp' | relative_url }}" alt="Câu lạc bộ THTT">
</figure>

## Kết quả Cuộc chơi đầu thiên niên kỷ

Rất nhiều bạn đoán đúng người trong ảnh là **Nhà giáo nhân dân Phạm Ngọc Quang**, Hiệu trưởng trường THPT chuyên Lam Sơn, Thanh Hóa; nhưng chỉ có 10 bạn đoán đúng ảnh chụp khi thầy 50 tuổi (chụp ngày 1.6.2001). Câu lạc bộ trao tặng phẩm cho 7 bạn không ở trường Lam Sơn đến từ Quảng Ngãi, Nam Định, Hà Tĩnh và Thanh Hóa. *(CLB)*

---

## Sai lầm ở đâu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

### Kết quả: Hai cách đúng cả hay sao?

Ai cũng thấy cách 2 là có vấn đề! Sai lầm nằm ở suy luận:

$$\lim_{n\to+\infty} u_n > \lim_{n\to+\infty} v_n \Rightarrow u_n \ge v_n \quad (\forall n \ge 2).$$

Nên nhớ rằng chỉ có định lí: *"Nếu $u_n \le v_n$ với $\forall n \in \mathbb{N}^*$ thì $\lim_{n\to+\infty} u_n \le \lim_{n\to+\infty} v_n$"* mà thôi. Chiều ngược lại không đúng; chẳng hạn với $u_n = 2 - \dfrac{1}{n}$ và $v_n = 1 + \dfrac{10}{n}$, ta có $\lim_{n\to+\infty} u_n = 2 > \lim_{n\to+\infty} v_n = 1$ nhưng $u_n < v_n$ với mọi $n < 9$. *(Kihivi)*

### Về một bài toán thi học sinh giỏi

Xét bài toán *(Bài 2, Đề thi HSG cấp II miền Bắc 1971–1972)*:

> *Chứng tỏ rằng nếu ta có $\dfrac{x^2 - yz}{a} = \dfrac{y^2 - zx}{b} = \dfrac{z^2 - xy}{c}$ thì suy ra được $\dfrac{a^2 - bc}{x} = \dfrac{b^2 - ca}{y} = \dfrac{c^2 - ab}{z}$.*

Trong các sách thường nêu hai lời giải:

**Cách 1.** Đặt $\dfrac{x^2 - yz}{a} = \dfrac{y^2 - zx}{b} = \dfrac{z^2 - xy}{c} = k$, suy ra $a = \dfrac{x^2 - yz}{k}$, $b = \dfrac{y^2 - zx}{k}$, $c = \dfrac{z^2 - xy}{k}$, dẫn đến:

$$\frac{a^2 - bc}{x} = \frac{b^2 - ca}{y} = \frac{c^2 - ab}{z} = \frac{x^3 + y^3 + z^3 - 3xyz}{k^2}.$$

**Cách 2.** Nghịch đảo giả thiết thành $\dfrac{a}{x^2 - yz} = \dfrac{b}{y^2 - zx} = \dfrac{c}{z^2 - xy}$, bình phương và áp dụng tính chất dãy tỉ số bằng nhau để thu được:

$$\frac{a^2 - bc}{x(x^3 + y^3 + z^3 - 3xyz)} = \frac{b^2 - ac}{y(x^3 + y^3 + z^3 - 3xyz)} = \frac{c^2 - ab}{z(x^3 + y^3 + z^3 - 3xyz)},$$

rồi nhân cả 3 vế với $(x^3 + y^3 + z^3 - 3xyz)$ để kết luận.

*Thế nhưng*, chỉ cần cho $x = y = z = 3$ và $a = 1, b = 2, c = 3$ thì giả thiết $\dfrac{x^2 - yz}{a} = \dfrac{y^2 - zx}{b} = \dfrac{z^2 - xy}{c} = 0$ vẫn xảy ra, mà ở kết luận $\dfrac{a^2 - bc}{x} = -\dfrac{5}{3}$, $\dfrac{b^2 - ca}{y} = \dfrac{1}{3}$, $\dfrac{c^2 - ab}{z} = \dfrac{7}{3}$ là những phân số khác nhau!

Nào! Các bạn có ý kiến gì về đề bài và các lời giải trên? *(Hoàng Hùng — GV THCS Chu Văn An, Hải Phòng)*
