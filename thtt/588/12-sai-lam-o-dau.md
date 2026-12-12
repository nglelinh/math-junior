---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 584 – Kết quả nào?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Văn Xá"
issue: 588
month: 6
year: 2026
magazine_pages: "47, 45"
pages: "47, 45"
lang: vi
permalink: /thtt/588/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sao không có điểm? *(Đề đăng trên TH&TT số 584, tháng 2 năm 2026)*

**Phân tích sai lầm.** Bài giải của Hưng không có điểm cho dù đáp số bài toán bằng $$\dfrac{5}{8}$$, song lời giải bài toán không đúng. Trong mỗi trường hợp, với cách lấy điểm, chẳng hạn *"có $$4$$ cách lấy được điểm màu xanh thứ nhất; có $$3$$ cách lấy được điểm màu xanh thứ $$2$$"* có tam giác được tính hai lần. Thật vậy: Gọi $$4$$ điểm màu xanh là $$A, B, C, D$$. Lấy điểm thứ nhất là $$A$$, điểm thứ hai là $$B$$ và lấy điểm màu đỏ $$M$$ được tam giác $$ABM$$; lấy điểm thứ nhất là $$B$$, lấy điểm thứ hai là $$A$$ và lấy điểm màu đỏ là $$M$$ được tam giác $$BAM$$, khi đó hai tam giác $$ABM$$ và $$BAM$$ là một (tam giác này được tính hai lần).

**Lời giải đúng.**

- **Trường hợp 1:** Lấy $$2$$ điểm thuộc đường thẳng $$d_2$$, lấy $$1$$ điểm thuộc đường thẳng $$d_1$$. Lấy $$2$$ điểm màu xanh thuộc $$d_2$$ có $$C_4^2$$ cách; lấy $$1$$ điểm màu đỏ thuộc $$d_1$$ có $$6$$ cách. Trường hợp này có $$6C_4^2$$ (tam giác).
- **Trường hợp 2:** Lấy $$2$$ điểm thuộc đường thẳng $$d_1$$, lấy $$1$$ điểm thuộc đường thẳng $$d_2$$. Lấy $$2$$ điểm màu đỏ thuộc $$d_1$$ có $$C_6^2$$ cách; lấy $$1$$ điểm màu xanh thuộc $$d_2$$ có $$4$$ cách. Trường hợp này có $$4C_6^2$$ (tam giác).

Do đó số phần tử không gian mẫu là: $$n(\Omega) = 6C_4^2 + 4C_6^2 = 96$$.

Gọi biến cố $$A$$: *"Chọn được tam giác có hai đỉnh màu đỏ"*. Do đó số kết quả thuận lợi cho biến cố $$A$$ là $$n(A) = 4C_6^2 = 60$$.

Xác suất cần tìm là: $$P(A) = \dfrac{n(A)}{n(\Omega)} = \dfrac{60}{96} = \dfrac{5}{8}$$.

*Nhận xét (Kihivi):* Rất tiếc là không có bạn nào phát hiện được sai lầm trong bài này.

## Kết quả nào?

**Đề bài.** *Cho tập $$A = \{1; 2; 3; 4; 5; \dots; 100\}$$. Chọn tùy ý một tập con gồm $$3$$ phần tử của $$A$$ sao cho tổng $$3$$ phần tử đó bằng $$91$$. Tính xác suất để chọn được tập con của $$A$$ gồm $$3$$ phần tử lập thành cấp số nhân có công bội là số nguyên dương.*

**Sau đây là lời giải của bạn Giang:**

Gọi $$M$$ là biến cố cần tính xác suất. Ta thấy rằng, phương trình $$a + b + c = 91$$ có $$C_{90}^2$$ nghiệm nguyên dương. Trong số các nghiệm nguyên dương $$(a; b; c)$$ đó, không có nghiệm nào thỏa mãn $$a = b = c$$.

Nếu $$\left\{\begin{array}{l} a = b \ne c \\ a + b + c = 91 \end{array}\right. \Rightarrow \left\{\begin{array}{l} a \ne c \\ 2a + c = 91 \end{array}\right.$$ thì có $$45$$ cách chọn $$a$$ (là số nguyên dương từ $$1$$ đến $$45$$) và mỗi cách chọn $$a$$ có một cách chọn $$b$$ và $$c$$. Do đó, trong số các nghiệm nguyên dương $$(a; b; c)$$ của phương trình $$a + b + c = 91$$, có $$45$$ nghiệm thỏa mãn $$a = b \ne c$$. Tương tự, cũng sẽ có $$45$$ nghiệm thỏa mãn $$a \ne b = c$$, có $$45$$ nghiệm thỏa mãn $$b \ne a = c$$. Từ đó suy ra số nghiệm nguyên dương $$(a; b; c)$$ của phương trình $$a + b + c = 91$$ sao cho $$a, b, c$$ đôi một phân biệt là $$C_{90}^2 - 45 \cdot 3$$. Vậy số phần tử không gian mẫu là $$\lvert \Omega \rvert = C_{90}^2 - 45 \cdot 3 = 3870$$.

Nếu ba số $$a, b, c$$ có tổng bằng $$91$$ và lập thành cấp số nhân có công bội $$q$$ nguyên dương thì:

$$a + aq + aq^2 = 91 \Rightarrow 1 + q + q^2 \in \text{Ư}(91) = \{1; 7; 13; 91\} \Rightarrow q \in \{2; 3; 9\}.$$

Từ đó tìm ra các tập con gồm $$3$$ phần tử của $$A$$ sao cho $$3$$ phần tử đó có tổng bằng $$91$$ và chúng lập thành cấp số nhân có công bội là số nguyên dương là $$(1; 9; 81)$$, $$(7; 21; 63)$$, $$(13; 26; 52)$$. Có $$3$$ kết quả thuận lợi cho biến cố $$M$$, $$\lvert M \rvert = 3$$.

Vậy $$P(M) = \dfrac{\lvert M \rvert}{\lvert \Omega \rvert} = \dfrac{3}{3870} = \dfrac{1}{1290}$$.

*Các bạn có tìm ra kết quả như vậy không?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
