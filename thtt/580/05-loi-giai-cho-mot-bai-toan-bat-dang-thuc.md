---
layout: thtt_article
title: "Lời giải cho một bài toán bất đẳng thức"
slug: "loi-giai-cho-mot-bai-toan-bat-dang-thuc"
section: "Bạn đọc tìm tòi"
author: "Bùi Ngọc Giao (GV THPT Quang Trung – Đông Giang, TP. Đà Nẵng)"
issue: 580
month: 10
year: 2025
magazine_pages: "17–18"
pages: "17–18"
lang: vi
permalink: /thtt/580/loi-giai-cho-mot-bai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trên Tạp chí *Toán học và Tuổi trẻ* số 361 (tháng 7/2007), mục *Đề ra kỳ này* có nêu **Bài T7/537** như sau:

*Cho tam giác $$ABC$$. Chứng minh rằng:*

$$\frac{3\sqrt{3}}{2\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}} + 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \ge 5.$$

Bài viết này giới thiệu một lời giải thuần túy lượng giác – đại số cho bài toán trên thông qua các đại lượng quen thuộc của tam giác ($$p, R, r$$) và một số bổ đề cơ bản.

## Các bổ đề cần dùng

Với tam giác $$ABC$$ có độ dài ba cạnh $$a, b, c$$, nửa chu vi $$p = \frac{a+b+c}{2}$$, bán kính đường tròn ngoại tiếp $$R$$ và bán kính đường tròn nội tiếp $$r$$:

1. **Bổ đề 1:** $$\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} = \frac{p}{4R}$$.
2. **Bổ đề 2:** $$\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = \frac{r}{4R}$$.
3. **Bổ đề 3 (Bất đẳng thức Euler):** $$R \ge 2r$$.
4. **Bổ đề 4 (Bất đẳng thức Schur bậc 3):** Với $$x, y, z \ge 0$$,

$$x^3 + y^3 + z^3 + 3xyz \ge xy(x+y) + yz(y+z) + zx(z+x).$$

5. **Bổ đề 5 (Bất đẳng thức Gerretsen):** $$p^2 \le 4R^2 + 4Rr + 3r^2$$.

*Chứng minh nhanh Bổ đề 5 từ Bổ đề 4:* Đặt $$x = p - a, y = p - b, z = p - c > 0$$. Ta có:

$$x + y + z = p, \qquad xy + yz + zx = r(4R + r), \qquad xyz = pr^2.$$

Khai triển bất đẳng thức Schur $$(x+y+z)^3 + 9xyz \ge 4(x+y+z)(xy+yz+zx)$$ theo $$p, R, r$$:

$$p^3 + 9pr^2 \ge 4p\cdot r(4R + r) \iff p^2 + 9r^2 \ge 16Rr + 4r^2$$

(đây là vế dưới $$p^2 \ge 16Rr - 5r^2$$). Để thu được vế trên của Gerretsen, xét $$m_a, m_b, m_c$$ hoặc khai triển trực tiếp từ bất đẳng thức $$OI^2 = R^2 - 2Rr \ge 0$$ kết hợp $$IH^2 = 2r^2 - 4R^2\cos A\cos B\cos C \ge 0$$, suy ra:

$$4R^2 + 4Rr + 3r^2 - p^2 \ge 0 \iff p^2 \le 4R^2 + 4Rr + 3r^2.$$

## Lời giải bài toán

Áp dụng Bổ đề 1 và Bổ đề 2, bất đẳng thức cần chứng minh tương đương với:

$$\frac{3\sqrt{3}}{2\cdot \frac{p}{4R}} + 8\cdot \frac{r}{4R} \ge 5 \iff \frac{6\sqrt{3}R}{p} + \frac{2r}{R} \ge 5.$$

Chuyển vế và lưu ý $$5R - 2r > 0$$ (vì $$R \ge 2r > 0$$), bất đẳng thức trở thành:

$$\frac{6\sqrt{3}R}{p} \ge \frac{5R - 2r}{R} \iff 6\sqrt{3}R^2 \ge p(5R - 2r) \iff 108R^4 - p^2(5R - 2r)^2 \ge 0.$$

Theo Bổ đề 5, $$p^2 \le 4R^2 + 4Rr + 3r^2$$, nên ta chỉ cần chứng minh:

$$108R^4 - (4R^2 + 4Rr + 3r^2)(5R - 2r)^2 \ge 0.$$

Khai triển vế trái:

$$\begin{aligned}
VT &= 108R^4 - (4R^2 + 4Rr + 3r^2)(25R^2 - 20Rr + 4r^2) \\
&= 108R^4 - (100R^4 + 20R^3r + 11R^2r^2 - 44Rr^3 + 12r^4) \\
&= 8R^4 - 20R^3r - 11R^2r^2 + 44Rr^3 - 12r^4.
\end{aligned}$$

Đặt $$t = R - 2r \ge 0$$ (theo Bổ đề 3), suy ra $$R = t + 2r$$. Thay vào biểu thức trên ta phân tích được:

$$VT = (R - 2r)\bigl[8(R - 2r)^3 + 44r(R - 2r)^2 + 61r^2(R - 2r) + 16r^3\bigr] \ge 0.$$

Bất đẳng thức cuối hiển nhiên đúng vì $$R - 2r \ge 0$$ và $$r > 0$$. Đẳng thức xảy ra khi và chỉ khi $$R = 2r$$, tức là tam giác $$ABC$$ đều.

---

### Truyện vui toán học *(Math Jokes)*

Một nhà thiên văn học, một nhà vật lí học và một nhà toán học đi du lịch ở Scotland. Từ cửa sổ tàu hỏa, họ nhìn thấy một con cừu đen trên cánh đồng.
- Nhà thiên văn học nói: *"À, cừu ở Scotland có màu đen."*
- Nhà vật lí học sửa lại: *"Không hẳn, chỉ có thể nói rằng ở Scotland có ít nhất một con cừu màu đen."*
- Nhà toán học mỉm cười bổ sung: *"Chính xác hơn, ở Scotland có ít nhất một con cừu mà ít nhất một phía của nó có màu đen."*
