---
layout: thtt_article
title: "Mở rộng bất đẳng thức Erdős – Mordell"
slug: "mo-rong-bat-dang-thuc-erdos-mordell"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 577
month: 7
year: 2025
magazine_pages: "17–19"
pages: "17–19"
lang: vi
permalink: /thtt/577/mo-rong-bat-dang-thuc-erdos-mordell/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-bancobiet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

Năm 1935, Paul Erdős đề xuất bài toán trên tạp chí *The American Mathematical Monthly*: *Từ một điểm $$O$$ bên trong tam giác $$ABC$$, hạ các đường vuông góc $$OP, OQ, OR$$ xuống các cạnh tam giác; chứng minh rằng*

$$OA + OB + OC \ge 2(OP + OQ + OR).$$

Năm 1937, L. J. Mordell và D. F. Barrow công bố chứng minh lượng giác cho bất đẳng thức này, từ đó mang tên **Bất đẳng thức Erdős – Mordell**.

Năm 1957, Nicholas D. Kazarinoff chứng minh một mở rộng cho tứ diện $$S$$ có tâm mặt cầu ngoại tiếp không nằm ngoài $$S$$: với mọi điểm $$P$$ không nằm ngoài $$S$$, gọi $$R_i$$ và $$r_i$$ ($$i = 1, 2, 3, 4$$) lần lượt là khoảng cách từ $$P$$ đến các đỉnh và các mặt của $$S$$, thì

$$\frac{\sum_{i=1}^4 R_i}{\sum_{i=1}^4 r_i} \ge 2\sqrt{2},$$

và $$2\sqrt{2}$$ là hằng số tốt nhất.

Năm 1953, L. Fejes Tóth nêu giả thuyết cho $$n$$-giác lồi $$A_1A_2\dots A_n$$ với điểm $$P$$ nằm trong nó, $$R_k = PA_k$$ và $$r_k$$ là khoảng cách từ $$P$$ đến cạnh $$A_kA_{k+1}$$:

$$\cos\frac{\pi}{n}\sum_{k=1}^n R_k \ge \sum_{k=1}^n r_k \qquad (T).$$

Năm 1961, Lenhard chứng minh một kết quả tổng quát hơn:

**Định lý 1 (Bất đẳng thức Wolstenholme – Lenhard).** *Với mọi $$x_k \in \mathbb{R}$$ ($$1 \le k \le n$$, $$x_{n+1} = x_1$$) và $$\alpha_k \in \mathbb{R}$$ thỏa mãn $$\sum_{k=1}^n \alpha_k = (2r+1)\pi$$ ($$r \in \mathbb{N}$$), ta luôn có*

$$\cos\frac{\pi}{n}\sum_{k=1}^n x_k^2 \ge \sum_{k=1}^n x_k x_{k+1}\cos\alpha_k \qquad (1).$$

Từ (1) suy ra bất đẳng thức mạnh hơn giả thuyết L. Fejes Tóth:

$$\cos\frac{\pi}{n}\sum_{k=1}^n R_k \ge \sum_{k=1}^n w_k \qquad (T-L),$$

trong đó $$w_k$$ là độ dài đoạn phân giác góc $$\widehat{A_k P A_{k+1}} = 2\alpha_k$$ từ $$P$$ đến cạnh $$A_kA_{k+1}$$.

Năm 2009, Marian Dincă đưa ra cách chứng minh độc đáo cho Định lý 1 dựa trên đồng nhất thức sau:

**Định lý 2.** *Với mọi $$a_k \in \mathbb{R}$$, ta luôn có*

$$\cos\frac{\pi}{n}\sum_{k=1}^n a_k^2 - \sum_{k=1}^{n-1} a_k a_{k+1} + a_1 a_n = \sum_{k=1}^{n-2} \frac{1}{2\sin\frac{k\pi}{n}\sin\frac{(k+1)\pi}{n}}\left(\sin\frac{(k+1)\pi}{n}\,a_k - \sin\frac{k\pi}{n}\,a_{k+1} + \sin\frac{\pi}{n}\,a_n\right)^2.$$

Đồng nhất thức được kiểm chứng bằng cách đối chiếu hệ số của $$a_k^2$$ và $$a_k a_{k+1}$$:
- Hệ số của $$a_k^2$$ ($$2 \le k \le n-2$$):

$$\frac{\sin\frac{(k+1)\pi}{n}}{2\sin\frac{k\pi}{n}} + \frac{\sin\frac{(k-1)\pi}{n}}{2\sin\frac{k\pi}{n}} = \frac{2\sin\frac{k\pi}{n}\cos\frac{\pi}{n}}{2\sin\frac{k\pi}{n}} = \cos\frac{\pi}{n}.$$

- Hệ số của $$a_1^2$$ là $$\dfrac{\sin\frac{2\pi}{n}}{2\sin\frac{\pi}{n}} = \cos\dfrac{\pi}{n}$$; hệ số của $$a_{n-1}^2$$ là $$\dfrac{\sin\frac{(n-2)\pi}{n}}{2\sin\frac{(n-1)\pi}{n}} = \cos\dfrac{\pi}{n}$$.
- Hệ số của $$a_n^2$$ là:

$$\sum_{k=1}^{n-2}\frac{\sin^2\frac{\pi}{n}}{2\sin\frac{k\pi}{n}\sin\frac{(k+1)\pi}{n}} = \frac{\sin\frac{\pi}{n}}{2}\sum_{k=1}^{n-2}\left(\cot\frac{k\pi}{n} - \cot\frac{(k+1)\pi}{n}\right) = \frac{\sin\frac{\pi}{n}}{2}\left(\cot\frac{\pi}{n} - \cot\frac{(n-1)\pi}{n}\right) = \cos\frac{\pi}{n}.$$

- Hệ số của $$a_k a_{k+1}$$ ($$1 \le k \le n-2$$) và của $$a_{n-1}a_n$$ đều bằng $$-1$$; hệ số của $$a_1 a_n$$ bằng $$1$$; hệ số của $$a_k a_n$$ ($$2 \le k \le n-2$$) triệt tiêu bằng $$0$$.

Viết đồng nhất thức tương tự cho các biến $$b_k$$, rồi đặt $$a_k = R_k\cos\beta_k$$, $$b_k = R_k\sin\beta_k$$ ($$R_k, \beta_k \in \mathbb{R}$$) và cộng hai đồng nhất thức lại, ta thu được

$$\cos\frac{\pi}{n}\sum_{k=1}^n R_k^2 - \sum_{k=1}^{n-1} R_k R_{k+1}\cos(\beta_k - \beta_{k+1}) + R_1 R_n\cos(\beta_1 - \beta_n) \ge 0 \qquad (2).$$

Đặt $$\beta_k - \beta_{k+1} = \alpha_k$$ ($$k = 1, \dots, n-1$$) và $$\beta_1 - \beta_n = (2r+1)\pi - \alpha_n$$, ta nhận được ngay bất đẳng thức Wolstenholme – Lenhard (1).

**Chứng minh $$(T)$$ và $$(T-L)$$.** Trong (1), đặt $$x_k = \sqrt{R_k}$$. Vì

$$\sqrt{R_k R_{k+1}}\cos\alpha_k \ge \frac{2R_k R_{k+1}}{R_k + R_{k+1}}\cos\alpha_k = w_k \ge r_k,$$

ta suy ra

$$\cos\frac{\pi}{n}\sum_{k=1}^n R_k \ge \sum_{k=1}^n \sqrt{R_k R_{k+1}}\cos\alpha_k \ge \sum_{k=1}^n w_k \ge \sum_{k=1}^n r_k.$$

Marian Dincă còn khái quát hóa các kết quả trên sang không gian Euclid nhiều chiều và trường hợp điểm $$P$$ nằm ngoài đa giác:

**Định lý 3.** *Trong $$\mathbb{R}^N$$ với tích vô hướng $$\langle x, y \rangle = \|x\|\|y\|\cos\theta = \sum_{k=1}^N x_k y_k$$ và chuẩn $$\|x\| = \sqrt{\sum_{k=1}^N x_k^2}$$, với các vectơ $$X_1, \dots, X_n \in \mathbb{R}^N$$ có các góc $$\theta_k$$ giữa $$X_k$$ và $$X_{k+1}$$ thỏa $$\sum_{k=1}^n \theta_k = \pi$$, ta có*

$$\cos\frac{\pi}{n}\sum_{k=1}^n \|X_k\|^2 \ge \sum_{k=1}^n \langle X_k, X_{k+1} \rangle = \sum_{k=1}^n \|X_k\|\|X_{k+1}\|\cos\theta_k.$$

**Định lý 4.** *Gọi $$A_1A_2\dots A_n$$ là đa giác lồi và $$P$$ nằm bên ngoài đa giác với $$\widehat{A_k P A_{k+1}} = \alpha_k$$, $$\alpha = \max_{i \neq j} \widehat{A_i P A_j}$$ thỏa $$\sum_{k=1}^n \alpha_k = 2\alpha < 2\pi$$. Khi đó*

$$\cos\frac{\alpha}{n}\sum_{i=1}^n R_i - \sum_{i=1}^n r_i \ge \cos\frac{\pi}{n}\sum_{i=1}^n R_i - \sum_{i=1}^n r_i \ge \cos\frac{\pi}{n}\sum_{i=1}^n R_i - \sum_{i=1}^n w_i \ge \cos\frac{\pi}{n}\sum_{i=1}^n R_i - \sum_{i=1}^n \sqrt{R_i R_{i+1}}\cos\frac{\alpha_i}{2}.$$

**Định lý 5.** *Với $$p$$ điểm tùy ý $$A_1, \dots, A_p$$ và điểm $$M$$ tùy ý trong $$\mathbb{R}^N$$, đặt $$\widehat{A_k M A_{k+1}} = \alpha_k$$, $$\alpha = \max_{i \neq j}\widehat{A_i M A_j}$$ sao cho $$\sum_{k=1}^p \alpha_k = 2\alpha < 2\pi$$ ($$A_{p+1} = A_1$$), $$R_k = \|A_k M\|$$, $$r_k$$ là khoảng cách từ $$M$$ đến đoạn $$A_kA_{k+1}$$ và $$w_k$$ là độ dài phân giác góc $$\widehat{A_k M A_{k+1}}$$. Khi đó*

$$\cos\frac{\alpha}{p}\sum_{k=1}^p R_k - \sum_{k=1}^p r_k \ge \cos\frac{\pi}{p}\sum_{k=1}^p R_k - \sum_{k=1}^p r_k \ge \cos\frac{\pi}{p}\sum_{k=1}^p R_k - \sum_{k=1}^p w_k \ge \cos\frac{\pi}{p}\sum_{k=1}^p R_k - \sum_{k=1}^p \sqrt{R_k R_{k+1}}\cos\frac{\alpha_k}{2} \ge 0.$$
